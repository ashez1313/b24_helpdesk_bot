import asyncio
import sys

from app.core.di.container import build_container
from app.core.logging.logger import setup_logging
from app.infrastructure.config.exceptions import ConfigValidationError


async def main():
    container = build_container()

    config = container.resolve("config")
    bot = container.resolve("bot_client")

    register_bot = container.resolve("register_bot_use_case")

    bot = await register_bot.execute()
    print("BOT:", bot)

    fetcher = container.resolve("event_fetcher")
    worker = container.resolve("worker")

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