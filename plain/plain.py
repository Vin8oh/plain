
import discord
from discord.ext import commands


class Plain(commands.Cog):
    """Convert Discord embeds into plain text."""

    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="plain")
    async def plain(self, ctx, message_id: str = None):
        """Usage: .plain <message_id>"""

        # Check for a message ID
        if not message_id:
            await ctx.send(
                "Usage: .plain <MessageID>"
            )
            return

        # Validate the message ID
        try:
            message_id = int(message_id)
        except ValueError:
            await ctx.send(
                "Invalid message ID. Please provide a valid ID."
            )
            return

        # Fetch the original message
        try:
            message = await ctx.channel.fetch_message(
                message_id
            )

        except discord.NotFound:
            await ctx.send(
                "Couldn't find that message in this channel."
            )
            return

        except discord.Forbidden:
            await ctx.send(
                "I don't have permission to read that message."
            )
            return

        except discord.HTTPException:
            await ctx.send(
                "Something went wrong while fetching that message."
            )
            return

        # Check for embeds
        if not message.embeds:
            await ctx.send(
                "That message doesn't contain any embeds."
            )
            return

        # Extract only actual message content
        converted = []

        for embed in message.embeds:

            if embed.description:
                converted.append(embed.description)

            for field in embed.fields:
                if field.value:
                    converted.append(field.value)

        # Check whether readable content exists
        if not converted:
            await ctx.send(
                "No readable message content was found."
            )
            return

        # Combine extracted content
        result = "\n\n".join(converted)

        # Send the converted text
        for i in range(0, len(result), 1900):
            await ctx.send(result[i:i + 1900])

    
    
    @commands.command(name="tag")
    async def tag(self, ctx, *, tag_name: str = None):
        """Usage: .tag <tag>"""

        if not tag_name:
            await ctx.send("Usage: .tag <tag>")
            return

        import re

        tag_name = tag_name.strip().lower()

        tag_name = re.sub(
            r"[^a-z0-9-]+", "-", tag_name
        )
        tag_name = re.sub(
            r"-+", "-", tag_name
        ).strip("-")

        if not tag_name:
            await ctx.send("Please provide a valid tag.")
            return

        # Preserve the existing recipient portion
        parts = ctx.channel.name.split("-", 1)

        if len(parts) < 2:
            await ctx.send(
                "Couldn't identify the recipient in this channel name."
            )
            return

        recipient = parts[1]
        new_name = f"{tag_name}┃{recipient}"

        if len(new_name) > 100:
            await ctx.send("Channel name is too long.")
            return

        try:
            await ctx.channel.edit(
                name=new_name,
                reason=f"Ticket tag changed to {tag_name}"
            )

        except discord.Forbidden:
            await ctx.send(
                "I don't have permission to rename this channel."
            )

        except discord.HTTPException:
            await ctx.send(
                "Failed to rename this channel."
            )


async def setup(bot):
    await bot.add_cog(Plain(bot))
