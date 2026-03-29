from pydantic import BaseModel
from typing import Optional, Dict, Any


class ChatResponseDTO(BaseModel):
    dialog_id: str
    text: Optional[str] = None 
    keyboard: Optional[Dict[str, Any]] = None
    attach: Optional[Dict[str, Any]] = None

    def fields(self) -> Dict[str, Any]:
        """
        Dict for imbot.v2.Chat.Message.send
        """
        f: Dict[str, Any] = {}
        if self.text is not None:
            f["message"] = self.text
        if self.keyboard is not None:
            f["keyboard"] = self.keyboard
        if self.attach is not None:
            f["attach"] = self.attach
        return f