import json
from typing import Optional
from pathlib import Path

from app.application.dto.chat_config_dto import ChatConfigDTO


class ChatAuthenticator:
    def __init__(self, config_path: str):
        self.chats: list[ChatConfigDTO] = []
        self.load_config(config_path)

    def load_config(self, path: str):
        path_obj = Path(path)
        if not path_obj.exists():
            raise FileNotFoundError(f"Chat config not found: {path}")
        with open(path_obj, "r", encoding="utf-8") as f:
            raw = json.load(f)
            self.chats = [ChatConfigDTO(**c) for c in raw]

    def authenticate(self, dialog_id: str) -> Optional[ChatConfigDTO]:
        for chat in self.chats:
            if chat.dialog_id == dialog_id:
                return chat
        return None