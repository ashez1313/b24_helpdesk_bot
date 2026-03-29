import json
from typing import Optional

import redis.asyncio as redis

from app.application.port.event_queue import EventQueuePort
from app.infrastructure.config.settings import Settings


class RedisEventQueue(EventQueuePort):
    def __init__(self, settings: Settings):
        self._client = redis.from_url(settings.redis_url)
        self._queue_name = "b24_events"

    async def enqueue(self, item: dict):
        await self._client.rpush(self._queue_name, json.dumps(item))

    async def dequeue(self) -> Optional[dict]:
        data = await self._client.lpop(self._queue_name)
        if not data:
            return None
        return json.loads(data)