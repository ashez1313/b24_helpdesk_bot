import asyncio
import sys

from app.core.di.container import build_container
from app.core.logging.logger import setup_logging
from app.infrastructure.config.exceptions import ConfigValidationError


async def main():
    container = build_container()

    fetcher = container.resolve("event_fetcher")
    worker = container.resolve("worker")
    config = container.resolve("config")

    bitrix = container.resolve("bitrix_client")
    config = container.resolve("config")

    bot = await bitrix.get_bot(config.get_bot_config().code)
    print("BOT:", bot)

    await asyncio.gather(
        fetcher.run(),
        worker.run(),
    )


if __name__ == "__main__":
    setup_logging()

    try:
        asyncio.run(main())
    except ConfigValidationError as e:
        print("\n[CONFIG ERROR]")
        print(e)
        sys.exit(1)