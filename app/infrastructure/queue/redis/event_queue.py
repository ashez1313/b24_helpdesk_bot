import json
from typing import Optional

import redis.asyncio as redis

from app.application.port.event_queue import EventQueuePort
from app.infrastructure.config.settings import Settings


class RedisEventQueue(EventQueuePort):
    QUEUE_NAME = "b24_events"
    OFFSET_KEY = "b24_events_offset"

    def __init__(self, settings: Settings):
        self._client = redis.from_url(settings.redis_url)

    # --- queue ---

    async def enqueue(self, item: dict):
        await self._client.rpush(self.QUEUE_NAME, json.dumps(item))

    async def dequeue(self) -> Optional[dict]:
        data = await self._client.lpop(self.QUEUE_NAME)
        if not data:
            return None
        return json.loads(data)

    # --- offset ---

    async def get_offset(self) -> int | None:
        value = await self._client.get(self.OFFSET_KEY)
        if value is None:
            return None
        return int(value)

    async def set_offset(self, offset: int):
        await self._client.set(self.OFFSET_KEY, offset)