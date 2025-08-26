"""
Teams cog
- Provides /teams to list prototype teams
- Demonstrates composing a simple text response
"""
import discord
from discord.ext import commands


class Teams(commands.Cog):
	def __init__(self, bot: discord.Bot) -> None:
		self.bot = bot
		self.prototype_teams = [
			"Team Alpha — Computer Vision",
			"Team Beta — FinTech",
			"Team Gamma — HealthTech",
			"Team Delta — EdTech",
		]

	@discord.slash_command(name="teams", description="List prototype teams")
	async def teams(self, ctx: discord.ApplicationContext):
		"""List currently registered prototype teams."""
		listing = "\n".join(f"• {name}" for name in self.prototype_teams)
		await ctx.respond(f"Here are the prototype teams:\n{listing}")


def setup(bot: discord.Bot) -> None:
	"""py-cord extension entry point."""
	bot.add_cog(Teams(bot))