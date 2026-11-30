
from threading import Barrier, Event, Lock
from unittest.mock import patch
from monitors.monitor_runner import run_monitor
import time
from concurrent.futures import ThreadPoolExecutor as RealThreadPoolExecutor

class TrackingExecutor:

    def __init__(self, max_workers):

        self.executor = RealThreadPoolExecutor(
            max_workers=max_workers
        )

        self.lock = Lock()
        self.in_flight = 0
        self.max_in_flight = 0

    def submit(self, *args, **kwargs):

        with self.lock:
            self.in_flight += 1

            self.max_in_flight = max(
                self.max_in_flight,
                self.in_flight
            )

        future = self.executor.submit(*args, **kwargs)

        future.add_done_callback(self.task_completed)

        return future

    def task_completed(self, future):

        with self.lock:
            self.in_flight -= 1

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.executor.shutdown(wait=True)

def test_run_monitor_with_multiple_endpoints():

    with patch("monitors.monitor_runner.check_endpoint") as mock_check:

        mock_check.side_effect = [
            {
                "url": "https://fake-api.com/1",
                "available": True
            },
            {
                "url": "https://fake-api.com/2",
                "available": False
            }
        ]

        endpoints = [
            "https://fake-api.com/1",
            "https://fake-api.com/2"
        ]

        results = run_monitor(endpoints)

    assert len(results) == 2
    assert results[0]["available"] is True
    assert results[1]["available"] is False
    assert mock_check.call_count == 2


def test_run_monitor_executes_endpoints_concurrently():

    barrier = Barrier(2)

    def fake_check_endpoint(url, timeout):
        barrier.wait(timeout=5)

        return {
            "url": url,
            "available": True
        }

    endpoints = [
        "https://fake-api.com/1",
        "https://fake-api.com/2"
    ]

    with patch(
        "monitors.monitor_runner.check_endpoint",
        side_effect=fake_check_endpoint
    ):
        results = run_monitor(endpoints)

    assert len(results) == 2
    assert all(result["available"] for result in results)


def test_run_monitor_handles_unexpected_worker_error():

    endpoints = [
        "https://fake-api.com/1",
        "https://fake-api.com/2"
    ]

    def fake_check_endpoint(url, timeout):

        if url.endswith("/1"):
            raise RuntimeError("Error inesperado")

        return {
            "url": url,
            "available": True
        }

    with patch(
        "monitors.monitor_runner.check_endpoint",
        side_effect=fake_check_endpoint
    ):
        results = run_monitor(endpoints)

    assert len(results) == 2

    assert results[0]["available"] is False
    assert results[0]["error"] == "UnexpectedError: RuntimeError"

    assert results[1]["available"] is True


def test_run_monitor_preserves_original_endpoint_order():

    second_endpoint_finished = Event()

    def fake_check_endpoint(url, timeout):

        if url.endswith("/1"):
            # Esperamos a que termine el segundo endpoint.
            second_endpoint_finished.wait(timeout=5)

            # Damos tiempo al segundo worker para finalizar.
            time.sleep(0.05)

        else:
            second_endpoint_finished.set()

        return {
            "url": url,
            "available": True
        }

    endpoints = [
        "https://fake-api.com/1",
        "https://fake-api.com/2"
    ]

    with patch(
        "monitors.monitor_runner.check_endpoint",
        side_effect=fake_check_endpoint
    ):
        results = run_monitor(endpoints)

    assert results[0]["url"] == endpoints[0]
    assert results[1]["url"] == endpoints[1]




def test_run_monitor_limits_in_flight_tasks():

    endpoints = [
        f"https://fake-api.com/{i}"
        for i in range(10)
    ]

    tracking_executors = []

    def tracking_executor_factory(max_workers):

        executor = TrackingExecutor(max_workers)

        tracking_executors.append(executor)

        return executor

    def fake_check_endpoint(url, timeout):
        return {
            "url": url,
            "available": True
        }

    with patch(
        "monitors.monitor_runner.ThreadPoolExecutor",
        tracking_executor_factory
    ):
        with patch(
            "monitors.monitor_runner.check_endpoint",
            side_effect=fake_check_endpoint
        ):
            with patch(
                "monitors.monitor_runner.MAX_WORKERS",
                2
            ):
                results = run_monitor(endpoints)

    assert len(results) == 10
    assert tracking_executors[0].max_in_flight == 2

        
def test_run_monitor_with_empty_endpoints():

    results = run_monitor([])

    assert results == []


def test_run_monitor_with_fewer_endpoints_than_workers():

    endpoints = [
        "https://fake-api.com/1",
        "https://fake-api.com/2"
    ]

    tracking_executors = []

    def tracking_executor_factory(max_workers):

        executor = TrackingExecutor(max_workers)

        tracking_executors.append(executor)

        return executor

    barrier = Barrier(2)
    def fake_check_endpoint(url, timeout):

        # Esperamos a que las dos tareas lleguen
        # antes de permitir que cualquiera termine.
        barrier.wait(timeout=2)

        return {
            "url": url,
            "available": True
        }

    with patch(
        "monitors.monitor_runner.ThreadPoolExecutor",
        tracking_executor_factory
    ):
        with patch(
            "monitors.monitor_runner.check_endpoint",
            side_effect=fake_check_endpoint
        ):
            with patch(
                "monitors.monitor_runner.MAX_WORKERS",
                5
            ):
                results = run_monitor(endpoints)

    assert len(results) == 2
    assert tracking_executors[0].max_in_flight == 2
