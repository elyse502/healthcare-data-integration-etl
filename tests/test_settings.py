import importlib

import pytest

import src.config.settings as settings_module


@pytest.fixture(autouse=True)
def restore_settings_module(monkeypatch):
    yield

    monkeypatch.undo()
    importlib.reload(settings_module)


def test_settings_load_database_retry_defaults(monkeypatch):
    monkeypatch.delenv("DB_MAX_RETRIES", raising=False)
    monkeypatch.delenv("DB_RETRY_BASE_DELAY", raising=False)
    monkeypatch.delenv("DB_RETRY_MAX_DELAY", raising=False)

    module = importlib.reload(settings_module)

    assert module.settings.db_max_retries == 3
    assert module.settings.db_retry_base_delay == 1.0
    assert module.settings.db_retry_max_delay == 8.0


def test_settings_load_custom_database_retry_values(monkeypatch):
    monkeypatch.setenv("DB_MAX_RETRIES", "5")
    monkeypatch.setenv("DB_RETRY_BASE_DELAY", "0.5")
    monkeypatch.setenv("DB_RETRY_MAX_DELAY", "10.0")

    module = importlib.reload(settings_module)

    assert module.settings.db_max_retries == 5
    assert module.settings.db_retry_base_delay == 0.5
    assert module.settings.db_retry_max_delay == 10.0
