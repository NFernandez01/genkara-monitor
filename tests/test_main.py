
from unittest.mock import patch

from main import main


def test_main_executes_monitoring():

    fake_monitoring = {
        "execution_id": "execution-123",
        "results": [
            {
                "url": "https://fake-api.com",
                "status_code": 200,
                "response_time_ms": 100.0,
                "available": True,
                "error": None
            }
        ],
        "summary": {
            "total_endpoints": 1,
            "available_count": 1,
            "unavailable_count": 0,
            "availability": 100.0,
            "average_response_time_ms": 100.0,
            "percentiles": {
                "p50": 100.0,
                "p90": 100.0,
                "p95": 100.0
            }
        }
    }

    with patch(
        "main.run_monitoring",
        return_value=fake_monitoring
    ), patch(
        "main.repository.save"
    ), patch(
        "main.repository.get_all",
        return_value=[]
    ), patch(
        "main.repository.get_grouped_by_execution",
        return_value={}
    ):

        main()



def test_main_displays_warnings_and_historical_metrics(capsys):

    fake_monitoring = {
        "execution_id": "execution-456",
        "results": [
            {
                "url": "https://slow-api.com",
                "status_code": 500,
                "response_time_ms": 2500.0,
                "available": False,
                "error": None
            },
            {
                "url": "https://offline-api.com",
                "status_code": None,
                "response_time_ms": None,
                "available": False,
                "error": "ConnectError"
            }
        ],
        "summary": {
            "total_endpoints": 2,
            "available_count": 0,
            "unavailable_count": 2,
            "availability": 0.0,
            "average_response_time_ms": 2500.0,
            "percentiles": {
                "p50": 0.0,
                "p90": 0.0,
                "p95": 0.0
            }
        }
    }

    fake_history = [
        {
            "execution_id": "previous-execution",
            "url": "https://previous-api.com",
            "status_code": 200,
            "response_time_ms": 150.0,
            "available": True
        }
    ]

    fake_grouped_history = {
        "previous-execution": fake_history
    }

    with patch(
        "main.run_monitoring",
        return_value=fake_monitoring
    ), patch(
        "main.repository.save"
    ), patch(
        "main.repository.get_all",
        return_value=fake_history
    ), patch(
        "main.repository.get_grouped_by_execution",
        return_value=fake_grouped_history
    ):

        main()

    output = capsys.readouterr().out

    assert "ADVERTENCIA: Endpoint lento" in output
    assert "Error: ConnectError" in output
    assert "DISPONIBILIDAD POR EJECUCIÓN" in output
    assert "LATENCIA PROMEDIO POR EJECUCIÓN" in output
    assert "150.00 ms" in output
