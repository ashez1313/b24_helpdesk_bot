from typing import Callable, Any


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

    from app.infrastructure.config.settings import Settings
    from app.infrastructure.config.config_adapter import ConfigAdapter

    # app settings
    container.register(
        "settings",
        lambda c: Settings.load(),
    )

    container.register(
        "config",
        lambda c: ConfigAdapter(c.resolve("settings")),
    )

    from app.presentation.fetcher.event_fetcher import EventFetcher
    from app.presentation.worker.worker import Worker

    container.register(
        "event_fetcher",
        lambda c: EventFetcher(
            config=c.resolve("config"),
        ),
    )

    container.register(
        "worker",
        lambda c: Worker(),
    )

    return container