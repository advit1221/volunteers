import discord
from discord.ext import commands

class Announce(commands.Cog):
    """
    Announcement cog for sending announcements to channels.
    
    This cog provides slash commands for moderators to send 
    announcements and important messages to the server.
    """
    
    def __init__(self, bot):
        self.bot = bot
    
    @discord.slash_command(
        name="announce",
        description="Send an announcement message to the current channel"
    )
    async def announce(
        self,
        ctx: discord.ApplicationContext,
        message: discord.Option(
            str,
            description="The announcement message to send",
            required=True
        ),
        ping_everyone: discord.Option(
            bool,
            description="Whether to ping @everyone (default: False)",
            required=False,
            default=False
        )
    ):
        """
        Send an announcement message.
        
        Args:
            ctx: The application context
            message: The announcement message content
            ping_everyone: Whether to include @everyone ping
        """
        # Check if user has manage messages permission
        if not ctx.author.guild_permissions.manage_messages:
            await ctx.respond(
                "❌ You don't have permission to use this command. "
                "You need the 'Manage Messages' permission.",
                ephemeral=True
            )
            return
        
        # Create announcement embed
        embed = discord.Embed(
            title="📢 Announcement",
            description=message,
            color=discord.Color.blue()
        )
        embed.set_footer(
            text=f"Announced by {ctx.author.display_name}",
            icon_url=ctx.author.avatar.url if ctx.author.avatar else None
        )
        embed.timestamp = discord.utils.utcnow()
        
        # Prepare the message content
        content = "@everyone" if ping_everyone else None
        
        # Send the announcement
        try:
            await ctx.respond(content=content, embed=embed)
            
            # Log the announcement
            print(f"Announcement sent by {ctx.author} in {ctx.guild.name}#{ctx.channel.name}: {message}")
            
        except discord.Forbidden:
            await ctx.respond(
                "❌ I don't have permission to send messages in this channel.",
                ephemeral=True
            )
        except Exception as e:
            await ctx.respond(
                f"❌ An error occurred while sending the announcement: {str(e)}",
                ephemeral=True
            )

def setup(bot):
    """Load the Announce cog."""
    bot.add_cog(Announce(bot))