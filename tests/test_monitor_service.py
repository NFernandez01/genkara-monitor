
from unittest.mock import patch

from monitor_service import run_monitoring


def test_run_monitoring_returns_expected_structure():

    fake_results = [
        {
            "url": "https://fake-api.com/1",
            "status_code": 200,
            "response_time_ms": 100.0,
            "available": True,
            "error": None
        },
        {
            "url": "https://fake-api.com/2",
            "status_code": 500,
            "response_time_ms": 200.0,
            "available": False,
            "error": None
        }
    ]

    with patch(
        "monitor_service.run_monitor",
        return_value=fake_results
    ):
        monitoring = run_monitoring([
            "https://fake-api.com/1",
            "https://fake-api.com/2"
        ])

    assert "execution_id" in monitoring
    assert len(monitoring["execution_id"]) == 36

    assert len(monitoring["results"]) == 2

    assert monitoring["summary"]["total_endpoints"] == 2
    assert monitoring["summary"]["available_count"] == 1
    assert monitoring["summary"]["unavailable_count"] == 1
    assert monitoring["summary"]["availability"] == 50.0

    assert monitoring["results"][0]["execution_id"] == monitoring["execution_id"]


def test_run_monitoring_with_empty_endpoints():

    with patch(
        "monitor_service.run_monitor",
        return_value=[]
    ):
        monitoring = run_monitoring([])

    assert monitoring["execution_id"] is not None
    assert monitoring["results"] == []

    assert monitoring["summary"]["total_endpoints"] == 0
    assert monitoring["summary"]["available_count"] == 0
    assert monitoring["summary"]["unavailable_count"] == 0
    assert monitoring["summary"]["availability"] == 0
    assert monitoring["summary"]["average_response_time_ms"] == 0


def test_run_monitoring_generates_unique_execution_ids():

    with patch(
        "monitor_service.run_monitor",
        return_value=[]
    ):
        first_execution = run_monitoring([])
        second_execution = run_monitoring([])

    assert (
        first_execution["execution_id"]
        != second_execution["execution_id"]
    )
