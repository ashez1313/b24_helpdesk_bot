import asyncio
import logging

from app.application.port.event_queue import EventQueuePort


logger = logging.getLogger(__name__)


class Worker:
    def __init__(self, event_queue: EventQueuePort):
        self._event_queue = event_queue

    async def run(self):
        while True:
            item = await self._event_queue.dequeue()

            if not item:
                await asyncio.sleep(1)
                continue

            logger.info(f"Processing event: {item}")