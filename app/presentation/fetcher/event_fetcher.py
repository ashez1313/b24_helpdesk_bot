import asyncio
import logging

from app.application.port.config import ConfigPort
from app.application.port.bitrix.bot_client import BitrixBotClientPort
from app.application.port.event_queue import EventQueuePort


logger = logging.getLogger(__name__)


class EventFetcher:

    def __init__(
        self,
        config: ConfigPort,
        bot_client: BitrixBotClientPort,
        event_queue: EventQueuePort,
    ):
        self._config = config
        self._bot_client = bot_client
        self._event_queue = event_queue

    async def run(self):
        interval_ms = self._config.get_poll_interval()
        interval_sec = interval_ms / 1000

        while True:
            try:
                offset = await self._event_queue.get_offset()

                response = await self._bot_client.get_events(offset)

                events = response["events"]
                next_offset = response["next_offset"]

                if events:
                    logger.info(f"Fetched {len(events)} events")

                for event in events:
                    await self._event_queue.enqueue(event)

                if next_offset is not None:
                    await self._event_queue.set_offset(next_offset)

            except Exception as e:
                logger.error(f"Event fetch error: {e}")

            await asyncio.sleep(interval_sec)