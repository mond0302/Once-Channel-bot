from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict,
)


class Settings(BaseSettings):
    """
    アプリケーション設定
    .env から読み込む
    """

    DISCORD_TOKEN: str

    DATABASE_URL: str = (
        "sqlite+aiosqlite:///voicebot.db"
    )

    TEMP_VC_CATEGORY_NAME: str = (
        "🎤 一時VC"
    )

    CREATE_VC_NAME: str = (
        "➕ VCを作成"
    )

    CONTROL_PANEL_MESSAGE: str = (
        "## VC管理パネル\n"
        "以下のボタンからVCを操作できます。"
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()