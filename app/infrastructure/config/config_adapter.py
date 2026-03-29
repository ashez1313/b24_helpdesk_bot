from typing import List

from app.application.port.config import ConfigPort
from app.application.dto.bot_config_dto import BotConfigDTO
from app.application.dto.chat_config_dto import ChatConfigDTO
from app.infrastructure.config.settings import Settings
from app.infrastructure.config.json_loader import JsonLoader


class ConfigAdapter(ConfigPort):

    def __init__(self, settings: Settings, json_loader: JsonLoader):
        self._settings = settings
        self._json_loader = json_loader

        self._bot_config = None
        self._companies = None

    def get_poll_interval(self) -> int:
        return self._settings.poll_interval

    def get_bot_config(self) -> BotConfigDTO:
        if self._bot_config is None:
            data = self._json_loader.load("config/bot.json")
            self._bot_config = BotConfigDTO(**data)
        return self._bot_config

    def get_chat_config(self) -> List[ChatConfigDTO]:
        if self._companies is None:
            data = self._json_loader.load("config/chats.json")
            self._companies = [ChatConfigDTO(**item) for item in data]
        return self._companies