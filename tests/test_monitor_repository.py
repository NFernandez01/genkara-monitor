
from unittest.mock import patch

from monitor_repository import MonitorRepository


def test_save_delegates_to_history():

    repository = MonitorRepository()

    fake_results = [{"url": "https://fake-api.com"}]
    execution_id = "execution-123"

    with patch("monitor_repository.save_history") as mock_save:
        repository.save(fake_results, execution_id)

    mock_save.assert_called_once_with(
        fake_results,
        execution_id
    )


def test_get_all_returns_history():

    repository = MonitorRepository()

    fake_history = [
        {"url": "https://fake-api.com", "available": True}
    ]

    with patch(
        "monitor_repository.load_history",
        return_value=fake_history
    ):
        results = repository.get_all()

    assert results == fake_history


def test_get_grouped_by_execution():

    repository = MonitorRepository()

    fake_history = [
        {"execution_id": "exec-1", "url": "https://api-1.com"},
        {"execution_id": "exec-2", "url": "https://api-2.com"},
        {"execution_id": "exec-1", "url": "https://api-3.com"}
    ]

    with patch(
        "monitor_repository.load_history",
        return_value=fake_history
    ):
        grouped = repository.get_grouped_by_execution()

    assert len(grouped) == 2
    assert len(grouped["exec-1"]) == 2
    assert len(grouped["exec-2"]) == 1
