from app.application.event.base_event import BaseEvent
from app.application.dto.chat_config_dto import ChatConfigDTO
from app.application.event.command.command_factory import CommandFactory
from app.application.dto.chat_response_dto import ChatResponseDTO
import logging

logger = logging.getLogger(__name__)


class ReplyChatUseCase:
    def __init__(self, command_factory: CommandFactory):
        self.command_factory = command_factory

    async def handle_greeting(self, event: BaseEvent, chat_cfg: ChatConfigDTO) -> ChatResponseDTO:
        dialog_id = event.data.get("chat", {}).get("dialogId")
        if event.data.get("type") == "ONIMBOTV2JOINCHAT":
            text = f"Welcome to {chat_cfg.type} chat!"
        else:  # ONIMBOTV2MESSAGEADD
            text = f"Hello from {chat_cfg.type} chat!"
        logger.info(f"[GREETING] {text}")
        return ChatResponseDTO(dialog_id=dialog_id, text=text)

    async def handle_command(self, event: BaseEvent, chat_cfg: ChatConfigDTO) -> ChatResponseDTO:
        dialog_id = event.data.get("chat", {}).get("dialogId")
        cmd_text = event.data.get("command", {}).get("command", "")
        logger.info(f"[COMMAND] {cmd_text}")

        handler = self.command_factory.get_handler(cmd_text)
        if handler:
            return await handler(event, chat_cfg)
        else:
            return ChatResponseDTO(dialog_id=dialog_id, text=f"Unknown command: {cmd_text}")