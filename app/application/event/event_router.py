import logging
from typing import Type

from app.application.event.base_event import BaseEvent
from app.application.event.type.bot.join_chat import BotJoinChatEvent
from app.application.event.type.bot.message_add import BotMessageAddEvent
from app.application.event.type.bot.command_add import BotCommandAddEvent
from app.application.event.type.bot.delete import BotDeleteEvent
from app.infrastructure.config.chat_auth import ChatAuthenticator
from app.application.use_case.reply_chat_use_case import ReplyChatUseCase

logger = logging.getLogger(__name__)


class EventRouter:

    _map: dict[str, Type[BaseEvent]] = {
        "ONIMBOTV2JOINCHAT": BotJoinChatEvent,
        "ONIMBOTV2MESSAGEADD": BotMessageAddEvent,
        "ONIMBOTV2COMMANDADD": BotCommandAddEvent,
        "ONIMBOTV2DELETE": BotDeleteEvent,
    }

    def __init__(self, chat_auth: ChatAuthenticator, use_cases: ReplyChatUseCase):
        self.chat_auth = chat_auth
        self.use_cases = use_cases

    async def route(self, raw_event: dict, bot_client):
        event_type = raw_event.get("type")
        cls = self._map.get(event_type)

        if not cls:
            logger.warning(f"Unknown event type: {event_type}")
            return

        event: BaseEvent = cls(raw_event)
        dialog_id = event.data.get("chat", {}).get("dialogId")

        # -- auth
        chat_cfg = self.chat_auth.authenticate(dialog_id)
        if not chat_cfg:
            from app.application.builder.message_builder import MessageBuilder
            from app.application.dto.chat_response_dto import ChatResponseDTO

            response = ChatResponseDTO(
                dialog_id=dialog_id,
                text="Unauthorized chat. Access denied."
            )
            await bot_client.send_message(response)
            return

        # -- route by event type
        if isinstance(event, (BotJoinChatEvent, BotMessageAddEvent)):
            response = await self.use_cases.handle_greeting(event, chat_cfg)
            await bot_client.send_message(response)

        elif isinstance(event, BotCommandAddEvent):
            response = await self.use_cases.handle_command(event, chat_cfg)
            await bot_client.send_message(response)
