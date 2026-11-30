
import numpy as np


def calculate_availability(results):

    total_endpoints = len(results)

    if total_endpoints == 0:
        return 0

    available_count = sum(
        1 for result in results if result["available"]
    )

    return (available_count / total_endpoints) * 100


def calculate_average_response_time(results):

    response_times = [
        result["response_time_ms"]
        for result in results
        if result["status_code"] is not None
        and result["response_time_ms"] is not None
    ]

    if not response_times:
        return 0

    return sum(response_times) / len(response_times)


def calculate_percentiles(results):

    response_times = [
        result["response_time_ms"]
        for result in results
        if result["available"]
        and result["response_time_ms"] is not None
    ]

    if not response_times:
        return {
            "p50": 0,
            "p90": 0,
            "p95": 0
        }

    return {
        "p50": float(np.percentile(response_times, 50)),
        "p90": float(np.percentile(response_times, 90)),
        "p95": float(np.percentile(response_times, 95))
    }
