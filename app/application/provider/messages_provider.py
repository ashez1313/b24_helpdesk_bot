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

    def get(self, key: str, chat_type: Optional[str] = None, lang: Optional[str] = None) -> Dict[str, Any]:
        """
        Returns a dict with at least 'text' and optionally 'attach'.
        """
        lang = lang or self.lang
        parts = key.split(".")
        msg: Any = self.messages.get(lang, {})
        for p in parts:
            msg = msg.get(p, {})
        if chat_type:
            msg = msg.get(chat_type, msg)
        if isinstance(msg, str):
            return {"text": msg}
        elif isinstance(msg, dict):
            return {
                "text": msg.get("text", ""),
                "attach": msg.get("attach")
            }
        return {"text": ""}