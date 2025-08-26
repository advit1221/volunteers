import os
import json
import discord
from discord.ext import commands

# -------------------------------------------------------------
# cogs/helpdesk.py
# Provides a /helpdesk command that records a user's question to a
# JSONL file under data/helpdesk_questions.jsonl for later review.
# -------------------------------------------------------------

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
QUESTIONS_FILE = os.path.join(DATA_DIR, "helpdesk_questions.jsonl")

class HelpDesk(commands.Cog):
	def __init__(self, bot: commands.Bot):
		self.bot = bot
		os.makedirs(DATA_DIR, exist_ok=True)

	@discord.slash_command(description="Submit a helpdesk question to organizers")
	async def helpdesk(self, ctx: discord.ApplicationContext, question: str):
		"""Slash command: /helpdesk question
		Stores the question with user and timestamp to a JSONL file.
		"""
		entry = {
			"user_id": str(ctx.author.id),
			"username": str(ctx.author),
			"question": question,
			"guild_id": str(ctx.guild_id) if ctx.guild_id else None,
			"channel_id": str(ctx.channel_id) if ctx.channel_id else None,
		}
		with open(QUESTIONS_FILE, "a", encoding="utf-8") as f:
			f.write(json.dumps(entry, ensure_ascii=False) + "\n")

		await ctx.respond("Your question has been recorded. Organizers will review it soon! ✅", ephemeral=True)


def setup(bot: commands.Bot):
	bot.add_cog(HelpDesk(bot))