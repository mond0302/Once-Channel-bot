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
    __tablename__ = "lobbies"

    id: Mapped[int] = mapped_column(primary_key=True)

    channel_id: Mapped[str] = mapped_column(
        String(20),
        unique=True,
    )

    guild_id: Mapped[str] = mapped_column(
        String(20)
    )


class VoiceSession(Base):
    __tablename__ = "voice_sessions"

    id: Mapped[int] = mapped_column(primary_key=True)

    channel_id: Mapped[str] = mapped_column(
        String(20),
        unique=True,
    )

    owner_id: Mapped[str] = mapped_column(
        String(20)
    )

    lobby_id: Mapped[int] = mapped_column(
        Integer
    )

    is_locked: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

class VoiceSession(Base):
    __tablename__ = "voice_sessions"

    id: Mapped[int] = mapped_column(primary_key=True)

    channel_id: Mapped[str] = mapped_column(
        String(20),
        unique=True,
    )

    owner_id: Mapped[str] = mapped_column(
        String(20)
    )

    lobby_id: Mapped[int] = mapped_column(
        Integer
    )

    control_message_id: Mapped[str] = mapped_column(
        String(20),
        default="0"
    )

    is_locked: Mapped[bool] = mapped_column(
        Boolean,
        default=False
    )
