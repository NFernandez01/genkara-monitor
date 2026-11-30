
import uuid

from monitors.monitor_runner import run_monitor

from metrics import (
    calculate_availability,
    calculate_average_response_time,
    calculate_percentiles
)


def run_monitoring(endpoints):

    # Identificamos esta ejecución
    execution_id = str(uuid.uuid4())

    # Ejecutamos las verificaciones
    results = run_monitor(endpoints)

    # Asociamos los resultados a esta ejecución
    for result in results:
        result["execution_id"] = execution_id

    # Calculamos las métricas
    total_endpoints = len(results)

    available_count = sum(
        1 for result in results if result["available"]
    )

    unavailable_count = total_endpoints - available_count

    availability = calculate_availability(results)

    average_response_time = calculate_average_response_time(results)

    percentiles = calculate_percentiles(results)

    # Preparamos un resumen estructurado
    summary = {
        "total_endpoints": total_endpoints,
        "available_count": available_count,
        "unavailable_count": unavailable_count,
        "availability": availability,
        "average_response_time_ms": average_response_time,
        "percentiles": percentiles
    }

    return {
        "execution_id": execution_id,
        "results": results,
        "summary": summary
    }
