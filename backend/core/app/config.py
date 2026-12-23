from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    core_database_url: str

    jwt_secret: str
    jwt_algorithm: str = "HS256"
    jwt_access_ttl: int = 900
    jwt_refresh_ttl: int = 604800

    model_config = SettingsConfigDict(env_file=Path(__file__).resolve().parents[3] / ".env", extra='ignore')

settings = Settings()
