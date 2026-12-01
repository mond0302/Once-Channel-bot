import discord

from src.services.db_service import (
    is_owner,
)


class RenameModal(
    discord.ui.Modal,
    title="VC名変更"
):

    vc_name = discord.ui.TextInput(
        label="新しいVC名",
        placeholder="新しいVC名を入力してください",
        min_length=1,
        max_length=100,
        required=True,
    )

    def __init__(
        self,
        channel_id: int,
    ):
        super().__init__()

        self.channel_id = channel_id

    async def on_submit(
        self,
        interaction: discord.Interaction,
    ):

        channel = interaction.guild.get_channel(
            self.channel_id
        )

        if channel is None:

            await interaction.response.send_message(
                "VCが存在しません。",
                ephemeral=True,
            )
            return

        is_admin = (
            interaction.user.guild_permissions.administrator
        )

        owner = await is_owner(
            self.channel_id,
            interaction.user.id,
        )

        if not owner and not is_admin:

            await interaction.response.send_message(
                "部屋主または管理者のみ操作できます。",
                ephemeral=True,
            )
            return

        try:

            await channel.edit(
                name=str(self.vc_name)
            )

            await interaction.response.send_message(
                f"VC名を「{self.vc_name}」に変更しました。",
                ephemeral=True,
            )

        except discord.Forbidden:

            await interaction.response.send_message(
                "VC名変更権限がありません。",
                ephemeral=True,
            )

        except Exception as e:

            await interaction.response.send_message(
                f"エラーが発生しました。\n{e}",
                ephemeral=True,
            )