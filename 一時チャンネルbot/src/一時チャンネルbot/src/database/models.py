from sqlalchemy import (
    String,
    Boolean,
    Integer,
)

from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
)


class Base(DeclarativeBase):
    pass


class Lobby(Base):
    """
    VC作成用ロビー
    """

    __tablename__ = "lobbies"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    guild_id: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    channel_id: Mapped[str] = mapped_column(
        String(20),
        unique=True,
        nullable=False,
    )


class VoiceSession(Base):
    """
    一時VC管理テーブル
    """

    __tablename__ = "voice_sessions"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    # VCチャンネルID
    channel_id: Mapped[str] = mapped_column(
        String(20),
        unique=True,
        nullable=False,
    )

    # VCオーナー
    owner_id: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    # 作成元ロビー
    lobby_channel_id: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    # コントロールパネルのメッセージID
    panel_message_id: Mapped[str] = mapped_column(
        String(20),
        default="0",
        nullable=False,
    )

    # チャットメッセージ送信先チャンネル
    panel_channel_id: Mapped[str] = mapped_column(
        String(20),
        default="0",
        nullable=False,
    )

    # ロック状態
    is_locked: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    # ユーザー上限
    user_limit: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )