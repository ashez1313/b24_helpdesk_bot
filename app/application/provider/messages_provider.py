import json
from pathlib import Path
from typing import Optional, Dict, Any


class MessagesProvider:
    """
    Loads message templates from JSON
    """
    def __init__(self, path: str, default_lang: str = "ru"):
        self.path = Path(path)
        self.lang = default_lang
        self.messages: Dict[str, Any] = {}
        self.load()

    def load(self):
        if not self.path.exists():
            raise FileNotFoundError(f"Messages file not found: {self.path}")
        with open(self.path, "r", encoding="utf-8") as f:
            self.messages = json.load(f)

    def get(
        self,
        key: str,
        chat_type: Optional[str] = None,
        lang: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Returns a dict with at least 'text' and optionally 'attach'.
        """
        msg = self.get_raw(key, chat_type, lang)

        if isinstance(msg, str):
            return {"text": msg}

        if isinstance(msg, dict):
            return {
                "text": msg.get("text", ""),
                "attach": msg.get("attach")
            }

        return {"text": ""}

    def get_raw(
        self,
        key: str,
        chat_type: Optional[str] = None,
        lang: Optional[str] = None
    ) -> Any:
        lang = lang or self.lang
        parts = key.split(".")

        msg: Any = self.messages.get(lang, {})

        for p in parts:
            if not isinstance(msg, dict):
                return {}
            msg = msg.get(p, {})

        if chat_type and isinstance(msg, dict):
            msg = msg.get(chat_type, msg)

        return msg

    def get_text(
        self,
        key: str,
        chat_type: Optional[str] = None,
        lang: Optional[str] = None
    ) -> str:
        msg = self.get_raw(key, chat_type, lang)

        if isinstance(msg, str):
            return msg

        if isinstance(msg, dict):
            return msg.get("text", "")

        return ""