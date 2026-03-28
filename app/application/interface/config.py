from abc import ABC, abstractmethod


class ConfigPort(ABC):

    @abstractmethod
    def get_poll_interval(self) -> int:
        pass