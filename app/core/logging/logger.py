import logging
from pathlib import Path
from datetime import datetime
import os

def setup_logging():
    enable_file = os.getenv("ENABLE_FILE_LOG", "false").lower() == "true"
    enable_cli = os.getenv("ENABLE_CLI_LOG", "true").lower() == "true"
    log_level_str = os.getenv("LOG_LEVEL", "info").upper()
    log_level = getattr(logging, log_level_str, logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
    )

    handlers = []

    if enable_file:
        today_str = datetime.now().strftime("%Y_%m_%d")
        log_dir = Path("log") / today_str
        log_dir.mkdir(parents=True, exist_ok=True)
        log_file = log_dir / "log.log"

        file_handler = logging.FileHandler(log_file, encoding="utf-8")
        file_handler.setLevel(log_level)
        file_handler.setFormatter(formatter)
        handlers.append(file_handler)

    if enable_cli:
        console_handler = logging.StreamHandler()
        console_handler.setLevel(log_level)
        console_handler.setFormatter(formatter)
        handlers.append(console_handler)

    logging.basicConfig(
        level=log_level,
        handlers=handlers,
        force=True,
    )

    # logging.getLogger("httpx").setLevel(logging.DEBUG)
    # logging.getLogger("httpx").propagate = True

    logging.getLogger(__name__).info(
        f"Logging initialized. File log: {enable_file}, CLI log: {enable_cli}, level: {log_level_str}"
    )