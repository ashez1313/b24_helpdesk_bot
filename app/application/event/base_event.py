from abc import ABC, abstractmethod


class BaseEvent(ABC):
    def __init__(self, raw: dict):
        self.raw = raw
        self.event_id = raw.get("eventId")
        self.type = raw.get("type")
        self.data = raw.get("data", {})

    @abstractmethod
    async def handle(self):
        pass
