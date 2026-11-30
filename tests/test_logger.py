
from logging.handlers import RotatingFileHandler

from logger import (
    get_logger,
    LOG_LEVEL,
    file_handler,
    console_handler
)


def test_get_logger_returns_logger():
    logger = get_logger("TEST_LOGGER")

    assert logger.name == "TEST_LOGGER"


def test_logger_has_correct_level():
    logger = get_logger("TEST_LOGGER_LEVEL")

    assert logger.level == LOG_LEVEL


def test_logger_has_console_handler():
    logger = get_logger("TEST_LOGGER_CONSOLE")

    assert console_handler in logger.handlers


def test_logger_has_file_handler():
    logger = get_logger("TEST_LOGGER_FILE")

    assert file_handler in logger.handlers


def test_file_handler_rotation_configuration():

    assert isinstance(file_handler, RotatingFileHandler)

    assert file_handler.maxBytes == 1_000_000

    assert file_handler.backupCount == 3
