from typing import Callable, Optional
from app.application.event.base_event import BaseEvent
from app.application.dto.chat_config_dto import ChatConfigDTO
from app.application.dto.chat_response_dto import ChatResponseDTO

from .ticket_list import TicketListCommand

class CommandFactory:
    def __init__(self):
        self._handlers: dict[str, Callable[[BaseEvent, ChatConfigDTO], ChatResponseDTO]] = {
            "/ticket_list": TicketListCommand().execute
        }

    def get_handler(self, command_name: str) -> Optional[Callable]:
        return self._handlers.get(command_name)