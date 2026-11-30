
import os
from dotenv import load_dotenv

load_dotenv()

def get_int_env(name, default, minimum=1):
    value = os.getenv(name, str(default))

    try:
        result = int(value)
    except ValueError:
        raise ValueError(
            f"La variable {name} debe ser un número entero."
        )

    if result < minimum:
        raise ValueError(
            f"La variable {name} debe ser mayor o igual a {minimum}."
        )

    return result


def get_float_env(name, default, minimum=0.1):
    value = os.getenv(name, str(default))

    try:
        result = float(value)
    except ValueError:
        raise ValueError(
            f"La variable {name} debe ser un número decimal."
        )

    if result < minimum:
        raise ValueError(
            f"La variable {name} debe ser mayor o igual a {minimum}."
        )

    return result


SLOW_RESPONSE_THRESHOLD_MS = get_int_env(
    "SLOW_RESPONSE_THRESHOLD_MS",
    2000
)

REQUEST_TIMEOUT_SECONDS = get_float_env(
    "REQUEST_TIMEOUT_SECONDS",
    5.0
)

MAX_WORKERS = get_int_env(
    "MAX_WORKERS",
    5
)

ENVIRONMENT = os.getenv("ENVIRONMENT", "development")

