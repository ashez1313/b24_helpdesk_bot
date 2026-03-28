from abc import ABC, abstractmethod


class QueuePort(ABC):

    @abstractmethod
    async def enqueue(self, item: dict):
        pass

    @abstractmethod
    async def dequeue(self) -> dict | None:
        pass