
from concurrent.futures import ThreadPoolExecutor, wait, FIRST_COMPLETED

from monitors.http_monitor import check_endpoint
from config import REQUEST_TIMEOUT_SECONDS, MAX_WORKERS
from logger import get_logger


logger = get_logger(__name__)


def run_monitor(endpoints):

    results = [None] * len(endpoints)

    logger.info(
        "Iniciando monitoreo concurrente | Endpoints: %s | Workers: %s",
        len(endpoints),
        MAX_WORKERS
    )

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:

        endpoint_iterator = iter(enumerate(endpoints))
        futures = {}

        # Enviamos inicialmente hasta MAX_WORKERS tareas.
        for _ in range(MAX_WORKERS):

            try:
                index, url = next(endpoint_iterator)
            except StopIteration:
                break

            future = executor.submit(
                check_endpoint,
                url,
                timeout=REQUEST_TIMEOUT_SECONDS
            )

            futures[future] = (index, url)

        # Mientras haya tareas pendientes o ejecutándose.
        while futures:

            completed, _ = wait(
                futures,
                return_when=FIRST_COMPLETED
            )

            for future in completed:

                index, url = futures.pop(future)

                try:
                    results[index] = future.result()

                except Exception as error:

                    logger.exception(
                        "Error inesperado monitoreando %s",
                        url
                    )

                    results[index] = {
                        "url": url,
                        "status_code": None,
                        "response_time_ms": None,
                        "available": False,
                        "error": f"UnexpectedError: {type(error).__name__}"
                    }

                # Cuando termina una tarea, enviamos otra.
                try:
                    next_index, next_url = next(endpoint_iterator)
                except StopIteration:
                    continue

                next_future = executor.submit(
                    check_endpoint,
                    next_url,
                    timeout=REQUEST_TIMEOUT_SECONDS
                )

                futures[next_future] = (next_index, next_url)

    logger.info(
        "Monitoreo concurrente finalizado | Resultados: %s",
        len(results)
    )

    return results
