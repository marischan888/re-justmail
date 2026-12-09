from pathlib import Path
from typing import ClassVar, Literal

from pydantic import ValidationError
from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict,
)


class ConfigError(Exception):
    """Raised when application settings fail to load or validate."""


ENV_PATH = Path(__file__).resolve().parents[2] / ".env"


class Settings(BaseSettings):
    model_config: ClassVar[SettingsConfigDict] = SettingsConfigDict(
        env_file=ENV_PATH,
        env_ignore_empty=True,
        extra="ignore",
    )
    FASTAPI_ENV: Literal["development", "staging", "production"] = "development"
    PROJECT_NAME: str = "re-justmail"
    HOST: str = "127.0.0.1"
    PORT: int = 8000
    BASE_URL: str = "http://127.0.0.1:8000"


def get_settings() -> Settings:
    try:
        return Settings()
    except (OSError, ValidationError) as exc:
        raise ConfigError(f"Invalid configuration: {exc}") from exc


config = get_settings()
