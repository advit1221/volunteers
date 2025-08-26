"""
Main bot entrypoint.
- Loads environment variables from .env
- Creates a py-cord discord.Bot instance using slash commands
- Loads cogs (extensions) from the `cogs/` directory
- Runs the bot
"""
import os
import sys
import logging

import discord
from discord.ext import commands
from dotenv import load_dotenv


# Load environment variables from .env
load_dotenv()

# Read bot token from environment
TOKEN = os.getenv("DISCORD_TOKEN")

# Basic logging setup for visibility
logging.basicConfig(
	level=logging.INFO,
	format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger("bot")

# Configure intents (no privileged intents needed for these examples)
intents = discord.Intents.default()

# Create the bot instance. discord.Bot natively supports slash commands in py-cord.
bot = discord.Bot(intents=intents)


@bot.event
async def on_ready():
	"""Fires when the bot has connected and is ready."""
	logger.info(f"Logged in as {bot.user} (id={bot.user.id})")
	logger.info("Slash commands are being synced if needed...")
	try:
		# py-cord usually auto-syncs; explicit sync is harmless
		await bot.sync_commands()
		logger.info("Slash commands synced.")
	except Exception as exc:
		logger.warning(f"Could not sync commands automatically: {exc}")


def load_extensions(bot_instance: commands.Bot) -> None:
	"""Load all cogs (extensions) contained in the cogs package.

	Edit this list to add/remove cogs.
	"""
	extensions = [
		"cogs.announce",
		"cogs.schedule",
		"cogs.helpdesk",
		"cogs.teams",
	]
	for ext in extensions:
		try:
			bot_instance.load_extension(ext)
			logger.info(f"Loaded extension: {ext}")
		except Exception as exc:
			logger.exception(f"Failed to load extension {ext}: {exc}")


def ensure_token_present(token: str | None) -> str:
	"""Validate token presence; exit with a helpful message if missing."""
	if not token:
		logger.error(
			"DISCORD_TOKEN was not found. Create a .env file with DISCORD_TOKEN=your-token"
		)
		sys.exit(1)
	return token


if __name__ == "__main__":
	ensure_token_present(TOKEN)
	load_extensions(bot)
	bot.run(TOKEN)