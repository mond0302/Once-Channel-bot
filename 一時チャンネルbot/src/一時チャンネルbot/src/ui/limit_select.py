import discord

from src.services.db_service import (
    is_owner,
    update_user_limit,
)


class UserLimitSelect(
    discord.ui.Select
):

    def __init__(
        self,
        channel_id: int,
    ):

        self.channel_id = channel_id

        options = [
            discord.SelectOption(
                label="制限なし",
                value="0",
                description="ユーザー数を制限しません"
            )
        ]

        for i in range(1, 100):

            options.append(
                discord.SelectOption(
                    label=f"{i}人",
                    value=str(i),
                )
            )

        super().__init__(
            placeholder="人数制限を選択してください",
            min_values=1,
            max_values=1,
            options=options,
        )

    async def callback(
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

        limit = int(self.values[0])

        try:

            await channel.edit(
                user_limit=limit
            )

            await update_user_limit(
                self.channel_id,
                limit,
            )

            if limit == 0:

                message = (
                    "人数制限を解除しました。"
                )

            else:

                message = (
                    f"人数制限を {limit} 人に設定しました。"
                )

            await interaction.response.send_message(
                message,
                ephemeral=True,
            )

        except discord.Forbidden:

            await interaction.response.send_message(
                "人数制限を変更する権限がありません。",
                ephemeral=True,
            )

        except Exception as e:

            await interaction.response.send_message(
                f"エラーが発生しました。\n{e}",
                ephemeral=True,
            )


class UserLimitView(
    discord.ui.View
):

    def __init__(
        self,
        channel_id: int,
    ):

        super().__init__(
            timeout=60
        )

        self.add_item(
            UserLimitSelect(
                channel_id
            )
        )