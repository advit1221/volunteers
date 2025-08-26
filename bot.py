import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Bot configuration
intents = discord.Intents.default()
intents.message_content = True  # Required for some functionality
intents.guilds = True

# Create bot instance with slash command support
bot = commands.Bot(
    command_prefix='!',  # Fallback prefix (we'll use slash commands primarily)
    intents=intents,
    description="Hackathon Discord Bot with Slash Commands"
)

@bot.event
async def on_ready():
    """Called when the bot is ready and connected to Discord."""
    print(f'{bot.user} has connected to Discord!')
    print(f'Bot is in {len(bot.guilds)} guilds')
    
    # Sync slash commands
    try:
        synced = await bot.sync_commands()
        print(f'Synced {len(synced)} command(s)')
    except Exception as e:
        print(f'Failed to sync commands: {e}')

async def load_cogs():
    """Load all cog extensions."""
    cogs = [
        'cogs.announce',
        'cogs.schedule', 
        'cogs.helpdesk',
        'cogs.teams'
    ]
    
    for cog in cogs:
        try:
            bot.load_extension(cog)
            print(f'Loaded cog: {cog}')
        except Exception as e:
            print(f'Failed to load cog {cog}: {e}')

@bot.event
async def on_application_command_error(ctx, error):
    """Handle slash command errors."""
    if isinstance(error, commands.CommandOnCooldown):
        await ctx.respond(f"Command is on cooldown. Try again in {error.retry_after:.2f} seconds.")
    else:
        await ctx.respond(f"An error occurred: {str(error)}")
        print(f"Slash command error: {error}")

if __name__ == '__main__':
    # Get bot token from environment variable
    token = os.getenv('DISCORD_BOT_TOKEN')
    
    if not token:
        print("Error: DISCORD_BOT_TOKEN not found in environment variables.")
        print("Please create a .env file with your bot token.")
        exit(1)
    
    # Load cogs before starting the bot
    import asyncio
    asyncio.run(load_cogs())
    
    # Start the bot
    bot.run(token)