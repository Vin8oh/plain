
import discord
from discord.ext import commands


class Plain(commands.Cog):
    """Converts Discord embeds into readable plain text."""

    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_message(self, message):
        # Ignore bot messages and messages without embeds
        if message.author.bot or not message.embeds:
            return

        converted = []

        for embed in message.embeds:
            if embed.title:
                converted.append(embed.title)

            if embed.description:
                converted.append(embed.description)

            for field in embed.fields:
                converted.append(f"{field.name}:\n{field.value}")

            if embed.footer and embed.footer.text:
                converted.append(embed.footer.text)

        if converted:
            await message.channel.send(
                "\n\n".join(converted)
            )


async def setup(bot):
    await bot.add_cog(Plain(bot))
