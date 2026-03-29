from typing import Optional, Dict, Any
from app.application.dto.chat_response_dto import ChatResponseDTO


class MessageBuilder:
    def __init__(self):
        self._text: Optional[str] = None
        self._keyboard: Optional[Dict[str, Any]] = None
        self._attach: Optional[Dict[str, Any]] = None

    def set_text(self, text: str) -> "MessageBuilder":
        self._text = text
        return self

    def set_keyboard(self, keyboard: Dict[str, Any]) -> "MessageBuilder":
        self._keyboard = keyboard
        return self

    def set_attach(self, attach: Dict[str, Any]) -> "MessageBuilder":
        self._attach = attach
        return self

    def build(self, dialog_id: str) -> ChatResponseDTO:
        return ChatResponseDTO(
            dialog_id=dialog_id,
            text=self._text,
            keyboard=self._keyboard,
            attach=self._attach,
        )