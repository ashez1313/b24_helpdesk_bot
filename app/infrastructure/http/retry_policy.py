import asyncio
import logging
from typing import Callable, Type

logger = logging.getLogger(__name__)

class RetryPolicy:
    """
    Handles retries policy
    """

    def __init__(
        self,
        max_retries: int,
        base_delay_sec: float,
        retry_on: tuple[Type[Exception], ...] = (Exception,),
    ):
        self._max_retries = max_retries
        self._base_delay = base_delay_sec
        self._retry_on = retry_on

    def get_linear_delay(self, attempt: int) -> float:
        """Linear delay"""
        return self._base_delay * attempt

    async def execute(self, func: Callable, *args, **kwargs):
        last_exc = None
        for attempt in range(1, self._max_retries + 1):
            try:
                return await func(*args, **kwargs)
            except self._retry_on as e:
                last_exc = e
                if attempt < self._max_retries:
                    delay = self.get_linear_delay(attempt)
                    logger.warning(f"[RetryPolicy] attempt={attempt} failed: {e}")
                    logger.info(f"[RetryPolicy] retrying in {delay:.2f}s")
                    await asyncio.sleep(delay)
                else:
                    logger.error(f"[RetryPolicy] max retries exceeded ({self._max_retries})")
                    raise
            except Exception as e:
                # we should not retry on this exception type, so we re-raise it
                logger.error(f"[RetryPolicy] non-retriable error: {e}")
                raise

        raise last_exc

    @property
    def max_retries(self) -> int:
        return self._max_retries