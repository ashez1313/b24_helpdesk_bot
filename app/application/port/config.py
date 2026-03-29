from abc import ABC, abstractmethod
from typing import List

from app.application.dto.bot_config_dto import BotConfigDTO
from app.application.dto.chat_config_dto import ChatConfigDTO


class ConfigPort(ABC):

    @abstractmethod
    def get_poll_interval(self) -> int:
        pass

    @abstractmethod
    def get_bot_config(self) -> BotConfigDTO:
        pass

    @abstractmethod
    def get_chat_config(self) -> List[ChatConfigDTO]:
        pass