
from history import (
    save_history,
    load_history
)


class MonitorRepository:

    def save(self, results, execution_id):
        save_history(results, execution_id)

    def get_all(self):
        return load_history()

    def get_grouped_by_execution(self):

        results = self.get_all()

        grouped_results = {}

        for result in results:

            execution_id = result["execution_id"]

            if execution_id not in grouped_results:
                grouped_results[execution_id] = []

            grouped_results[execution_id].append(result)

        return grouped_results
