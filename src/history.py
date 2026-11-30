
import csv
import os
from datetime import datetime


CSV_FILE = "reports/history.csv"


def save_history(results, execution_id):
    os.makedirs("reports", exist_ok=True)

    file_exists = (
        os.path.isfile(CSV_FILE)
        and os.path.getsize(CSV_FILE) > 0
    )

    execution_date = datetime.now().isoformat(timespec="seconds")

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "execution_id",
                "date",
                "url",
                "status_code",
                "response_time_ms",
                "available",
                "error"
            ]
        )

        if not file_exists:
            writer.writeheader()

        for result in results:
            writer.writerow({
                "execution_id": execution_id,
                "date": execution_date,
                "url": result["url"],
                "status_code": result["status_code"],
                "response_time_ms": result["response_time_ms"],
                "available": result["available"],
                "error": result["error"]
            })


def load_history():
    results = []

    if not os.path.exists(CSV_FILE):
        return results

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["available"] = row["available"] == "True"

            if row["response_time_ms"]:
                row["response_time_ms"] = float(row["response_time_ms"])
            else:
                row["response_time_ms"] = None

            if row["status_code"] and row["status_code"] != "None":
                row["status_code"] = int(row["status_code"])
            else:
                row["status_code"] = None

            results.append(row)

    return results
