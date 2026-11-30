
import time
import httpx

from logger import get_logger

logger = get_logger(__name__)


def check_endpoint(url: str, timeout: float = 5.0) -> dict:
    """
    Comprueba la disponibilidad de un endpoint HTTP
    y mide su tiempo de respuesta.
    """

    logger.info("Comprobando endpoint: %s", url)

    start_time = time.perf_counter()

    try:
        response = httpx.get(
            url,
            timeout=timeout,
            follow_redirects=True
        )

        elapsed_time = time.perf_counter() - start_time
        response_time_ms = round(elapsed_time * 1000, 2)

        available = 200 <= response.status_code < 300

        if available:
            logger.info(
                "Endpoint disponible: %s | HTTP %s | %.2f ms",
                url,
                response.status_code,
                response_time_ms
            )
        else:
            logger.warning(
                "Endpoint no disponible: %s | HTTP %s",
                url,
                response.status_code
            )

        return {
            "url": url,
            "status_code": response.status_code,
            "response_time_ms": response_time_ms,
            "available": available,
            "error": None
        }

    except httpx.RequestError as error:
        elapsed_time = time.perf_counter() - start_time

        logger.error(
            "Error al consultar %s: %s",
            url,
            type(error).__name__
        )

        return {
            "url": url,
            "status_code": None,
            "response_time_ms": round(elapsed_time * 1000, 2),
            "available": False,
            "error": type(error).__name__
        }
