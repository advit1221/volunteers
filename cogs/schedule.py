import discord
from discord.ext import commands
from datetime import datetime, timedelta

class Schedule(commands.Cog):
    """
    Schedule cog for displaying hackathon event schedules.
    
    This cog provides slash commands to view the hackathon schedule,
    including key events, deadlines, and workshops.
    """
    
    def __init__(self, bot):
        self.bot = bot
        # Mock hackathon schedule data
        self.schedule_data = self._create_mock_schedule()
    
    def _create_mock_schedule(self):
        """Create a mock hackathon schedule for demonstration."""
        # Use a base date for the schedule (you can modify this)
        base_date = datetime.now().replace(hour=9, minute=0, second=0, microsecond=0)
        
        schedule = [
            {
                "time": base_date.strftime("%H:%M"),
                "event": "🏁 Registration & Check-in",
                "description": "Welcome to the hackathon! Check in and grab your swag.",
                "location": "Main Lobby"
            },
            {
                "time": (base_date + timedelta(hours=1)).strftime("%H:%M"),
                "event": "🎤 Opening Ceremony",
                "description": "Welcome speech, rules overview, and team formation.",
                "location": "Main Auditorium"
            },
            {
                "time": (base_date + timedelta(hours=2)).strftime("%H:%M"),
                "event": "⚡ Hacking Begins!",
                "description": "Start building your amazing projects!",
                "location": "All Tracks"
            },
            {
                "time": (base_date + timedelta(hours=4)).strftime("%H:%M"),
                "event": "🍕 Lunch Break",
                "description": "Fuel up with some delicious food.",
                "location": "Cafeteria"
            },
            {
                "time": (base_date + timedelta(hours=6)).strftime("%H:%M"),
                "event": "🛠️ Workshop: API Integration",
                "description": "Learn how to integrate popular APIs into your project.",
                "location": "Workshop Room A"
            },
            {
                "time": (base_date + timedelta(hours=8)).strftime("%H:%M"),
                "event": "☕ Coffee & Networking",
                "description": "Take a break and connect with other participants.",
                "location": "Lounge Area"
            },
            {
                "time": (base_date + timedelta(hours=10)).strftime("%H:%M"),
                "event": "🌙 Midnight Snacks",
                "description": "Late-night fuel for the coding warriors.",
                "location": "Cafeteria"
            },
            {
                "time": (base_date + timedelta(hours=20)).strftime("%H:%M"),
                "event": "🏁 Submission Deadline",
                "description": "Final submissions due! Make sure to submit your project.",
                "location": "Online Portal"
            },
            {
                "time": (base_date + timedelta(hours=21)).strftime("%H:%M"),
                "event": "🎯 Project Presentations",
                "description": "Teams present their projects to judges.",
                "location": "Main Auditorium"
            },
            {
                "time": (base_date + timedelta(hours=23)).strftime("%H:%M"),
                "event": "🏆 Awards Ceremony",
                "description": "Announcing winners and closing remarks.",
                "location": "Main Auditorium"
            }
        ]
        
        return schedule
    
    @discord.slash_command(
        name="schedule",
        description="Display the hackathon event schedule"
    )
    async def schedule(self, ctx: discord.ApplicationContext):
        """
        Display the hackathon schedule.
        
        Args:
            ctx: The application context
        """
        # Create an embed for the schedule
        embed = discord.Embed(
            title="🗓️ Hackathon Schedule",
            description="Here's the complete schedule for our hackathon event!",
            color=discord.Color.green()
        )
        
        # Add schedule items to the embed
        schedule_text = ""
        for item in self.schedule_data:
            schedule_text += (
                f"**{item['time']}** - {item['event']}\n"
                f"📍 {item['location']}\n"
                f"ℹ️ {item['description']}\n\n"
            )
        
        # Split into multiple fields if the text is too long
        if len(schedule_text) > 1024:
            # Split schedule into chunks
            mid_point = len(self.schedule_data) // 2
            
            # First half
            first_half = ""
            for item in self.schedule_data[:mid_point]:
                first_half += (
                    f"**{item['time']}** - {item['event']}\n"
                    f"📍 {item['location']}\n"
                    f"ℹ️ {item['description']}\n\n"
                )
            
            # Second half
            second_half = ""
            for item in self.schedule_data[mid_point:]:
                second_half += (
                    f"**{item['time']}** - {item['event']}\n"
                    f"📍 {item['location']}\n"
                    f"ℹ️ {item['description']}\n\n"
                )
            
            embed.add_field(
                name="📅 Day 1 Events",
                value=first_half.strip(),
                inline=False
            )
            embed.add_field(
                name="📅 Day 1 Continued",
                value=second_half.strip(),
                inline=False
            )
        else:
            embed.add_field(
                name="📅 Event Timeline",
                value=schedule_text.strip(),
                inline=False
            )
        
        # Add footer with additional info
        embed.set_footer(
            text="💡 Tip: Times are approximate and subject to change. Stay tuned for updates!",
            icon_url=ctx.bot.user.avatar.url if ctx.bot.user.avatar else None
        )
        embed.timestamp = discord.utils.utcnow()
        
        # Send the schedule
        await ctx.respond(embed=embed)
        
        # Log the command usage
        print(f"Schedule requested by {ctx.author} in {ctx.guild.name}#{ctx.channel.name}")

def setup(bot):
    """Load the Schedule cog."""
    bot.add_cog(Schedule(bot))