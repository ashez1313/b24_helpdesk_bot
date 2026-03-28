import asyncio
from app.application.port.config import ConfigPort


class EventFetcher:

    def __init__(self, config: ConfigPort):
        self._config = config

    async def run(self):
        interval_ms = self._config.get_poll_interval()
        interval_seconds = interval_ms / 1000

        while True:
            print(f"Fetching events (timeout: {interval_seconds} s)...")
            await asyncio.sleep(interval_seconds)