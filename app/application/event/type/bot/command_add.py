import logging
from app.application.event.base_event import BaseEvent

logger = logging.getLogger(__name__)


class BotCommandAddEvent(BaseEvent):
    async def handle(self):
        cmd = self.data.get("command", {}).get("command")
        logger.info(f"[COMMAND] {cmd}")
