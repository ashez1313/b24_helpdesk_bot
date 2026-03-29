from abc import ABC, abstractmethod
from typing import Optional


class EventQueuePort(ABC):

    @abstractmethod
    async def enqueue(self, item: dict):
        pass

    @abstractmethod
    async def dequeue(self) -> Optional[dict]:
        pass

    @abstractmethod
    async def get_offset(self) -> int | None:
        pass

    @abstractmethod
    async def set_offset(self, offset: int):
        pass