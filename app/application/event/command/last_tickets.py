from app.application.event.base_event import BaseEvent
from app.application.dto.chat_config_dto import ChatConfigDTO
from app.application.dto.chat_response_dto import ChatResponseDTO
from app.application.port.bitrix.bot_client import BitrixBotClientPort

class LastTicketsCommand:

    def __init__(self, bot_client: BitrixBotClientPort, settings):
        self.bot_client = bot_client
        self.settings = settings

    def resolve_stage(self, stage_id: str) -> str:
        if stage_id in self.settings.tickets_new_stage_ids:
            return "🆕 Новый"
        if stage_id in self.settings.tickets_in_progress_stage_ids:
            return "⏳ В работе"
        if stage_id == self.settings.tickets_done_stage_id:
            return "✅ Закрыт"
        return "❓ Неизвестно"

    async def execute(self, event: BaseEvent, chat_cfg: ChatConfigDTO) -> ChatResponseDTO:
        dialog_id = event.data.get("chat", {}).get("dialogId")

        # only for collab
        if chat_cfg.type != "collab" or not chat_cfg.company_id:
            return ChatResponseDTO(
                dialog_id=dialog_id,
                text="No company linked to this chat"
            )

        tickets = await self.bot_client.get_last_tickets(chat_cfg.company_id)

        if not tickets:
            return ChatResponseDTO(
                dialog_id=dialog_id,
                text="Нет тикетов"
            )

        blocks = []

        for t in tickets:
            stage = self.resolve_stage(t.get("stageId"))

            close_date = t.get(self.settings.tickets_close_date_field)

            line = "   |   ".join([
                f"🏷️ [B]{t.get('title')}[/B]",
                f"{stage}",
                f"📅 {close_date}"
            ])

            blocks.append({"MESSAGE": line})
            blocks.append({"DELIMITER": {
                "SIZE": 200,
                "COLOR": '#c6c6c6'
            }})

        attach = {
            "ID": 1,
            "COLOR_TOKEN": "primary",
            "COLOR": "#29619b",
            "BLOCKS": blocks
        }

        return ChatResponseDTO(
            dialog_id=dialog_id,
            text="📝 Список последних тикетов",
            attach=attach
        )