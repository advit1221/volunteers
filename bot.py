import os
import asyncio
import discord
from discord.ext import commands
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Define bot intents - required for Discord API v2+
intents = discord.Intents.default()
intents.message_content = True  # Required for reading message content
intents.guilds = True  # Required for slash commands

# Create bot instance with slash command support
bot = discord.Bot(intents=intents)

@bot.event
async def on_ready():
    """Event triggered when the bot is ready and connected to Discord."""
    print(f'{bot.user} has connected to Discord!')
    print(f'Bot is in {len(bot.guilds)} guilds')
    
    # Sync slash commands (this happens automatically with py-cord)
    print('Slash commands synced!')

@bot.event
async def on_application_command_error(ctx, error):
    """Global error handler for slash commands."""
    if isinstance(error, commands.CommandOnCooldown):
        await ctx.respond(f'Command is on cooldown. Try again in {round(error.retry_after, 2)} seconds.')
    elif isinstance(error, commands.MissingPermissions):
        await ctx.respond('You do not have permission to use this command.')
    else:
        await ctx.respond('An error occurred while processing the command.')
        print(f'Error in command {ctx.command}: {error}')

async def load_cogs():
    """Load all cog files from the cogs directory."""
    cog_files = [
        'cogs.announce',
        'cogs.schedule', 
        'cogs.helpdesk',
        'cogs.teams'
    ]
    
    for cog in cog_files:
        try:
            bot.load_extension(cog)
            print(f'Loaded cog: {cog}')
        except Exception as e:
            print(f'Failed to load cog {cog}: {e}')

async def main():
    """Main function to start the bot."""
    # Load all cogs before starting the bot
    await load_cogs()
    
    # Get the bot token from environment variables
    token = os.getenv('DISCORD_BOT_TOKEN')
    if not token:
        print('ERROR: DISCORD_BOT_TOKEN not found in environment variables!')
        print('Please create a .env file with your bot token.')
        return
    
    # Start the bot
    try:
        await bot.start(token)
    except discord.LoginFailure:
        print('ERROR: Invalid bot token provided!')
    except Exception as e:
        print(f'ERROR: Failed to start bot: {e}')

if __name__ == '__main__':
    # Run the bot using asyncio
    asyncio.run(main())