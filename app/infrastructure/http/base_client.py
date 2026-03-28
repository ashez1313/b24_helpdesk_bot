import httpx
import logging
from typing import Dict, Any
from app.infrastructure.http.retry_policy import RetryPolicy
from app.infrastructure.http.rate_limiter import RateLimiter

logger = logging.getLogger(__name__)

class BaseHttpClient:
    def __init__(
        self,
        base_url: str,
        retry_policy: RetryPolicy,
        rate_limiter: RateLimiter,
        timeout: float = 60.0,
    ):
        self._client = httpx.AsyncClient(base_url=base_url, timeout=timeout)
        self._retry_policy = retry_policy
        self._rate_limiter = rate_limiter

    async def post(self, method: str, payload: Dict[str, Any]) -> Dict[str, Any]:

        async def _do_request():
            await self._rate_limiter.wait()
            logger.info(f"[HTTP] POST {method}")
            logger.debug(f"[HTTP] payload={payload}")
            response = await self._client.post(f"/{method}", json=payload)
            response.raise_for_status()
            data = response.json()
            logger.debug(f"[HTTP] response={data}")

            if "error" in data:
                # we do not retry attempts on B24 API errors
                raise Exception(data.get("error_description"))

            return data["result"]

        # apply retries only for network errors
        return await self._retry_policy.execute(_do_request)