class RetryPolicy:
    def __init__(self, max_retries: int, base_delay_sec: float):
        self._max_retries = max_retries
        self._base_delay = base_delay_sec

    def get_delay(self, attempt: int) -> float:
        """
        Linear backoff:
        base_delay * attempt
        """
        return self._base_delay * attempt

    @property
    def max_retries(self) -> int:
        return self._max_retries