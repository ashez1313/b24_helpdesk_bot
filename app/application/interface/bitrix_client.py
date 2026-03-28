from abc import ABC, abstractmethod


class BitrixClientPort(ABC):

    @abstractmethod
    async def get_events(self):
        pass

    @abstractmethod
    async def send_message(self, chat_id: int, message: str):
        pass