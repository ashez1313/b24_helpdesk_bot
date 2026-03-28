import asyncio
from typing import Any, Dict, List

from fast_bitrix24 import Bitrix

from app.application.interface.bitrix_client import BitrixClientPort
from app.infrastructure.config.settings import Settings


class BitrixClient(BitrixClientPort):

    def __init__(self, settings: Settings):
        self._bx = Bitrix(settings.bitrix_webhook)

    async def _call(self, method: str, params: Dict[str, Any] | None = None):
        return await asyncio.to_thread(
            self._bx.call,
            method,
            params or {},
        )

    async def get_bot(self, code: str) -> Dict[str, Any] | None:
        result = await self._call("imbot.v2.Bot.get", {"CODE": code})

        bots = result.get("bots", [])
        return bots[0] if bots else None

    async def register_bot(self, data: Dict[str, Any]) -> int:
        result = await self._call("imbot.v2.Bot.register", data)
        return result["botId"]

    async def register_command(self, data: Dict[str, Any]) -> None:
        await self._call("imbot.v2.Command.register", data)

    async def get_events(self) -> List[Dict[str, Any]]:
        result = await self._call("imbot.v2.Event.get")
        return result.get("events", [])

    async def send_message(self, chat_id: int, message: str) -> None:
        await self._call(
            "imbot.v2.message.add",
            {
                "CHAT_ID": chat_id,
                "MESSAGE": message,
            },
        )

    async def get_crm_items(
        self,
        entity_type_id: int,
        filter: Dict[str, Any],
        select: List[str],
    ) -> List[Dict[str, Any]]:
        result = await self._call(
            "crm.item.list",
            {
                "entityTypeId": entity_type_id,
                "filter": filter,
                "select": select,
            },
        )

        return result.get("items", [])