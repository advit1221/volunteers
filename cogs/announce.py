import discord
from discord.ext import commands

# -------------------------------------------------------------
# cogs/announce.py
# Provides a simple /announce command that echoes an announcement
# message as an embedded message.
# -------------------------------------------------------------

class Announce(commands.Cog):
	def __init__(self, bot: commands.Bot):
		self.bot = bot

	@discord.slash_command(description="Send an announcement message as an embed")
	async def announce(self, ctx: discord.ApplicationContext, message: str):
		"""Slash command: /announce message
		Sends an announcement embed with the provided message.
		"""
		embed = discord.Embed(title="Announcement", description=message, color=discord.Color.blurple())
		embed.set_footer(text=f"Requested by {ctx.author}")
		await ctx.respond(embed=embed)


def setup(bot: commands.Bot):
	bot.add_cog(Announce(bot))