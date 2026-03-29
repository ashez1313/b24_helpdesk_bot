import logging
from app.application.event.base_event import BaseEvent

logger = logging.getLogger(__name__)


class BotDeleteEvent(BaseEvent):
    async def handle(self):
        logger.info("[DELETE] bot removed")
