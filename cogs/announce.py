import discord
from discord.ext import commands

class Announce(commands.Cog):
    """
    Announcement cog for sending official announcements to channels.
    This cog provides the /announce command for moderators and admins.
    """
    
    def __init__(self, bot):
        self.bot = bot
    
    @discord.slash_command(
        name="announce",
        description="Send an official announcement to the current channel"
    )
    @discord.default_permissions(manage_messages=True)  # Requires manage messages permission
    async def announce(
        self, 
        ctx: discord.ApplicationContext,
        message: discord.Option(str, "The announcement message", required=True),
        ping_everyone: discord.Option(bool, "Whether to ping @everyone", default=False),
        color: discord.Option(str, "Embed color (hex without #)", default="3498db")
    ):
        """
        Send a formatted announcement embed to the current channel.
        
        Args:
            ctx: The application context
            message: The announcement message content
            ping_everyone: Whether to include @everyone ping
            color: Hex color code for the embed (without #)
        """
        try:
            # Validate color code
            try:
                color_int = int(color, 16)
            except ValueError:
                color_int = 0x3498db  # Default blue color
            
            # Create announcement embed
            embed = discord.Embed(
                title="📢 Announcement",
                description=message,
                color=color_int
            )
            embed.set_footer(
                text=f"Announced by {ctx.author.display_name}",
                icon_url=ctx.author.avatar.url if ctx.author.avatar else None
            )
            embed.timestamp = discord.utils.utcnow()
            
            # Prepare the message content
            content = "@everyone" if ping_everyone else None
            
            # Send the announcement
            await ctx.respond(
                content=content,
                embed=embed
            )
            
            # Log the announcement
            print(f"Announcement sent by {ctx.author} in {ctx.guild.name}#{ctx.channel.name}")
            
        except Exception as e:
            await ctx.respond(
                "❌ Failed to send announcement. Please try again.",
                ephemeral=True
            )
            print(f"Error in announce command: {e}")
    
    @announce.error
    async def announce_error(self, ctx, error):
        """Error handler for the announce command."""
        if isinstance(error, commands.MissingPermissions):
            await ctx.respond(
                "❌ You don't have permission to use this command. You need 'Manage Messages' permission.",
                ephemeral=True
            )
        else:
            await ctx.respond(
                "❌ An error occurred while processing the announcement.",
                ephemeral=True
            )

def setup(bot):
    """Function called by discord.py to load this cog."""
    bot.add_cog(Announce(bot))