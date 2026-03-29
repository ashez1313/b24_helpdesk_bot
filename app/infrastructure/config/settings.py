from pydantic import BaseModel, Field, field_validator
from dotenv import load_dotenv
import os
from urllib.parse import urlparse

from app.infrastructure.config.exceptions import ConfigValidationError

load_dotenv()


class Settings(BaseModel):
    max_retries: int = Field(default=3, alias="MAX_RETRIES")
    poll_interval: int = Field(default=5000, alias="POLL_INTERVAL")  # ms
    rest_delay: int = Field(default=500, alias="REST_DELAY")  # ms
    retry_delay: int = Field(default=500, alias="RETRY_DELAY")  # ms

    redis_url: str = Field(alias="REDIS_URL")
    bitrix_webhook: str = Field(alias="BITRIX_WEBHOOK")
    bot_token: str | None = Field(default=None, alias="BOT_TOKEN")

    tickets_entity_type_id: int | None = Field(
        default=None, alias="TICKETS_ENTITY_TYPE_ID"
    )

    tickets_new_stage_ids: list[str] = Field(default_factory=list, alias="TICKETS_NEW_STAGE_IDS")
    tickets_in_progress_stage_ids: list[str] = Field(default_factory=list, alias="TICKETS_IN_PROGRESS_STAGE_IDS")
    tickets_done_stage_id: str | None = Field(default=None, alias="TICKETS_DONE_STAGE_ID")
    tickets_close_date_field: str = Field(default="closedate", alias="TICKETS_CLOSE_DATE_FIELD")

    # --- validators ---

    @field_validator("bitrix_webhook")
    @classmethod
    def validate_webhook(cls, v: str):
        if not v:
            raise ValueError("BITRIX_WEBHOOK is empty")

        parsed = urlparse(v)
        if not parsed.scheme or not parsed.netloc:
            raise ValueError("BITRIX_WEBHOOK must be a valid URL")

        return v.rstrip("/")

    @field_validator("redis_url")
    @classmethod
    def validate_redis_url(cls, v: str):
        if not v:
            raise ValueError("REDIS_URL is empty")
        return v

    @field_validator("poll_interval", "rest_delay", "retry_delay")
    @classmethod
    def validate_positive_ms(cls, v: int, info):
        if v <= 0:
            raise ValueError(f"{info.field_name.upper()} must be > 0")
        return v

    @field_validator("max_retries")
    @classmethod
    def validate_max_retries(cls, v: int):
        if v <= 0:
            raise ValueError("MAX_RETRIES must be greater than 0")
        return v

    @field_validator("bot_token")
    @classmethod
    def validate_bot_token(cls, v: str | None):
        if not v:
            raise ValueError("BOT_TOKEN is required for bot client")
        return v

    @field_validator(
        "tickets_new_stage_ids",
        "tickets_in_progress_stage_ids",
        mode="before"
    )
    @classmethod
    def parse_csv_list(cls, v):
        if isinstance(v, str):
            return [item.strip() for item in v.split(",") if item.strip()]
        return v

    # --- loader ---

    @classmethod
    def load(cls) -> "Settings":
        try:
            settings = cls(**os.environ)
        except Exception as e:
            raise ConfigValidationError(f"Invalid .env configuration: {e}")

        errors = []

        if settings.tickets_entity_type_id is None:
            errors.append("TICKETS_ENTITY_TYPE_ID is not set")

        if errors:
            raise ConfigValidationError(
                "Configuration error:\n" + "\n".join(errors)
            )

        return settings