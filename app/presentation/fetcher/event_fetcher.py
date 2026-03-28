import asyncio
from app.application.interface.config import ConfigPort


class EventFetcher:

    def __init__(self, config: ConfigPort):
        self._config = config

    async def run(self):
        interval = self._config.get_poll_interval()

        while True:
            print(f"Fetching events (TIMEOUT: {interval}s)...")
            await asyncio.sleep(interval)