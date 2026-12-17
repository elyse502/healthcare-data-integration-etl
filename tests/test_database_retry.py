from unittest.mock import MagicMock, call

import pytest
from sqlalchemy.exc import DBAPIError

from src.database.retry import (
    execute_with_retry,
    is_commit_outcome_unknown,
    is_transient_database_error,
)


def make_database_error(
    sqlstate=None,
    connection_invalidated=False,
):
    original_error = Exception("Database operation failed")

    if sqlstate:
        original_error.pgcode = sqlstate

    return DBAPIError(
        statement="SELECT 1",
        params={},
        orig=original_error,
        connection_invalidated=connection_invalidated,
    )


@pytest.mark.parametrize(
    "sqlstate",
    [
        "08006",
        "40001",
        "40P01",
        "55P03",
        "57P01",
        "57P02",
        "57P03",
    ],
)
def test_identifies_transient_database_errors(sqlstate):
    error = make_database_error(sqlstate=sqlstate)

    assert is_transient_database_error(error) is True


def test_identifies_invalidated_connection_as_transient():
    error = make_database_error(
        connection_invalidated=True,
    )

    assert is_transient_database_error(error) is True


@pytest.mark.parametrize(
    "sqlstate",
    [
        "23505",
        "23503",
        "42601",
        "28P01",
    ],
)
def test_rejects_permanent_database_errors(sqlstate):
    error = make_database_error(sqlstate=sqlstate)

    assert is_transient_database_error(error) is False


def test_retries_transient_database_error():
    operation = MagicMock(
        side_effect=[
            make_database_error(sqlstate="40001"),
            "success",
        ],
    )

    sleep = MagicMock()

    result = execute_with_retry(
        operation=operation,
        max_retries=3,
        base_delay=1.0,
        max_delay=8.0,
        sleep=sleep,
    )

    assert result == "success"
    assert operation.call_count == 2
    sleep.assert_called_once_with(1.0)


def test_uses_exponential_backoff():
    operation = MagicMock(
        side_effect=[
            make_database_error(sqlstate="40001"),
            make_database_error(sqlstate="40001"),
            make_database_error(sqlstate="40001"),
            "success",
        ],
    )

    sleep = MagicMock()

    result = execute_with_retry(
        operation=operation,
        max_retries=3,
        base_delay=1.0,
        max_delay=8.0,
        sleep=sleep,
    )

    assert result == "success"
    assert sleep.call_args_list == [
        call(1.0),
        call(2.0),
        call(4.0),
    ]


def test_caps_exponential_backoff_at_maximum_delay():
    operation = MagicMock(
        side_effect=[
            make_database_error(sqlstate="40001"),
            make_database_error(sqlstate="40001"),
            make_database_error(sqlstate="40001"),
            "success",
        ],
    )

    sleep = MagicMock()

    execute_with_retry(
        operation=operation,
        max_retries=3,
        base_delay=2.0,
        max_delay=3.0,
        sleep=sleep,
    )

    assert sleep.call_args_list == [
        call(2.0),
        call(3.0),
        call(3.0),
    ]


def test_stops_after_maximum_retries():
    error = make_database_error(sqlstate="40001")

    operation = MagicMock(side_effect=error)
    sleep = MagicMock()

    with pytest.raises(DBAPIError):
        execute_with_retry(
            operation=operation,
            max_retries=2,
            base_delay=1.0,
            max_delay=8.0,
            sleep=sleep,
        )

    assert operation.call_count == 3
    assert sleep.call_args_list == [
        call(1.0),
        call(2.0),
    ]


def test_does_not_retry_permanent_database_error():
    error = make_database_error(sqlstate="23505")

    operation = MagicMock(side_effect=error)
    sleep = MagicMock()

    with pytest.raises(DBAPIError):
        execute_with_retry(
            operation=operation,
            max_retries=3,
            sleep=sleep,
        )

    operation.assert_called_once()
    sleep.assert_not_called()


@pytest.mark.parametrize(
    ("max_retries", "base_delay", "max_delay"),
    [
        (-1, 1.0, 8.0),
        (3, -1.0, 8.0),
        (3, 1.0, -1.0),
    ],
)
def test_rejects_negative_retry_configuration(
    max_retries,
    base_delay,
    max_delay,
):
    with pytest.raises(ValueError):
        execute_with_retry(
            operation=MagicMock(),
            max_retries=max_retries,
            base_delay=base_delay,
            max_delay=max_delay,
        )


@pytest.mark.parametrize(
    "sqlstate",
    [
        "08006",
        "57P01",
        "57P02",
        "57P03",
    ],
)
def test_identifies_uncertain_commit_outcomes(sqlstate):
    error = make_database_error(sqlstate=sqlstate)

    assert is_commit_outcome_unknown(error) is True


def test_identifies_invalidated_connection_as_uncertain_commit():
    error = make_database_error(
        connection_invalidated=True,
    )

    assert is_commit_outcome_unknown(error) is True


@pytest.mark.parametrize(
    "sqlstate",
    [
        "40001",
        "40P01",
        "55P03",
        "23505",
    ],
)
def test_identifies_confirmed_transaction_errors(sqlstate):
    error = make_database_error(sqlstate=sqlstate)

    assert is_commit_outcome_unknown(error) is False
