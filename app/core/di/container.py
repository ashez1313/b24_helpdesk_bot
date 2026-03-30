from typing import Callable, Any

from app.infrastructure.config.settings import Settings
from app.infrastructure.config.config_adapter import ConfigAdapter
from app.infrastructure.config.json_loader import JsonLoader
from app.infrastructure.queue.redis.event_queue import RedisEventQueue
from app.infrastructure.config.chat_auth import ChatAuthenticator
from app.infrastructure.bitrix.bot_client import BitrixBotClient
from app.application.event.event_router import EventRouter
from app.application.event.command.command_factory import CommandFactory
from app.application.provider.messages_provider import MessagesProvider
from app.application.use_case.reply_chat_use_case import ReplyChatUseCase
from app.application.use_case.register_bot_use_case import RegisterBotUseCase
from app.presentation.fetcher.event_fetcher import EventFetcher
from app.presentation.worker.worker import Worker


class Container:
    def __init__(self):
        self._providers: dict[str, Callable] = {}
        self._singletons: dict[str, Any] = {}

    def register(self, key: str, provider: Callable, singleton: bool = True):
        self._providers[key] = (provider, singleton)

    def resolve(self, key: str):
        provider, singleton = self._providers[key]

        if singleton:
            if key not in self._singletons:
                self._singletons[key] = provider(self)
            return self._singletons[key]

        return provider(self)


def build_container():
    container = Container()

    # env settings loader
    container.register(
        "settings",
        lambda c: Settings.load(),
    )

    # json config settings loader
    container.register(
        "json_loader",
        lambda c: JsonLoader(),
    )

    # general config
    container.register(
        "config",
        lambda c: ConfigAdapter(
            c.resolve("settings"),
            c.resolve("json_loader"),
        ),
    )

    # bot client
    container.register(
        "bot_client",
        lambda c: BitrixBotClient(c.resolve("settings")),
    )

    # event queue
    container.register(
        "event_queue",
        lambda c: RedisEventQueue(c.resolve("settings")),
    )

    # event fetcher
    container.register(
        "event_fetcher",
        lambda c: EventFetcher(
            config=c.resolve("config"),
            bot_client=c.resolve("bot_client"),
            event_queue=c.resolve("event_queue"),
        ),
    )

    # messages provider
    container.register(
        "messages_provider",
        lambda c: MessagesProvider("config/messages.json"),
    )

    # command factory
    container.register(
        "command_factory",
        lambda c: CommandFactory(
            c.resolve("bot_client"),
            c.resolve("settings"),
            c.resolve("messages_provider")
        ),
    )

    # -- auth

    # chat auth
    container.register(
        "chat_auth",
        lambda c: ChatAuthenticator("config/chats.json"),
    )

    # -- use cases

    # register bot
    container.register(
        "register_bot_use_case",
        lambda c: RegisterBotUseCase(
            bot_client=c.resolve("bot_client"),
            config=c.resolve("config"),
        ),
    )

    # reply to chat
    container.register(
        "reply_chat_use_case",
        lambda c: ReplyChatUseCase(
            command_factory=c.resolve("command_factory"),
            messages_provider=c.resolve("messages_provider"),
            bot_client=c.resolve("bot_client"),
        ),
    )

    # -- routing

    # event router
    container.register(
        "event_router",
        lambda c: EventRouter(c.resolve("chat_auth"), c.resolve("reply_chat_use_case")),
    )

    # -- workers

    # worker
    container.register(
        "worker",
        lambda c: Worker(
            event_queue=c.resolve("event_queue"),
            router=c.resolve("event_router"),
            bot_client=c.resolve("bot_client"),
        ),
    )

    return container