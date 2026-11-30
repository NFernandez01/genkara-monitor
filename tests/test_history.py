from history import (
    save_history,
    load_history
)

def test_save_and_load_history(tmp_path, monkeypatch):

    csv_file = tmp_path / "history.csv"

    monkeypatch.setattr("history.CSV_FILE", str(csv_file))

    results = [
        {
            "url": "https://fake-api.com",
            "status_code": 200,
            "response_time_ms": 150.5,
            "available": True,
            "error": None
        }
    ]

    execution_id = "test-123"

    save_history(results, execution_id)

    historical_results = load_history()

    assert len(historical_results) == 1
    assert historical_results[0]["execution_id"] == execution_id
    assert historical_results[0]["status_code"] == 200
    assert historical_results[0]["response_time_ms"] == 150.5
    assert historical_results[0]["available"] is True


def test_load_history_without_file(tmp_path, monkeypatch):

    csv_file = tmp_path / "history.csv"

    monkeypatch.setattr("history.CSV_FILE", str(csv_file))

    results = load_history()

    assert results == []


def test_load_history_with_empty_values(tmp_path, monkeypatch):

    csv_file = tmp_path / "history.csv"

    monkeypatch.setattr("history.CSV_FILE", str(csv_file))

    csv_file.write_text(
        "execution_id,date,url,status_code,response_time_ms,available,error\n"
        "exec-1,2026-11-30,https://fake-api.com,,,False,ConnectError\n",
        encoding="utf-8"
    )

    results = load_history()

    assert len(results) == 1
    assert results[0]["status_code"] is None
    assert results[0]["response_time_ms"] is None
    assert results[0]["available"] is False
