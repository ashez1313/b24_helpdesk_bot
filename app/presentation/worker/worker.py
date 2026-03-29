import asyncio
import logging

from app.application.port.event_queue import EventQueuePort
from app.application.event.event_router import EventRouter
from app.application.port.bitrix.bot_client import BitrixBotClientPort


logger = logging.getLogger(__name__)


class Worker:
    def __init__(
        self,
        event_queue: EventQueuePort,
        router: EventRouter,
        bot_client: BitrixBotClientPort,
    ):
        self._event_queue = event_queue
        self._router = router
        self._bot_client = bot_client

    async def run(self):
        while True:
            item = await self._event_queue.dequeue()

            if not item:
                await asyncio.sleep(1)
                continue

            try:
                dialog_id = item.get("data", {}).get("chat", {}).get("dialogId")

                # typing...
                if dialog_id:   
                    await self._bot_client.send_input_action(dialog_id)

                await self._router.route(item, self._bot_client)
            except Exception as e:
                logger.error(f"Event processing failed: {e}")