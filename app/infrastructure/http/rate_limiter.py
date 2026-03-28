import asyncio


class RateLimiter:
    def __init__(self, delay_sec: float):
        self._delay = delay_sec
        self._lock = asyncio.Lock()

    async def wait(self):
        async with self._lock:
            await asyncio.sleep(self._delay)