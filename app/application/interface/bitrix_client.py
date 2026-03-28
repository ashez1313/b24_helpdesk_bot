from abc import ABC, abstractmethod
from typing import Any, Dict, List


class BitrixClientPort(ABC):

    @abstractmethod
    async def get_bot(self, code: str) -> Dict[str, Any] | None:
        pass

    @abstractmethod
    async def register_bot(self, data: Dict[str, Any]) -> int:
        pass

    @abstractmethod
    async def register_command(self, data: Dict[str, Any]) -> None:
        pass

    @abstractmethod
    async def get_events(self) -> List[Dict[str, Any]]:
        pass

    @abstractmethod
    async def send_message(self, chat_id: int, message: str) -> None:
        pass

    @abstractmethod
    async def get_crm_items(
        self,
        entity_type_id: int,
        filter: Dict[str, Any],
        select: List[str],
    ) -> List[Dict[str, Any]]:
        pass