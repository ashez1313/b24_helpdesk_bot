from app.application.port.bitrix.bot_client import BitrixBotClientPort
from app.application.port.config import ConfigPort


class RegisterBotUseCase:

    def __init__(
        self,
        bot_client: BitrixBotClientPort,
        config: ConfigPort,
    ):
        self._bot_client = bot_client
        self._config = config

    async def execute(self) -> int:
        cfg = self._config.get_bot_config()

        # register bot
        bot_id = await self._bot_client.register_bot({
            "code": cfg.code,
            "type": cfg.type,
            "eventMode": cfg.eventMode,
            "isSupportOpenline": cfg.isSupportOpenline,
            "isReactionsEnabled": cfg.isReactionsEnabled,
            "backgroundId": cfg.backgroundId,
            "properties": {
                "name": cfg.properties.name,
                "workPosition": cfg.properties.workPosition,
            },
        })

        # register commands
        await self._bot_client.register_command(
            bot_id,
            {"command": "last_tickets", "title": [
                {"en": "Last Tickets", "ru": "Последние тикеты"}]}
        )

        return bot_id
