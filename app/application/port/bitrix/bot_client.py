from abc import ABC, abstractmethod
from typing import Any, Dict, List

from app.application.dto.chat_response_dto import ChatResponseDTO

class BitrixBotClientPort(ABC):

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
    async def send_input_action(self, dialog_id: str) -> None:
        pass

    @abstractmethod
    async def get_company_title(self, company_id: int) -> str | None:
        pass

    @abstractmethod
    async def send_message(self, response: ChatResponseDTO) -> None:
        pass