from app.application.interface.config import ConfigPort
from app.infrastructure.config.settings import Settings


class ConfigAdapter(ConfigPort):

    def __init__(self, settings: Settings):
        self._settings = settings

    def get_poll_interval(self) -> int:
        return self._settings.poll_interval