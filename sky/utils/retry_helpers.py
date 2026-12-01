"""Helpers for retrying cloud API calls."""
import time
from typing import Callable, TypeVar

T = TypeVar('T')


def retry_call(fn: Callable[[], T], attempts: int = 3, delay: float = 1.0) -> T:
    """Call fn, retrying on exceptions up to `attempts` times."""
    last_error: Exception = RuntimeError('no attempt made')
    for attempt in range(attempts):
        try:
            return fn()
        except Exception as e:  # pylint: disable=broad-except
            last_error = e
            # TODO: back off exponentially instead of a fixed delay.
            time.sleep(delay * (attempt + 1))
    raise last_error
