import discord

from discord.ext import commands

from src.services.db_service import (
    is_lobby,
    is_temp_vc,
    save_voice_session,
    delete_voice_session,
)

from src.ui.control_panel import (
    ControlPanelView,
)


class VoiceCog(commands.Cog):

    def __init__(self, bot):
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

        # ------------------------
        # ロビー入室
        # ------------------------
        if (
            after.channel
            and await is_lobby(after.channel.id)
        ):
            await self.create_temp_vc(
                member,
                after.channel,
            )

        # ------------------------
        # 一時VC退出
        # ------------------------
        if (
            before.channel
            and await is_temp_vc(
                before.channel.id
            )
        ):
            await self.cleanup_channel(
                before.channel
            )

    async def create_temp_vc(
        self,
        member: discord.Member,
        lobby: discord.VoiceChannel,
    ):

        owner_overwrite = (
            discord.PermissionOverwrite(
                connect=True,
                manage_channels=True,
                move_members=True,
                mute_members=True,
                deafen_members=True,
                priority_speaker=True,
            )
        )

        overwrites = {
            member: owner_overwrite,
        }

        channel = (
            await lobby.guild.create_voice_channel(
                name=f"{member.display_name}のVC",
                category=lobby.category,
                overwrites=overwrites,
            )
        )

        await member.move_to(channel)

        await save_voice_session(
            channel.id,
            member.id,
            lobby.id,
        )

        control_message = await member.send(
        "VC管理パネル",
            view=ControlPanelView(
                channel.id
            ),
        )

        await update_control_message_id(
            channel.id,
            control_message.id,
        )

        embed = discord.Embed(
            title="VCを作成しました",
            description=(
                f"作成されたVC: {channel.name}\n\n"
                "下のボタンから管理できます。"
            ),
            color=discord.Color.green(),
        )

        try:
            await member.send(
                embed=embed,
                view=ControlPanelView(),
            )
        except discord.Forbidden:
            pass

    async def cleanup_channel(
        self,
        channel: discord.VoiceChannel,
    ):
        """
        VCが空になったら削除
        """

        if len(channel.members) > 0:
            return

        try:
            await delete_voice_session(
                channel.id
            )

            await channel.delete(
                reason=(
                    "Temporary VC cleanup"
                )
            )

        except discord.NotFound:
            pass

        except discord.Forbidden:
            pass


async def setup(bot):

    await bot.add_cog(
        VoiceCog(bot)
    )

from src.services.db_service import (
    save_voice_session,
    update_control_message_id,
)

