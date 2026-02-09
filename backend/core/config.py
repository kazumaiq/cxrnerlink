from __future__ import annotations

import json
from typing import List

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    env: str = Field(default="development", alias="ENV")
    api_prefix: str = Field(default="/api", alias="API_PREFIX")

    cors_origins: str = Field(
        default="http://localhost:5173,http://localhost:3000",
        alias="CORS_ORIGINS",
    )
    cors_allow_origin_regex: str | None = Field(default=None, alias="CORS_ALLOW_ORIGIN_REGEX")

    database_url: str = Field(default="sqlite:///./backend/data/app.db", alias="DATABASE_URL")

    admin_token: str | None = Field(default=None, alias="ADMIN_TOKEN")
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")

    musicbrainz_user_agent: str = Field(
        default="cxrner-link/1.0 (admin@cxrner.link)",
        alias="MUSICBRAINZ_USER_AGENT",
    )
    request_timeout_seconds: float = Field(default=8.0, alias="REQUEST_TIMEOUT_SECONDS")
    cache_ttl_seconds: int = Field(default=900, alias="CACHE_TTL_SECONDS")

    rate_limit_per_minute: int = Field(default=120, alias="RATE_LIMIT_PER_MINUTE")

    @field_validator("cors_origins", mode="before")
    @classmethod
    def parse_origins(cls, value):
        if value is None:
            return ""
        if isinstance(value, list):
            return ",".join(value)
        if isinstance(value, str):
            stripped = value.strip()
            if not stripped:
                return ""
            return stripped
        return value

    def cors_origins_list(self) -> List[str]:
        raw = self.cors_origins or ""
        stripped = raw.strip()
        if not stripped:
            return []
        if stripped.startswith("["):
            try:
                parsed = json.loads(stripped)
                if isinstance(parsed, list):
                    return [str(item).strip() for item in parsed if str(item).strip()]
            except json.JSONDecodeError:
                return []
        return [item.strip() for item in stripped.split(",") if item.strip()]


settings = Settings()
