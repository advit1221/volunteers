import discord
from discord.ext import commands

# -------------------------------------------------------------
# cogs/schedule.py
# Provides a /schedule command that returns a mock hackathon schedule.
# -------------------------------------------------------------

MOCK_SCHEDULE = [
	{"time": "09:00", "event": "Check-in & Breakfast"},
	{"time": "10:00", "event": "Opening Ceremony"},
	{"time": "11:00", "event": "Hacking Begins"},
	{"time": "13:00", "event": "Lunch"},
	{"time": "15:00", "event": "Workshop: Intro to APIs"},
	{"time": "19:00", "event": "Dinner"},
	{"time": "22:00", "event": "Mini-games & Social"},
	{"time": "08:00 (Day 2)", "event": "Breakfast"},
	{"time": "12:00 (Day 2)", "event": "Project Submissions Due"},
	{"time": "14:00 (Day 2)", "event": "Demos & Judging"},
	{"time": "17:00 (Day 2)", "event": "Awards & Closing"},
]

class Schedule(commands.Cog):
	def __init__(self, bot: commands.Bot):
		self.bot = bot

	@discord.slash_command(description="Show the hackathon schedule")
	async def schedule(self, ctx: discord.ApplicationContext):
		"""Slash command: /schedule
		Returns a mock schedule for a hackathon.
		"""
		embed = discord.Embed(title="Hackathon Schedule", color=discord.Color.green())
		for item in MOCK_SCHEDULE:
			embed.add_field(name=item["time"], value=item["event"], inline=False)
		await ctx.respond(embed=embed)


def setup(bot: commands.Bot):
	bot.add_cog(Schedule(bot))