import logging
from app.application.event.base_event import BaseEvent

logger = logging.getLogger(__name__)


class BotMessageAddEvent(BaseEvent):
    async def handle(self):
        text = self.data.get("message", {}).get("text")
        logger.info(f"[MESSAGE] {text}")
