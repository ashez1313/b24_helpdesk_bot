from app.application.event.base_event import BaseEvent
from app.application.dto.chat_config_dto import ChatConfigDTO
from app.application.dto.chat_response_dto import ChatResponseDTO

class LastTicketsCommand:
    async def execute(self, event: BaseEvent, chat_cfg: ChatConfigDTO) -> ChatResponseDTO:
        dialog_id = event.data.get("chat", {}).get("dialogId")
        if chat_cfg.type == "collab":
            text = "[COLLAB] Tickets list placeholder"
        else:
            text = "[ADMIN] Tickets list placeholder"
        return ChatResponseDTO(dialog_id=dialog_id, text=text)