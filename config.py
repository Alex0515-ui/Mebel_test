from pydantic_settings import BaseSettings, SettingsConfigDict
from dotenv import load_dotenv


class Settings(BaseSettings):

    DB_URL: str
    SMTP_HOST: str
    SMTP_PORT: int
    SMTP_EMAIL: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()

print(repr(settings.DB_URL))