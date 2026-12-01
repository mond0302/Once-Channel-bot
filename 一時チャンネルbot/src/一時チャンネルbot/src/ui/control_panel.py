import discord

from src.services.db_service import (
    is_owner,
    update_lock_state,
)

from src.ui.rename_modal import (
    RenameModal,
)

from src.ui.limit_select import (
    UserLimitView,
)


class ControlPanelView(
    discord.ui.View
):

    def __init__(
        self,
        channel_id: int,
    ):
        super().__init__(
            timeout=None
        )

        self.channel_id = channel_id

    async def has_permission(
        self,
        interaction: discord.Interaction,
    ) -> bool:

        is_admin = (
            interaction.user.guild_permissions.administrator
        )

        owner = await is_owner(
            self.channel_id,
            interaction.user.id,
        )

        return owner or is_admin

    # ------------------------
    # 名前変更
    # ------------------------

    @discord.ui.button(
        label="🏷️ 名前変更",
        style=discord.ButtonStyle.secondary,
        custom_id="control_panel:rename",
    )
    async def rename_button(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button,
    ):

        if not await self.has_permission(
            interaction
        ):

            await interaction.response.send_message(
                "部屋主または管理者のみ操作できます。",
                ephemeral=True,
            )
            return

        await interaction.response.send_modal(
            RenameModal(
                self.channel_id
            )
        )

    # ------------------------
    # ロック
    # ------------------------

    @discord.ui.button(
        label="🔒 ロック",
        style=discord.ButtonStyle.secondary,
        custom_id="control_panel:lock",
    )
    async def lock_button(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button,
    ):

        if not await self.has_permission(
            interaction
        ):

            await interaction.response.send_message(
                "部屋主または管理者のみ操作できます。",
                ephemeral=True,
            )
            return

        channel = interaction.guild.get_channel(
            self.channel_id
        )

        if channel is None:

            await interaction.response.send_message(
                "VCが見つかりません。",
                ephemeral=True,
            )
            return

        overwrite = channel.overwrites_for(
            interaction.guild.default_role
        )

        locked = (
            overwrite.connect is False
        )

        if locked:

            overwrite.connect = None

            await update_lock_state(
                self.channel_id,
                False,
            )

            message = (
                "VCをアンロックしました。"
            )

        else:

            overwrite.connect = False

            await update_lock_state(
                self.channel_id,
                True,
            )

            message = (
                "VCをロックしました。"
            )

        await channel.set_permissions(
            interaction.guild.default_role,
            overwrite=overwrite,
        )

        await interaction.response.send_message(
            message,
            ephemeral=True,
        )

    # ------------------------
    # 人数制限
    # ------------------------

    @discord.ui.button(
        label="👥 人数制限",
        style=discord.ButtonStyle.secondary,
        custom_id="control_panel:limit",
    )
    async def limit_button(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button,
    ):

        if not await self.has_permission(
            interaction
        ):

            await interaction.response.send_message(
                "部屋主または管理者のみ操作できます。",
                ephemeral=True,
            )
            return

        await interaction.response.send_message(
            "人数制限を選択してください。",
            view=UserLimitView(
                self.channel_id
            ),
            ephemeral=True,
        )

    # ------------------------
    # 情報表示
    # ------------------------

    @discord.ui.button(
        label="ℹ️ 情報",
        style=discord.ButtonStyle.primary,
        custom_id="control_panel:info",
    )
    async def info_button(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button,
    ):

        channel = interaction.guild.get_channel(
            self.channel_id
        )

        if channel is None:

            await interaction.response.send_message(
                "VCが見つかりません。",
                ephemeral=True,
            )
            return

        users = []

        bots = []

        for member in channel.members:

            if member.bot:
                bots.append(
                    member.display_name
                )
            else:
                users.append(
                    member.display_name
                )

        embed = discord.Embed(
            title="VC情報",
            color=discord.Color.blurple(),
        )

        embed.add_field(
            name="チャンネル名",
            value=channel.name,
            inline=False,
        )

        embed.add_field(
            name="人数",
            value=f"{len(users)}人",
            inline=True,
        )

        embed.add_field(
            name="Bot",
            value=f"{len(bots)}体",
            inline=True,
        )

        embed.add_field(
            name="人数制限",
            value=(
                "なし"
                if channel.user_limit == 0
                else str(channel.user_limit)
            ),
            inline=False,
        )

        embed.add_field(
            name="参加ユーザー",
            value=(
                "\n".join(users)
                if users
                else "なし"
            ),
            inline=False,
        )

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True,
        )