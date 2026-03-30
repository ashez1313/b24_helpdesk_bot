from typing import Callable, Optional
from app.application.event.base_event import BaseEvent
from app.application.dto.chat_config_dto import ChatConfigDTO
from app.application.dto.chat_response_dto import ChatResponseDTO

from .last_tickets import LastTicketsCommand

class CommandFactory:
    def __init__(self, bot_client, settings, messages_provider):
        self._handlers = {
            "/last_tickets": LastTicketsCommand(
                bot_client,
                settings,
                messages_provider
            ).execute
        }

    def get_handler(self, command_name: str):
        return self._handlers.get(command_name)