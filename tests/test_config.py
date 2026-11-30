from config import get_int_env, get_float_env
import pytest

def test_get_int_env_with_valid_value(monkeypatch):
    monkeypatch.setenv("TEST_THRESHOLD", "3000")

    result = get_int_env("TEST_THRESHOLD", 2000)

    assert result == 3000


def test_get_int_env_with_invalid_value(monkeypatch):
    monkeypatch.setenv("TEST_THRESHOLD", "abc")

    with pytest.raises(ValueError) as error:
        get_int_env("TEST_THRESHOLD", 2000)

    assert str(error.value) == (
        "La variable TEST_THRESHOLD debe ser un número entero."
    )



def test_get_int_env_with_value_below_minimum(monkeypatch):
    monkeypatch.setenv("TEST_THRESHOLD", "0")

    with pytest.raises(ValueError) as error:
        get_int_env("TEST_THRESHOLD", 2000)

    assert str(error.value) == (
        "La variable TEST_THRESHOLD debe ser mayor o igual a 1."
    )


def test_get_float_env_with_valid_value(monkeypatch):
    monkeypatch.setenv("TEST_TIMEOUT", "8.5")

    result = get_float_env("TEST_TIMEOUT", 5.0)

    assert result == 8.5


def test_get_float_env_with_invalid_value(monkeypatch):
    monkeypatch.setenv("TEST_TIMEOUT", "abc")

    with pytest.raises(ValueError) as error:
        get_float_env("TEST_TIMEOUT", 5.0)

    assert str(error.value) == (
        "La variable TEST_TIMEOUT debe ser un número decimal."
    )


def test_get_float_env_with_value_below_minimum(monkeypatch):
    monkeypatch.setenv("TEST_TIMEOUT", "0.05")

    with pytest.raises(ValueError) as error:
        get_float_env("TEST_TIMEOUT", 5.0)

    assert str(error.value) == (
        "La variable TEST_TIMEOUT debe ser mayor o igual a 0.1."
    )
