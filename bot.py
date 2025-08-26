import os
import logging

# Choose py-cord for Discord interactions with slash commands
import discord
from discord.ext import commands
from dotenv import load_dotenv

# -------------------------------------------------------------
# bot.py
# Entry point for the Discord bot. This file initializes the bot
# with slash command support, loads cogs from the cogs/ folder,
# and starts the bot using the token read from .env.
# -------------------------------------------------------------

# Load environment variables from a .env file
load_dotenv()

# Configure logging for basic visibility
logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(name)s: %(message)s")

# Intents: slash commands generally require default intents; adjust as needed
intents = discord.Intents.default()

# Use commands.Bot with py-cord to enable slash commands via @discord.slash_command
bot = commands.Bot(intents=intents)

# List of cogs to load from the cogs package
COGS = [
    "cogs.announce",
    "cogs.schedule",
    "cogs.helpdesk",
    "cogs.teams",
]

@bot.event
async def on_ready():
    logging.getLogger(__name__).info(f"Logged in as {bot.user} (ID: {bot.user.id})")
    logging.getLogger(__name__).info("Bot is ready.\nRegistered slash commands will sync on first use if necessary.")

# Load extensions (cogs) at startup
for ext in COGS:
    try:
        bot.load_extension(ext)
        logging.getLogger(__name__).info(f"Loaded extension: {ext}")
    except Exception as exc:
        logging.getLogger(__name__).exception(f"Failed to load extension {ext}: {exc}")


def main() -> None:
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        raise RuntimeError("DISCORD_TOKEN is not set. Create a .env with DISCORD_TOKEN=your_token_here")
    # Run the bot
    bot.run(token)


if __name__ == "__main__":
    main()