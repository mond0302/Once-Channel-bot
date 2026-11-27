import discord

from discord import ui


class ControlPanelView(ui.View):

    def __init__(
        self,
        channel_id: int,
    ):
        super().__init__(
            timeout=None
        )

        self.channel_id = channel_id

    @ui.button(
        label="🔒 ロック",
        style=discord.ButtonStyle.secondary,
        custom_id="control_panel:lock",
    )
    async def lock_button(
        self,
        interaction: discord.Interaction,
        button: ui.Button,
    ):

        channel = (
            interaction.guild.get_channel(
                self.channel_id
            )
        )

        if channel is None:

            await interaction.response.send_message(
                "VCが存在しません",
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

            button.label = "🔒 ロック"

            msg = "アンロックしました"

        else:

            overwrite.connect = False

            button.label = "🔓 アンロック"

            msg = "ロックしました"

        await channel.set_permissions(
            interaction.guild.default_role,
            overwrite=overwrite,
        )

        await interaction.response.edit_message(
            view=self
        )

        await interaction.followup.send(
            msg,
            ephemeral=True,
        )