from abc import ABC, abstractmethod


class EventQueuePort(ABC):

    @abstractmethod
    async def enqueue(self, item: dict):
        pass

    @abstractmethod
    async def dequeue(self) -> dict | None:
        pass