
from discord.ext import commands


class Plain(commands.Cog):
    """Convert Discord embeds into plain text using a message ID."""

    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="plain")
    async def plain(self, ctx, message_id: int):
        """Usage: .plain <message_id>"""

        try:
            message = await ctx.channel.fetch_message(message_id)

        except commands.BadArgument:
            await ctx.send("Please provide a valid message ID.")
            return

        except Exception as error:
            await ctx.send(
                f"Couldn't find that message: {error}"
            )
            return

        if not message.embeds:
            await ctx.send("That message doesn't contain any embeds.")
            return

        converted = []

        for embed in message.embeds:
            if embed.author.name:
                converted.append(embed.author.name)

            if embed.title:
                converted.append(embed.title)

            if embed.description:
                converted.append(embed.description)

            for field in embed.fields:
                converted.append(
                    f"{field.name}:\n{field.value}"
                )

            if embed.footer.text:
                converted.append(embed.footer.text)

        if not converted:
            await ctx.send("No readable text was found in that embed.")
            return

        result = "\n\n".join(converted)

        for i in range(0, len(result), 1900):
            await ctx.send(result[i:i + 1900])


async def setup(bot):
    await bot.add_cog(Plain(bot))
