
import re
import discord
from discord.ext import commands


class Plain(commands.Cog):
    """Plain - ModMail utility commands."""

    def __init__(self, bot):
        self.bot = bot

    # -------------------------
    # PLAIN COMMAND
    # -------------------------

    @commands.command(name="plain")
    async def plain(self, ctx, message_id: str = None):
        """Convert an embed into plain text."""

        if not message_id:
            await ctx.send("Usage: .plain <MessageID>")
            return

        try:
            message_id = int(message_id)
        except ValueError:
            await ctx.send("Invalid message ID.")
            return

        try:
            message = await ctx.channel.fetch_message(message_id)

        except discord.NotFound:
            await ctx.send("Couldn't find that message in this channel.")
            return

        except discord.Forbidden:
            await ctx.send("I don't have permission to read that message.")
            return

        except discord.HTTPException:
            await ctx.send("Something went wrong while fetching that message.")
            return

        if not message.embeds:
            await ctx.send("That message doesn't contain any embeds.")
            return

        converted = []

        for embed in message.embeds:
            if embed.description:
                converted.append(embed.description)

            for field in embed.fields:
                if field.value:
                    converted.append(field.value)

        if not converted:
            await ctx.send("No readable message content was found.")
            return

        result = "\n\n".join(converted)

        for i in range(0, len(result), 1900):
            await ctx.send(result[i:i + 1900])

    # -------------------------
    # TAG COMMAND
    # -------------------------

    @commands.command(name="tag")
    async def tag(self, ctx, *, tag_name: str = None):
        """Rename a ticket channel using a tag."""

        if not tag_name:
            await ctx.send("Usage: .tag <tag>")
            return

        tag_name = tag_name.strip().lower()

        tag_name = re.sub(r"[^a-z0-9-]+", "-", tag_name)
        tag_name = re.sub(r"-+", "-", tag_name).strip("-")

        if not tag_name:
            await ctx.send("Please provide a valid tag.")
            return

        parts = ctx.channel.name.split("-", 1)

        if len(parts) < 2:
            await ctx.send(
                "Couldn't identify the recipient in this channel name."
            )
            return

        recipient = parts[1]
        new_name = f"{tag_name}-{recipient}"

        if len(new_name) > 100:
            await ctx.send("Channel name is too long.")
            return

        if ctx.channel.name == new_name:
            await ctx.message.add_reaction("✅")
            await ctx.reply(
                "Changes may take 10 minutes to take effect due to rate-limits",
                mention_author=False
            )
            return

        try:
            await ctx.channel.edit(
                name=new_name,
                reason=f"Ticket tag changed to {tag_name}"
            )

            await ctx.message.add_reaction("✅")

            await ctx.reply(
                "Changes may take 10 minutes to take effect due to rate-limits",
                mention_author=False
            )

        except discord.Forbidden:
            await ctx.send(
                "I don't have permission to rename this channel."
            )

        except discord.HTTPException as error:
            await ctx.send(
                f"Failed to rename this channel: {error}"
            )


async def setup(bot):
    await bot.add_cog(Plain(bot))


    
    
    
    @commands.command(name="tag")
    async def tag(self, ctx, *, tag_name: str = None):
        """Usage: .tag <custom tag>"""

        from core.utils import parse_channel_topic

        if not tag_name:
            await ctx.send("Usage: .tag <tag>")
            return

        tag_name = tag_name.strip().lower()

        tag_name = re.sub(r"[^a-z0-9-]+", "-", tag_name)
        tag_name = re.sub(r"-+", "-", tag_name).strip("-")

        if not tag_name:
            await ctx.send("Please provide a valid tag.")
            return

        # Get the recipient ID from the ModMail channel topic
        try:
            _, recipient_id, _ = parse_channel_topic(
                ctx.channel.topic
            )

            recipient = await self.bot.get_or_fetch_user(
                recipient_id
            )

        except Exception:
            await ctx.send(
                "Couldn't identify the ModMail recipient."
            )
            return

        # Preserve the original Discord username
        username = recipient.name.lower()

        username = re.sub(
            r"[^a-z0-9-]+", "-", username
        )
        username = re.sub(
            r"-+", "-", username
        ).strip("-")

        new_name = f"{tag_name}-{username}"

        if len(new_name) > 100:
            await ctx.send("Channel name is too long.")
            return

        try:
            if ctx.channel.name != new_name:
                await ctx.channel.edit(
                    name=new_name,
                    reason=f"Ticket tag changed to {tag_name}"
                )

            await ctx.message.add_reaction("✅")

            await ctx.reply(
                "Changes may take 10 minutes to take effect due to rate-limits",
                mention_author=False
            )

        except discord.Forbidden:
            await ctx.send(
                "I don't have permission to rename this channel."
            )

        except discord.HTTPException as error:
            await ctx.send(
                f"Failed to rename this channel: {error}"
            )



async def setup(bot):
    await bot.add_cog(Plain(bot))
