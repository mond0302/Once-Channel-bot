import discord

from discord.ext import commands

from src.ui.control_panel import ControlPanelView


class EphemeralVCBot(commands.Bot):

    def __init__(self):

        intents = discord.Intents.default()
        intents.voice_states = True
        intents.guilds = True

        super().__init__(
            command_prefix="!",
            intents=intents,
        )

    async def setup_hook(self):

        await self.load_extension(
            "src.cogs.voice"
        )

        await self.load_extension(
            "src.cogs.admin"
        )

        self.add_view(
            ControlPanelView()
        )

        await self.tree.sync()

from src.services.db_service import (
    get_all_sessions,
    delete_voice_session,
)

from src.ui.control_panel import (
    ControlPanelView
)

async def setup_hook(self):

    await self.load_extension(
        "src.cogs.voice"
    )

    await self.load_extension(
        "src.cogs.admin"
    )

    sessions = await get_all_sessions()

    for session in sessions:

        channel = self.get_channel(
        int(session.channel_id)
        )

        if channel is None:
            await delete_voice_session(
            int(session.channel_id)
        )
        continue

    self.add_view(
        ControlPanelView(
            int(session.channel_id)
        )
    )