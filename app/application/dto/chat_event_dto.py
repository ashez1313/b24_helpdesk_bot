from pydantic import BaseModel
from typing import Optional, Dict, Any


class ChatUserDTO(BaseModel):
    id: int
    name: str
    firstName: str
    lastName: str
    bot: bool
    email: Optional[str] = None
    type: str  # user | bot


class ChatDTO(BaseModel):
    id: int
    dialog_id: str
    type: str  # collab | admin | private
    name: Optional[str] = None
    containsCollaber: Optional[bool] = False


class ChatMessageDTO(BaseModel):
    id: int
    dialog_id: str
    text: str
    authorId: int
    isSystem: bool = False
    uuid: Optional[str]


class ChatCommandDTO(BaseModel):
    id: int
    command: str
    params: Optional[str] = ""
    context: Optional[str] = "textarea"


class ChatEventDTO(BaseModel):
    # ONIMBOTV2MESSAGEADD | ONIMBOTV2COMMANDADD | ONIMBOTV2JOINCHAT ...
    eventId: int
    type: str
    data: Dict[str, Any]
    message: Optional[ChatMessageDTO] = None
    command: Optional[ChatCommandDTO] = None
    chat: Optional[ChatDTO] = None
    user: Optional[ChatUserDTO] = None

    @classmethod
    def from_raw(cls, raw: dict):
        data = raw.get("data", {})
        message_data = data.get("message")
        command_data = data.get("command")
        chat_data = data.get("chat")
        user_data = data.get("user")

        return cls(
            eventId=raw["eventId"],
            type=raw["type"],
            data=data,
            message=ChatMessageDTO(**message_data) if message_data else None,
            command=ChatCommandDTO(**command_data) if command_data else None,
            chat=ChatDTO(**chat_data) if chat_data else None,
            user=ChatUserDTO(**user_data) if user_data else None,
        )
