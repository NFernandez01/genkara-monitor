
"""
Que estamos comprobando?
Test	                Que verifica

Lista vacia	            Que no haya division por cero
Sin respuestas HTTP	    Que no intente calcular promedios invalidos
Sin endpoints exitosos	Que los percentiles devuelvan cero
"""

from metrics import (
    calculate_availability,
    calculate_average_response_time,
    calculate_percentiles
)
import pytest

def test_availability_with_empty_results():

    results = []

    result = calculate_availability(results)

    assert result == 0


def test_average_response_time_without_http_responses():

    results = [
        {
            "status_code": None,
            "response_time_ms": None
        }
    ]

    result = calculate_average_response_time(results)

    assert result == 0


def test_percentiles_without_successful_endpoints():

    results = [
        {
            "available": False,
            "response_time_ms": 800
        }
    ]

    result = calculate_percentiles(results)

    assert result == {
        "p50": 0,
        "p90": 0,
        "p95": 0
    }


def test_availability_with_mixed_results():
    results = [
        {"available": True},
        {"available": True},
        {"available": False}
    ]

    result = calculate_availability(results)

    assert result == pytest.approx(66.6666667)


def test_average_response_time_with_http_responses():
    results = [
        {"status_code": 200, "response_time_ms": 500},
        {"status_code": 404, "response_time_ms": 800},
        {"status_code": 200, "response_time_ms": 1200}
    ]

    result = calculate_average_response_time(results)

    assert result == pytest.approx(833.3333333)


def test_percentiles_with_successful_endpoints():
    results = [
        {"available": True, "response_time_ms": 500},
        {"available": False, "response_time_ms": 800},
        {"available": True, "response_time_ms": 1200}
    ]

    result = calculate_percentiles(results)

    assert result["p50"] == pytest.approx(850)
    assert result["p90"] == pytest.approx(1130)
    assert result["p95"] == pytest.approx(1165)
