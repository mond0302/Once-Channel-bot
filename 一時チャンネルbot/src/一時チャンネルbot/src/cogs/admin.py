import discord

from discord.ext import commands
from discord import app_commands

from src.config import settings

from src.services.db_service import (
    save_lobby,
)


class AdminCog(
    commands.Cog
):

    def __init__(
        self,
        bot: commands.Bot,
    ):
        self.bot = bot

    @app_commands.command(
        name="lobby",
        description="一時VCロビーを作成します",
    )
    @app_commands.default_permissions(
        administrator=True
    )
    async def lobby(
        self,
        interaction: discord.Interaction,
    ):

        guild = interaction.guild

        if guild is None:

            await interaction.response.send_message(
                "サーバー内で実行してください。",
                ephemeral=True,
            )
            return

        #
        # 既存ロビー確認
        #
        for channel in guild.voice_channels:

            if (
                channel.name
                == settings.CREATE_VC_NAME
            ):

                await interaction.response.send_message(
                    "既にロビーが存在します。",
                    ephemeral=True,
                )
                return

        #
        # カテゴリ作成
        #
        category = (
            await guild.create_category(
                settings.TEMP_VC_CATEGORY_NAME
            )
        )

        #
        # VC作成用チャンネル
        #
        lobby_channel = (
            await guild.create_voice_channel(
                settings.CREATE_VC_NAME,
                category=category,
            )
        )

        #
        # DB保存
        #
        await save_lobby(
            guild.id,
            lobby_channel.id,
        )

        embed = discord.Embed(
            title="✅ ロビー作成完了",
            description=(
                f"{lobby_channel.mention} に入室すると\n"
                "一時VCが作成されます。"
            ),
            color=discord.Color.green(),
        )

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True,
        )


async def setup(
    bot: commands.Bot,
):

    await bot.add_cog(
        AdminCog(bot)
    )