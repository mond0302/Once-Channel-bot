import discord

from discord.ext import commands

from src.config import settings

from src.services.db_service import (
    is_lobby,
    is_temp_vc,
    save_voice_session,
    delete_voice_session,
    update_panel_message,
)

from src.ui.control_panel import (
    ControlPanelView,
)


class VoiceCog(commands.Cog):

    def __init__(
        self,
        bot: commands.Bot,
    ):
        self.bot = bot

    @commands.Cog.listener()
    async def on_voice_state_update(
        self,
        member: discord.Member,
        before: discord.VoiceState,
        after: discord.VoiceState,
    ):

        if member.bot:
            return

        #
        # ロビー入室
        #
        if (
            after.channel
            and await is_lobby(
                after.channel.id
            )
        ):
            await self.create_temp_vc(
                member,
                after.channel,
            )

        #
        # VC退出
        #
        if (
            before.channel
            and await is_temp_vc(
                before.channel.id
            )
        ):
            await self.check_delete_channel(
                before.channel
            )

    async def create_temp_vc(
        self,
        member: discord.Member,
        lobby_channel: discord.VoiceChannel,
    ):

        guild = member.guild

        #
        # オーナー権限
        #
        overwrites = {
            member: discord.PermissionOverwrite(
                connect=True,
                manage_channels=True,
                move_members=True,
                view_channel=True,
            )
        }

        #
        # 一時VC作成
        #
        channel = (
            await guild.create_voice_channel(
                name=f"{member.display_name}のVC",
                category=lobby_channel.category,
                overwrites=overwrites,
            )
        )

        #
        # 作成者移動
        #
        await member.move_to(
            channel
        )

        #
        # DB保存
        #
        await save_voice_session(
            channel.id,
            member.id,
            lobby_channel.id,
        )

        #
        # VCチャット取得
        #
        try:

            message = await channel.send(
                settings.CONTROL_PANEL_MESSAGE,
                view=ControlPanelView(
                    channel.id
                ),
            )

            await update_panel_message(
                channel.id,
                message.id,
                channel.id,
            )

        except Exception:
            #
            # VCチャットが無効でも
            # VC自体は動作させる
            #
            pass

    async def check_delete_channel(
        self,
        channel: discord.VoiceChannel,
    ):

        #
        # Botを除く人間ユーザー
        #
        human_members = [

            member

            for member in channel.members

            if not member.bot
        ]

        #
        # 人間がいるなら維持
        #
        if len(human_members) > 0:

            return

        try:

            await delete_voice_session(
                channel.id
            )

            await channel.delete(
                reason=(
                    "Temporary VC Cleanup"
                )
            )

        except discord.NotFound:

            pass

        except discord.Forbidden:

            pass

        except Exception:

            pass


async def setup(
    bot: commands.Bot,
):

    await bot.add_cog(
        VoiceCog(bot)
    )