
from logging.handlers import RotatingFileHandler
import logging


def test_log_file_rotation(tmp_path):

    log_file = tmp_path / "test.log"

    handler = RotatingFileHandler(
        filename=log_file,
        maxBytes=100,
        backupCount=2,
        encoding="utf-8"
    )

    logger = logging.getLogger("ROTATION_TEST")
    logger.setLevel(logging.INFO)
    logger.addHandler(handler)
    logger.propagate = False

    try:
        for i in range(20):
            logger.info("Mensaje de prueba numero %s", i)

        handler.flush()

        assert log_file.exists()
        assert (tmp_path / "test.log.1").exists()

    finally:
        logger.removeHandler(handler)
        handler.close()
