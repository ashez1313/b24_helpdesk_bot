import logging
from typing import Dict, Any

import httpx

from app.application.dto.chat_response_dto import ChatResponseDTO
from app.application.port.bitrix.bot_client import BitrixBotClientPort
from app.infrastructure.config.settings import Settings
from app.infrastructure.http.rate_limiter import RateLimiter
from app.infrastructure.http.retry_policy import RetryPolicy
from app.infrastructure.http.base_client import BaseHttpClient

logger = logging.getLogger(__name__)


class BitrixBotClient(BitrixBotClientPort):
    def __init__(self, settings: Settings):
        self._settings = settings
        self._bot_token = settings.bot_token
        self._bot_id: int | None = None

        retry_policy = RetryPolicy(
            max_retries=settings.max_retries,
            base_delay_sec=settings.retry_delay / 1000,
            retry_on=(httpx.RequestError,),
        )

        rate_limiter = RateLimiter(
            delay_sec=settings.rest_delay / 1000
        )

        self._http = BaseHttpClient(
            base_url=settings.bitrix_webhook,
            retry_policy=retry_policy,
            rate_limiter=rate_limiter,
        )

    async def _call(self, method: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        return await self._http.post(method, payload)

    # --- public API ---

    async def register_bot(self, fields: dict) -> int:
        payload = {
            "botToken": self._bot_token,
            "fields": fields,
        }

        result = await self._call("imbot.v2.Bot.register", payload)
        self._bot_id = result["users"][0]["id"]
        return self._bot_id

    async def register_command(self, bot_id: int, command: dict) -> None:
        payload = {
            "botId": bot_id,
            "botToken": self._bot_token,
            **command,
        }
        await self._call("imbot.v2.Command.register", payload)

    async def get_bot(self, code: str):
        result = await self._call("imbot.v2.Bot.get", {"CODE": code})
        bots = result.get("bots", [])
        return bots[0] if bots else None

    async def get_events(self, offset: int | None = None):
        """
        Fetch events for the bot.

        :param offset: optional, id of last processed event
        """
        payload = {
            "botId": self._bot_id,
            "botToken": self._bot_token,
        }

        if offset is not None:
            payload["offset"] = offset

        result = await self._call("imbot.v2.Event.get", payload)

        return {
            "events": result.get("events", []),
            "next_offset": result.get("nextOffset"),
        }

    async def send_input_action(self, dialog_id: str):
        payload = {
            "botId": self._bot_id,
            "botToken": self._bot_token,
            "dialogId": dialog_id
        }

        await self._call("imbot.v2.Chat.InputAction.notify", payload)

    async def get_company_title(self, company_id: int) -> str | None:
        payload = {
            "id": company_id
        }

        try:
            result = await self._call("crm.company.get", payload)
            return result.get("TITLE")
        except Exception as e:
            logger.error(f"[Bitrix] Failed to fetch company {company_id}: {e}")
            return None

    async def get_last_tickets(self, company_id: int, limit: int = 5) -> list[dict]:
        payload = {
            "entityTypeId": self._settings.tickets_entity_type_id,
            "filter": {
                "companyId": company_id
            },
            "select": [
                "id",
                "title",
                "stageId",
                self._settings.tickets_close_date_field
            ],
            "order": {
                "id": "DESC"
            }
        }

        result = await self._call("crm.item.list", payload)
        items = result.get("items", [])

        return items[:limit]

    async def send_message(self, response: ChatResponseDTO):
        """
        Send message to Bitrix24 chat using ChatResponseDTO.
        dialog_id is taken from DTO itself.
        """
        if not isinstance(response, ChatResponseDTO):
            raise TypeError("response must be ChatResponseDTO")

        payload = {
            "botId": self._bot_id,
            "botToken": self._bot_token,
            "dialogId": response.dialog_id,
            "fields": response.fields()  # message, keyboard, attach
        }

        logger.debug(f"sending message payload: {payload}")
        await self._call("imbot.v2.Chat.Message.send", payload)
