import logging
from app.application.event.base_event import BaseEvent

logger = logging.getLogger(__name__)


class BotJoinChatEvent(BaseEvent):
    async def handle(self):
        logger.info(
            f"[JOIN] bot joined chat: {self.data.get('chat', {}).get('id')}")
