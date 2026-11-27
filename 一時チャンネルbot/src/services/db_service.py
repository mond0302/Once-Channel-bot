from sqlalchemy import select

from src.database.engine import AsyncSessionLocal
from src.database.models import Lobby, VoiceSession


async def save_lobby(channel_id, guild_id):

    async with AsyncSessionLocal() as session:

        lobby = Lobby(
            channel_id=str(channel_id),
            guild_id=str(guild_id),
        )

        session.add(lobby)

        await session.commit()


async def is_lobby(channel_id):

    async with AsyncSessionLocal() as session:

        result = await session.execute(
            select(Lobby).where(
                Lobby.channel_id == str(channel_id)
            )
        )

        return result.scalar_one_or_none() is not None


async def save_voice_session(
    channel_id,
    owner_id,
    lobby_id,
):

    async with AsyncSessionLocal() as session:

        session.add(
            VoiceSession(
                channel_id=str(channel_id),
                owner_id=str(owner_id),
                lobby_id=lobby_id,
            )
        )

        await session.commit()


async def is_temp_vc(channel_id):

    async with AsyncSessionLocal() as session:

        result = await session.execute(
            select(VoiceSession).where(
                VoiceSession.channel_id == str(channel_id)
            )
        )

        return result.scalar_one_or_none() is not None


async def get_session(channel_id):

    async with AsyncSessionLocal() as session:

        result = await session.execute(
            select(VoiceSession).where(
                VoiceSession.channel_id == str(channel_id)
            )
        )

        return result.scalar_one_or_none()


async def delete_voice_session(channel_id):

    async with AsyncSessionLocal() as session:

        result = await session.execute(
            select(VoiceSession).where(
                VoiceSession.channel_id == str(channel_id)
            )
        )

        vc = result.scalar_one_or_none()

        if vc:
            await session.delete(vc)
            await session.commit()

async def get_all_sessions():

    async with AsyncSessionLocal() as session:

        result = await session.execute(
            select(VoiceSession)
        )

        return result.scalars().all()

async def update_control_message_id(
    channel_id: int,
    message_id: int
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

            voice_session.control_message_id = (
                str(message_id)
            )

            await session.commit()