import discord

from discord.ext import commands

from src.services.db_service import (
    get_all_sessions,
)

from src.ui.control_panel import (
    ControlPanelView,
)


class EphemeralVCBot(
    commands.Bot
):

    def __init__(self):

        intents = discord.Intents.default()

        intents.guilds = True
        intents.voice_states = True
        intents.members = True

        super().__init__(
            command_prefix="!",
            intents=intents,
        )

    async def setup_hook(
        self,
    ):

        #
        # Cog読込
        #
        await self.load_extension(
            "src.cogs.admin"
        )

        await self.load_extension(
            "src.cogs.voice"
        )

        #
        # Persistent View復元
        #
        sessions = await get_all_sessions()

        for session in sessions:

            try:

                self.add_view(
                    ControlPanelView(
                        int(
                            session.channel_id
                        )
                    )
                )

            except Exception as e:

                print(
                    "[View Restore Error]",
                    e,
                )

        #
        # Slash Command同期
        #
        try:

            synced = (
                await self.tree.sync()
            )

            print(
                f"[Slash Sync] "
                f"{len(synced)} command(s)"
            )

        except Exception as e:

            print(
                "[Sync Error]",
                e,
            )

    async def on_ready(
        self,
    ):

        print(
            "=" * 50
        )

        print(
            f"Logged in as "
            f"{self.user}"
        )

        print(
            f"User ID: "
            f"{self.user.id}"
        )

        print(
            "=" * 50
        )