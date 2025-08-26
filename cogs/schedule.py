import discord
from discord.ext import commands
from datetime import datetime, timedelta

class Schedule(commands.Cog):
    """
    Schedule cog for displaying hackathon event schedules.
    This cog provides the /schedule command to show upcoming events and timelines.
    """
    
    def __init__(self, bot):
        self.bot = bot
        # Mock schedule data - in a real bot, this might come from a database
        self.hackathon_schedule = [
            {
                "time": "9:00 AM",
                "event": "🚪 Registration & Check-in",
                "description": "Get your badge and welcome kit!"
            },
            {
                "time": "10:00 AM", 
                "event": "🎤 Opening Ceremony",
                "description": "Welcome speech and hackathon rules"
            },
            {
                "time": "10:30 AM",
                "event": "💡 Ideation & Team Formation",
                "description": "Pitch your ideas and find teammates"
            },
            {
                "time": "12:00 PM",
                "event": "🍕 Lunch Break",
                "description": "Fuel up for coding!"
            },
            {
                "time": "1:00 PM",
                "event": "💻 Hacking Begins!",
                "description": "Start building your amazing projects"
            },
            {
                "time": "3:00 PM",
                "event": "☕ Coffee & Snacks",
                "description": "Quick energy boost"
            },
            {
                "time": "6:00 PM",
                "event": "🍽️ Dinner",
                "description": "Network with other participants"
            },
            {
                "time": "8:00 PM",
                "event": "🛠️ Technical Workshops",
                "description": "Learn new skills and technologies"
            },
            {
                "time": "11:59 PM",
                "event": "⏰ Submission Deadline",
                "description": "Submit your projects on time!"
            },
            {
                "time": "12:00 AM",
                "event": "🏆 Judging & Awards",
                "description": "Present your projects to judges"
            }
        ]
    
    @discord.slash_command(
        name="schedule",
        description="Display the hackathon event schedule"
    )
    async def schedule(
        self,
        ctx: discord.ApplicationContext,
        view_type: discord.Option(
            str,
            "How to display the schedule",
            choices=["today", "full", "next"],
            default="full"
        )
    ):
        """
        Display the hackathon schedule in different formats.
        
        Args:
            ctx: The application context
            view_type: Type of schedule view (today, full, next)
        """
        try:
            if view_type == "next":
                # Show only the next upcoming event
                embed = self._create_next_event_embed()
            elif view_type == "today":
                # Show today's events (mock - shows first 5 events)
                embed = self._create_today_schedule_embed()
            else:
                # Show full schedule
                embed = self._create_full_schedule_embed()
            
            await ctx.respond(embed=embed)
            
        except Exception as e:
            await ctx.respond(
                "❌ Failed to retrieve schedule. Please try again.",
                ephemeral=True
            )
            print(f"Error in schedule command: {e}")
    
    def _create_full_schedule_embed(self):
        """Create an embed with the full hackathon schedule."""
        embed = discord.Embed(
            title="🗓️ Hackathon Schedule",
            description="Here's the complete schedule for our hackathon event!",
            color=0x00ff00
        )
        
        # Add schedule items as embed fields
        for item in self.hackathon_schedule:
            embed.add_field(
                name=f"{item['time']} - {item['event']}",
                value=item['description'],
                inline=False
            )
        
        embed.set_footer(text="All times are in local timezone")
        embed.timestamp = discord.utils.utcnow()
        
        return embed
    
    def _create_today_schedule_embed(self):
        """Create an embed with today's events (first 5 for demo)."""
        embed = discord.Embed(
            title="📅 Today's Schedule",
            description="Events happening today:",
            color=0x3498db
        )
        
        # Show first 5 events as "today's events"
        for item in self.hackathon_schedule[:5]:
            embed.add_field(
                name=f"{item['time']} - {item['event']}",
                value=item['description'],
                inline=False
            )
        
        embed.set_footer(text="Stay tuned for more events!")
        embed.timestamp = discord.utils.utcnow()
        
        return embed
    
    def _create_next_event_embed(self):
        """Create an embed showing the next upcoming event."""
        # For demo purposes, show the first event as "next"
        next_event = self.hackathon_schedule[0]
        
        embed = discord.Embed(
            title="⏰ Next Event",
            color=0xff9500
        )
        
        embed.add_field(
            name="📍 Coming Up",
            value=f"**{next_event['time']}** - {next_event['event']}",
            inline=False
        )
        
        embed.add_field(
            name="📝 Details",
            value=next_event['description'],
            inline=False
        )
        
        # Add a countdown (mock)
        embed.add_field(
            name="⏳ Time Until Event",
            value="Starting in 2 hours 30 minutes",
            inline=False
        )
        
        embed.set_footer(text="Don't miss it!")
        embed.timestamp = discord.utils.utcnow()
        
        return embed

def setup(bot):
    """Function called by discord.py to load this cog."""
    bot.add_cog(Schedule(bot))