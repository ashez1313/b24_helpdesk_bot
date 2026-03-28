# app/infrastructure/bitrix/bot_client.py

import httpx
from typing import Dict, Any

from app.infrastructure.config.settings import Settings
from app.infrastructure.http.retry_policy import RetryPolicy
from app.infrastructure.http.rate_limiter import RateLimiter


class BitrixBotClient:
    def __init__(self, settings: Settings):
        self._webhook = settings.bitrix_webhook
        self._bot_token = settings.bot_token

        self._retry_policy = RetryPolicy(
            max_retries=settings.max_retries,
            base_delay_sec=settings.retry_delay / 1000,
        )

        self._rate_limiter = RateLimiter(
            delay_sec=settings.rest_delay / 1000
        )

        self._client = httpx.AsyncClient(
            base_url=self._webhook,
            timeout=60.0,
        )

    async def _call(self, method: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        last_exc = None

        for attempt in range(1, self._retry_policy.max_retries + 1):
            try:
                await self._rate_limiter.wait()

                response = await self._client.post(
                    f"/{method}",
                    json=payload,
                )
                response.raise_for_status()

                result = response.json()

                if "error" in result:
                    raise Exception(result.get("error_description"))

                return result["result"]

            except Exception as e:
                last_exc = e

                if attempt < self._retry_policy.max_retries:
                    delay = self._retry_policy.get_delay(attempt)
                    await asyncio.sleep(delay)
                else:
                    raise

        raise last_exc

    # --- public API ---

    async def register_bot(self, fields: dict) -> int:
        payload = {
            "botToken": self._bot_token,
            "fields": fields,
        }

        result = await self._call("imbot.v2.Bot.register", payload)
        return result["users"][0]["id"]

    async def register_command(self, bot_id: int, command: dict) -> None:
        payload = {
            "botId": bot_id,
            "botToken": self._bot_token,
            **command,
        }

        await self._call("imbot.v2.Command.register", payload)