"""
Schedule cog
- Provides /schedule to display a mock hackathon schedule
- Demonstrates sending an embed in response to a slash command
"""
import discord
from discord.ext import commands


class Schedule(commands.Cog):
	def __init__(self, bot: discord.Bot) -> None:
		self.bot = bot

	@discord.slash_command(name="schedule", description="Show the hackathon schedule")
	async def schedule(self, ctx: discord.ApplicationContext):
		"""Respond with a mock event schedule as an embed."""
		embed = discord.Embed(
			title="Hackathon Schedule",
			description="Here's the mock schedule for the event",
			color=discord.Color.blurple(),
		)
		embed.add_field(name="09:00", value="Check-in & Breakfast", inline=False)
		embed.add_field(name="10:00", value="Opening Ceremony", inline=False)
		embed.add_field(name="10:30", value="Hacking Begins", inline=False)
		embed.add_field(name="12:30", value="Lunch", inline=False)
		embed.add_field(name="18:30", value="Dinner", inline=False)
		embed.add_field(name="22:00", value="Mini-Events & Games", inline=False)
		embed.add_field(name="09:00 (Day 2)", value="Breakfast", inline=False)
		embed.add_field(name="12:00 (Day 2)", value="Project Submissions Due", inline=False)
		embed.add_field(name="13:00 (Day 2)", value="Demos & Judging", inline=False)
		embed.add_field(name="16:00 (Day 2)", value="Closing Ceremony", inline=False)
		await ctx.respond(embed=embed)


def setup(bot: discord.Bot) -> None:
	"""py-cord extension entry point."""
	bot.add_cog(Schedule(bot))