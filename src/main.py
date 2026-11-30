
from config import SLOW_RESPONSE_THRESHOLD_MS
from monitor_service import run_monitoring
from monitor_repository import MonitorRepository
from logger import get_logger

logger = get_logger(__name__)

repository = MonitorRepository()

def main():

    logger.info("=== GENKARA API MONITOR INICIADO ===")

    endpoints = [
        "https://httpbin.org/status/200",
        "https://httpbin.org/status/404",
        "https://httpbin.org/delay/2"
    ]

    logger.info(
        "Cantidad de endpoints configurados: %s",
        len(endpoints)
    )

    print("=== GENKARA API MONITOR ===")

    # Ejecutamos el servicio de monitoreo
    monitoring = run_monitoring(endpoints)

    execution_id = monitoring["execution_id"]
    results = monitoring["results"]
    summary = monitoring["summary"]

    logger.info(
        "Monitoreo finalizado. Resultados obtenidos: %s",
        len(results)
    )

    # Mostramos los resultados individuales
    for result in results:

        print("\n------------------------------")
        print(f"URL: {result['url']}")
        print(f"Estado HTTP: {result['status_code']}")
        print(f"Tiempo: {result['response_time_ms']} ms")
        print(f"Disponible: {result['available']}")

        if result["error"]:
            print(f"Error: {result['error']}")

        if result["response_time_ms"] is not None:

            if result["response_time_ms"] > SLOW_RESPONSE_THRESHOLD_MS:

                print(
                    f"ADVERTENCIA: Endpoint lento "
                    f"({result['response_time_ms']} ms)"
                )

    # Guardamos los resultados históricos
    repository.save(results, execution_id)

    logger.info("Histórico guardado correctamente.")

    # Cargamos todo el histórico
    historical_results = repository.get_all()

    print("\n=== HISTÓRICO ===")
    print(f"Total de registros históricos: {len(historical_results)}")

    grouped_history = repository.get_grouped_by_execution()

    # Mostramos las ejecuciones históricas
    print("\n=== EJECUCIONES HISTÓRICAS ===")

    for historical_execution_id, execution_results in grouped_history.items():

        print(f"\nEjecución: {historical_execution_id}")
        print(f"Cantidad de endpoints: {len(execution_results)}")

    # Disponibilidad por ejecución
    print("\n=== DISPONIBILIDAD POR EJECUCIÓN ===")

    for historical_execution_id, execution_results in grouped_history.items():

        total_endpoints = len(execution_results)

        available_count = sum(
            1 for result in execution_results if result["available"]
        )

        if total_endpoints > 0:
            availability = (available_count / total_endpoints) * 100
        else:
            availability = 0

        print(f"\nEjecución: {historical_execution_id}")
        print(f"Total endpoints: {total_endpoints}")
        print(f"Disponibles: {available_count}")
        print(f"Disponibilidad: {availability:.2f}%")

    # Latencia promedio por ejecución
    print("\n=== LATENCIA PROMEDIO POR EJECUCIÓN ===")

    for historical_execution_id, execution_results in grouped_history.items():

        response_times = [
            result["response_time_ms"]
            for result in execution_results
            if result["status_code"] is not None
            and result["response_time_ms"] is not None
        ]

        if response_times:
            average_response_time = sum(response_times) / len(response_times)
        else:
            average_response_time = 0

        print(f"\nEjecución: {historical_execution_id}")
        print(f"Latencia promedio: {average_response_time:.2f} ms")

    # Resumen de la ejecución actual
    print("\n=== RESUMEN ===")

    print(f"Total de endpoints: {summary['total_endpoints']}")
    print(f"Disponibles: {summary['available_count']}")
    print(f"No disponibles: {summary['unavailable_count']}")
    print(f"Disponibilidad: {summary['availability']:.2f}%")

    print(
        f"Latencia promedio: "
        f"{summary['average_response_time_ms']:.2f} ms"
    )

    # Percentiles de latencia
    print("\n=== PERCENTILES (ENDPOINTS EXITOSOS) ===")

    print(f"P50: {summary['percentiles']['p50']:.2f} ms")
    print(f"P90: {summary['percentiles']['p90']:.2f} ms")
    print(f"P95: {summary['percentiles']['p95']:.2f} ms")

    logger.info("=== GENKARA API MONITOR FINALIZADO ===")


if __name__ == "__main__":
    main()
