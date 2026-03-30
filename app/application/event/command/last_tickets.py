from datetime import datetime

from app.application.event.base_event import BaseEvent
from app.application.dto.chat_config_dto import ChatConfigDTO
from app.application.dto.chat_response_dto import ChatResponseDTO
from app.application.port.bitrix.bot_client import BitrixBotClientPort


class LastTicketsCommand:

    def __init__(self, bot_client, settings, messages_provider):
        self.bot_client = bot_client
        self.settings = settings
        self.messages_provider = messages_provider

    def resolve_stage(self, stage_id: str, lang: str) -> str:
        if stage_id in self.settings.tickets_new_stage_ids:
            return self.messages_provider.get_text("ticket.stage_new", lang=lang)

        if stage_id in self.settings.tickets_in_progress_stage_ids:
            return self.messages_provider.get_text("ticket.stage_in_progress", lang=lang)

        if stage_id == self.settings.tickets_done_stage_id:
            return self.messages_provider.get_text("ticket.stage_done", lang=lang)

        return self.messages_provider.get_text("ticket.stage_unknown", lang=lang)

    def format_date(self, iso_date: str) -> str:
        if not iso_date:
            return ""

        try:
            dt = datetime.fromisoformat(iso_date)
            return dt.strftime("%d.%m.%Y %H:%M")
        except Exception:
            return iso_date

    async def execute(self, event: BaseEvent, chat_cfg: ChatConfigDTO) -> ChatResponseDTO:
        dialog_id = event.data.get("chat", {}).get("dialogId")
        lang = "ru"

        # --- no company ---
        if chat_cfg.type != "collab" or not chat_cfg.company_id:
            return ChatResponseDTO(
                dialog_id=dialog_id,
                text=self.messages_provider.get_text(
                    "ticket.error_no_company_link", lang=lang)
            )

        tickets = await self.bot_client.get_last_tickets(chat_cfg.company_id)

        # --- empty ticket list ---
        if not tickets:
            return ChatResponseDTO(
                dialog_id=dialog_id,
                text=self.messages_provider.get_text(
                    "ticket.no_tickets_label", lang=lang)
            )

        blocks = []

        for t in tickets[:5]:
            stage = self.resolve_stage(t.get("stageId"), lang)

            close_date_raw = t.get(self.settings.tickets_close_date_field)
            close_date = self.format_date(close_date_raw)

            grid = [
                {
                    "NAME": self.messages_provider.get_text(
                        "ticket.title_header", lang=lang),
                    "VALUE": f"[B]{t.get('title')}[/B]",
                    "DISPLAY": "ROW",
                    "WIDTH": 100
                },
                {
                    "NAME": self.messages_provider.get_text(
                        "ticket.stage_header", lang=lang),
                    "VALUE": f"[B]{stage}[/B]",
                    "DISPLAY": "ROW",
                    "WIDTH": 100
                },
                {
                    "NAME": self.messages_provider.get_text(
                        "ticket.close_date_header", lang=lang),
                    "VALUE": f"📅 {close_date}",
                    "DISPLAY": "ROW",
                    "WIDTH": 100
                },
            ]

            blocks.append({"GRID": grid})
            blocks.append({
                "DELIMITER": {
                    "SIZE": 200,
                    "COLOR": "#c6c6c6"
                }
            })

        attach = {
            "ID": 1,
            "COLOR_TOKEN": "primary",
            "COLOR": "#29619b",
            "BLOCKS": blocks
        }

        return ChatResponseDTO(
            dialog_id=dialog_id,
            text=self.messages_provider.get_text(
                "ticket.last_tickets_label", lang=lang),
            attach=attach
        )
