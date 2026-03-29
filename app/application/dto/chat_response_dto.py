from pydantic import BaseModel
from typing import Optional


class ChatResponseDTO(BaseModel):
    dialog_id: str
    text: str
    notify_user: bool = True