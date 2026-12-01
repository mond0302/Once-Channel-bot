from sqlalchemy import select

from src.database.engine import AsyncSessionLocal
from src.database.models import (
    Lobby,
    VoiceSession,
)


# ------------------------
# Lobby
# ------------------------

async def save_lobby(
    guild_id: int,
    channel_id: int,
):

    async with AsyncSessionLocal() as session:

        lobby = Lobby(
            guild_id=str(guild_id),
            channel_id=str(channel_id),
        )

        session.add(lobby)
        await session.commit()


async def is_lobby(
    channel_id: int,
) -> bool:

    async with AsyncSessionLocal() as session:

        result = await session.execute(
            select(Lobby).where(
                Lobby.channel_id == str(channel_id)
            )
        )

        return (
            result.scalar_one_or_none()
            is not None
        )


async def get_lobby(
    channel_id: int,
):

    async with AsyncSessionLocal() as session:

        result = await session.execute(
            select(Lobby).where(
                Lobby.channel_id == str(channel_id)
            )
        )

        return result.scalar_one_or_none()


# ------------------------
# Voice Session
# ------------------------

async def save_voice_session(
    channel_id: int,
    owner_id: int,
    lobby_channel_id: int,
):

    async with AsyncSessionLocal() as session:

        voice_session = VoiceSession(
            channel_id=str(channel_id),
            owner_id=str(owner_id),
            lobby_channel_id=str(
                lobby_channel_id
            ),
        )

        session.add(voice_session)

        await session.commit()


async def get_voice_session(
    channel_id: int,
):

    async with AsyncSessionLocal() as session:

        result = await session.execute(
            select(VoiceSession).where(
                VoiceSession.channel_id
                == str(channel_id)
            )
        )

        return result.scalar_one_or_none()


async def get_all_sessions():

    async with AsyncSessionLocal() as session:

        result = await session.execute(
            select(VoiceSession)
        )

        return (
            result.scalars().all()
        )


async def is_temp_vc(
    channel_id: int,
) -> bool:

    async with AsyncSessionLocal() as session:

        result = await session.execute(
            select(VoiceSession).where(
                VoiceSession.channel_id
                == str(channel_id)
            )
        )

        return (
            result.scalar_one_or_none()
            is not None
        )


async def delete_voice_session(
    channel_id: int,
):

    async with AsyncSessionLocal() as session:

        result = await session.execute(
            select(VoiceSession).where(
                VoiceSession.channel_id
                == str(channel_id)
            )
        )

        target = (
            result.scalar_one_or_none()
        )

        if target:

            await session.delete(target)
            await session.commit()


# ------------------------
# Owner
# ------------------------

async def is_owner(
    channel_id: int,
    user_id: int,
) -> bool:

    session_data = (
        await get_voice_session(
            channel_id
        )
    )

    if session_data is None:
        return False

    return (
        session_data.owner_id
        == str(user_id)
    )


# ------------------------
# Lock
# ------------------------

async def update_lock_state(
    channel_id: int,
    locked: bool,
):

    async with AsyncSessionLocal() as session:

        result = await session.execute(
            select(VoiceSession).where(
                VoiceSession.channel_id
                == str(channel_id)
            )
        )

        voice_session = (
            result.scalar_one_or_none()
        )

        if voice_session:

            voice_session.is_locked = locked

            await session.commit()


# ------------------------
# User Limit
# ------------------------

async def update_user_limit(
    channel_id: int,
    limit: int,
):

    async with AsyncSessionLocal() as session:

        result = await session.execute(
            select(VoiceSession).where(
                VoiceSession.channel_id
                == str(channel_id)
            )
        )

        voice_session = (
            result.scalar_one_or_none()
        )

        if voice_session:

            voice_session.user_limit = limit

            await session.commit()


# ------------------------
# Panel Message
# ------------------------

async def update_panel_message(
    channel_id: int,
    message_id: int,
    panel_channel_id: int,
):

    async with AsyncSessionLocal() as session:

        result = await session.execute(
            select(VoiceSession).where(
                VoiceSession.channel_id
                == str(channel_id)
            )
        )

        voice_session = (
            result.scalar_one_or_none()
        )

        if voice_session:

            voice_session.panel_message_id = (
                str(message_id)
            )

            voice_session.panel_channel_id = (
                str(panel_channel_id)
            )

            await session.commit()