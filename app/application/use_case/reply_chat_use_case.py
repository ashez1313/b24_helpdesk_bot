from app.application.event.base_event import BaseEvent
from app.application.dto.chat_config_dto import ChatConfigDTO
from app.application.event.command.command_factory import CommandFactory
from app.application.dto.chat_response_dto import ChatResponseDTO
from app.application.builder.message_builder import MessageBuilder
from app.application.provider.messages_provider import MessagesProvider
import logging

logger = logging.getLogger(__name__)


class ReplyChatUseCase:
    """
    Handles replies to chats in Bitrix24, with multi-language support and attach messages.
    """

    def __init__(self, command_factory: CommandFactory, messages_provider: MessagesProvider):
        self.command_factory = command_factory
        self.messages_provider = messages_provider

    async def handle_greeting(self, event: BaseEvent, chat_cfg: ChatConfigDTO, lang: str = "ru") -> ChatResponseDTO:
        dialog_id = event.data.get("chat", {}).get("dialogId")

        msg_data = self.messages_provider.get(
            "welcome", chat_type=chat_cfg.type, lang=lang)

        text = msg_data.get("text", "")
        attach_text = msg_data.get("attach")

        btn_text = self.messages_provider.get(
            "ticket", "last_tickets_btn", lang=lang).get("text", "")

        keyboard = {
            "BUTTONS": [
                {"TEXT": btn_text, "COMMAND": "/last_tickets"},
            ]
        }

        attach = {
            "ID": 1,
            "COLOR_TOKEN": "primary",
            "COLOR": "#29619b",
            "BLOCKS": [
                {"MESSAGE": attach_text} if attach_text else {"MESSAGE": ""}
            ]
        }

        builder = MessageBuilder().set_text(
            text).set_keyboard(keyboard).set_attach(attach)
        logger.info(f"[GREETING] Sending welcome message to {dialog_id}")

        response = builder.build(dialog_id=dialog_id)
        logger.debug(f"[GREETING] Payload: {response}")
        return response

    async def handle_command(self, event: BaseEvent, chat_cfg: ChatConfigDTO) -> ChatResponseDTO:
        dialog_id = event.data.get("chat", {}).get("dialogId")
        cmd_text = event.data.get("command", {}).get("command", "")
        logger.info(f"[COMMAND] {cmd_text}")

        handler = self.command_factory.get_handler(cmd_text)
        if handler:
            return await handler(event, chat_cfg)
        else:
            text = f"Unknown command: {cmd_text}"
            return MessageBuilder().set_text(text).build(dialog_id=dialog_id)
