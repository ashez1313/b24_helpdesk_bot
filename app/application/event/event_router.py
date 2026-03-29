from typing import Type

from app.application.event.base_event import BaseEvent
from app.application.event.types.bot.join_chat import BotJoinChatEvent
from app.application.event.types.bot.message_add import BotMessageAddEvent
from app.application.event.types.bot.command_add import BotCommandAddEvent
from app.application.event.types.bot.delete import BotDeleteEvent


class EventRouter:

    _map: dict[str, Type[BaseEvent]] = {
        "ONIMBOTV2JOINCHAT": BotJoinChatEvent,
        "ONIMBOTV2MESSAGEADD": BotMessageAddEvent,
        "ONIMBOTV2COMMANDADD": BotCommandAddEvent,
        "ONIMBOTV2DELETE": BotDeleteEvent,
    }

    def resolve(self, raw_event: dict) -> BaseEvent | None:
        event_type = raw_event.get("type")
        cls = self._map.get(event_type)

        if not cls:
            return None

        return cls(raw_event)