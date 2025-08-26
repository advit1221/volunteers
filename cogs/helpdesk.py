"""
Helpdesk cog
- Provides /helpdesk question to record a user's question
- Demonstrates basic state storage in memory
"""
from typing import List, Tuple

import discord
from discord.ext import commands


class Helpdesk(commands.Cog):
	def __init__(self, bot: discord.Bot) -> None:
		self.bot = bot
		# Store tuples of (user_id, question)
		self.questions: List[Tuple[int, str]] = []

	@discord.slash_command(name="helpdesk", description="Submit a question to the help desk")
	async def helpdesk(self, ctx: discord.ApplicationContext, question: str):
		"""Record a user's question; acknowledge receipt."""
		self.questions.append((ctx.author.id, question))
		await ctx.respond("Thanks! Your question has been recorded. A mentor will reach out soon.")

	@commands.Cog.listener()
	async def on_ready(self):
		# Optional: log that the cog is ready
		pass


def setup(bot: discord.Bot) -> None:
	"""py-cord extension entry point."""
	bot.add_cog(Helpdesk(bot))