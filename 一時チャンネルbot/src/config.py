from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DISCORD_TOKEN: str
    DATABASE_URL: str = "sqlite+aiosqlite:///voicebot.db"


settings = Settings()