
from unittest.mock import patch, Mock
from monitors.http_monitor import check_endpoint


@patch("monitors.http_monitor.httpx.get")
def test_check_endpoint_success(mock_get):

    # Simulamos una respuesta HTTP 200
    mock_response = Mock()
    mock_response.status_code = 200

    mock_get.return_value = mock_response

    result = check_endpoint("https://fake-api.com/health")

    assert result["status_code"] == 200
    assert result["available"] is True
    assert result["error"] is None

    mock_get.assert_called_once()


@patch("monitors.http_monitor.httpx.get")
def test_check_endpoint_not_found(mock_get):

    # Simulamos una respuesta HTTP 404
    mock_response = Mock()
    mock_response.status_code = 404

    mock_get.return_value = mock_response

    result = check_endpoint("https://fake-api.com/not-found")

    assert result["status_code"] == 404
    assert result["available"] is False
    assert result["error"] is None


@patch("monitors.http_monitor.httpx.get")
def test_check_endpoint_connection_error(mock_get):

    import httpx

    # Simulamos un error de conexión
    mock_get.side_effect = httpx.ConnectError("Connection failed")

    result = check_endpoint("https://fake-api.com/health")

    assert result["status_code"] is None
    assert result["available"] is False
    assert result["error"] == "ConnectError"

    mock_get.assert_called_once()


@patch("monitors.http_monitor.httpx.get")
def test_check_endpoint_server_error(mock_get):
    mock_response = Mock()
    mock_response.status_code = 500
    mock_get.return_value = mock_response

    result = check_endpoint("https://fake-api.com/error")

    assert result["status_code"] == 500
    assert result["available"] is False
    assert result["error"] is None
    mock_get.assert_called_once()


@patch("monitors.http_monitor.httpx.get")
def test_check_endpoint_timeout(mock_get):
    import httpx

    mock_get.side_effect = httpx.TimeoutException("Request timed out")

    result = check_endpoint("https://fake-api.com/slow", timeout=1.0)

    assert result["status_code"] is None
    assert result["available"] is False
    assert result["error"] == "TimeoutException"

    mock_get.assert_called_once_with(
        "https://fake-api.com/slow",
        timeout=1.0,
        follow_redirects=True
    )


@patch("monitors.http_monitor.time.perf_counter")
@patch("monitors.http_monitor.httpx.get")
def test_check_endpoint_response_time(mock_get, mock_perf_counter):
    mock_response = Mock()
    mock_response.status_code = 200
    mock_get.return_value = mock_response

    mock_perf_counter.side_effect = [10.0, 10.5]

    result = check_endpoint("https://fake-api.com/health")

    assert result["response_time_ms"] == 500.0
    assert result["available"] is True
    mock_get.assert_called_once()
