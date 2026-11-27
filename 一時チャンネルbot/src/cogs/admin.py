import discord

from discord import app_commands
from discord.ext import commands

from src.services.db_service import save_lobby


class AdminCog(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="lobby"
    )
    async def lobby(
        self,
        interaction: discord.Interaction,
    ):

        guild = interaction.guild

        category = await guild.create_category(
            "🎙️ 一時VC"
        )

        lobby_channel = (
            await guild.create_voice_channel(
                "➕ VCを作成",
                category=category,
            )
        )

        await save_lobby(
            lobby_channel.id,
            guild.id,
        )

        await interaction.response.send_message(
            "ロビーVCを作成しました",
            ephemeral=True,
        )


async def setup(bot):
    await bot.add_cog(
        AdminCog(bot)
    )