import asyncio
import logging

from app.application.port.event_queue import EventQueuePort
from app.application.event.event_router import EventRouter


logger = logging.getLogger(__name__)


class Worker:
    def __init__(
        self,
        event_queue: EventQueuePort,
        router: EventRouter,
    ):
        self._event_queue = event_queue
        self._router = router

    async def run(self):
        while True:
            item = await self._event_queue.dequeue()

            if not item:
                await asyncio.sleep(1)
                continue

            event = self._router.resolve(item)

            if not event:
                continue

            try:
                await event.handle()
            except Exception as e:
                logger.error(f"Event processing failed: {e}")