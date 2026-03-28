from pydantic import BaseModel, Field, field_validator
from dotenv import load_dotenv
import os
from urllib.parse import urlparse

from app.infrastructure.config.exceptions import ConfigValidationError


load_dotenv()


class Settings(BaseModel):
    bitrix_webhook: str = Field(alias="BITRIX_WEBHOOK")
    tickets_entity_type_id: int | None = Field(default=None, alias="TICKETS_ENTITY_TYPE_ID")
    packages_entity_type_id: int | None = Field(default=None, alias="PACKAGES_ENTITY_TYPE_ID")
    redis_url: str = Field(alias="REDIS_URL")
    poll_interval: int = Field(default=5, alias="POLL_INTERVAL")

    @field_validator("bitrix_webhook")
    @classmethod
    def validate_webhook(cls, v: str):
        if not v:
            raise ValueError("BITRIX_WEBHOOK is empty")

        parsed = urlparse(v)
        if not parsed.scheme or not parsed.netloc:
            raise ValueError("BITRIX_WEBHOOK must be a valid URL")

        return v

    @field_validator("poll_interval")
    @classmethod
    def validate_poll_interval(cls, v: int):
        if v <= 0:
            raise ValueError("POLL_INTERVAL must be greater than 0")
        return v

    @classmethod
    def load(cls) -> "Settings":
        try:
            settings = cls(**os.environ)
        except Exception as e:
            raise ConfigValidationError(f"Invalid .env configuration: {e}")

        errors = []

        if settings.tickets_entity_type_id is None:
            errors.append("TICKETS_ENTITY_TYPE_ID is not set")

        if settings.packages_entity_type_id is None:
            errors.append("PACKAGES_ENTITY_TYPE_ID is not set")

        if errors:
            raise ConfigValidationError(
                "Configuration error:\n" + "\n".join(errors)
            )

        return settings