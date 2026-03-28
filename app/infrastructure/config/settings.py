from pydantic import BaseModel, Field
from dotenv import load_dotenv
import os

from app.infrastructure.config.exceptions import ConfigValidationError


load_dotenv()


class Settings(BaseModel):
    bitrix_webhook: str = Field(alias="BITRIX_WEBHOOK")
    tickets_entity_type_id: int | None = Field(default=None, alias="TICKETS_ENTITY_TYPE_ID")
    packages_entity_type_id: int | None = Field(default=None, alias="PACKAGES_ENTITY_TYPE_ID")
    redis_url: str = Field(alias="REDIS_URL")
    poll_interval: int = Field(default=5, alias="POLL_INTERVAL")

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