import discord
from discord.ext import commands

# -------------------------------------------------------------
# cogs/teams.py
# Provides a /teams command that lists sample prototype teams.
# -------------------------------------------------------------

TEAMS = [
	{"name": "Team Atlas", "members": ["Ava", "Noah", "Mia"]},
	{"name": "Byte Brigade", "members": ["Liam", "Olivia", "Ethan"]},
	{"name": "Quantum Quokkas", "members": ["Sophia", "Lucas", "Emma"]},
]

class Teams(commands.Cog):
	def __init__(self, bot: commands.Bot):
		self.bot = bot

	@discord.slash_command(description="List prototype teams")
	async def teams(self, ctx: discord.ApplicationContext):
		"""Slash command: /teams
		Shows a list of example teams and their members.
		"""
		embed = discord.Embed(title="Teams", color=discord.Color.orange())
		for team in TEAMS:
			members = ", ".join(team["members"]) if team["members"] else "No members yet"
			embed.add_field(name=team["name"], value=members, inline=False)
		await ctx.respond(embed=embed)


def setup(bot: commands.Bot):
	bot.add_cog(Teams(bot))