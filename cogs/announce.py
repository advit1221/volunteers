"""
Announce cog
- Provides /announce message to send an announcement to the current channel
- Demonstrates a simple slash command with one string option
"""
import discord
from discord.ext import commands


class Announce(commands.Cog):
	def __init__(self, bot: discord.Bot) -> None:
		self.bot = bot

	@discord.slash_command(name="announce", description="Send an announcement message")
	async def announce(self, ctx: discord.ApplicationContext, message: str):
		"""Slash command handler for /announce.

		Parameters
		- message: The announcement text to send
		"""
		await ctx.respond(f"📢 Announcement: {message}")


def setup(bot: discord.Bot) -> None:
	"""py-cord extension entry point."""
	bot.add_cog(Announce(bot))