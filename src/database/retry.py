import time
from collections.abc import Callable
from typing import TypeVar

from sqlalchemy.exc import DBAPIError

from src.config.settings import settings
from src.logging.logger import logger

T = TypeVar("T")


class CommitOutcomeUnknownError(RuntimeError):
    """Raised when a database commit outcome cannot be confirmed."""


TRANSIENT_SQLSTATE_CODES = {
    "40001",  # Serialization failure
    "40P01",  # Deadlock detected
    "55P03",  # Lock not available
    "57P01",  # Admin shutdown
    "57P02",  # Crash shutdown
    "57P03",  # Cannot connect now
}


def is_transient_database_error(error: DBAPIError) -> bool:
    """Determine whether a database error is safe to retry."""

    if error.connection_invalidated:
        return True

    original_error = error.orig
    sqlstate = getattr(original_error, "pgcode", None)

    if sqlstate is None:
        sqlstate = getattr(original_error, "sqlstate", None)

    if sqlstate is None:
        return False

    return sqlstate.startswith("08") or sqlstate in TRANSIENT_SQLSTATE_CODES


def is_commit_outcome_unknown(error: DBAPIError) -> bool:
    """Identify database errors with an uncertain commit outcome."""

    if error.connection_invalidated:
        return True

    original_error = error.orig

    sqlstate = getattr(original_error, "pgcode", None)

    if sqlstate is None:
        sqlstate = getattr(original_error, "sqlstate", None)

    if sqlstate is None:
        return False

    return sqlstate.startswith("08") or sqlstate in {
        "57P01",
        "57P02",
        "57P03",
    }


def execute_with_retry(
    operation: Callable[[], T],
    max_retries: int | None = None,
    base_delay: float | None = None,
    max_delay: float | None = None,
    sleep: Callable[[float], None] | None = None,
) -> T:
    """Execute a database operation with controlled retries."""

    retries = settings.db_max_retries if max_retries is None else max_retries

    initial_delay = settings.db_retry_base_delay if base_delay is None else base_delay

    delay_limit = settings.db_retry_max_delay if max_delay is None else max_delay

    sleep_function = sleep if sleep is not None else time.sleep

    if retries < 0:
        raise ValueError("max_retries must not be negative")

    if initial_delay < 0 or delay_limit < 0:
        raise ValueError("Retry delays must not be negative")

    for attempt in range(retries + 1):
        try:
            return operation()

        except DBAPIError as error:
            if attempt >= retries or not is_transient_database_error(error):
                raise

            delay = min(
                initial_delay * (2**attempt),
                delay_limit,
            )

            logger.warning(
                "Transient database failure. Retrying attempt %s/%s in %.2f seconds.",
                attempt + 1,
                retries,
                delay,
                exc_info=True,
            )

            sleep_function(delay)

    raise RuntimeError("Database retry execution ended unexpectedly")
