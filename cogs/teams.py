import discord
from discord.ext import commands
import random

class Teams(commands.Cog):
    """
    Teams cog for displaying and managing hackathon teams.
    
    This cog provides slash commands to view team information,
    including team members, projects, and progress updates.
    """
    
    def __init__(self, bot):
        self.bot = bot
        # Mock team data for demonstration
        self.teams_data = self._create_mock_teams()
    
    def _create_mock_teams(self):
        """Create mock team data for demonstration."""
        teams = [
            {
                "name": "CodeCrafters",
                "project": "AI-Powered Study Assistant",
                "description": "A smart study companion that helps students learn more effectively using AI.",
                "members": ["Alice Chen", "Bob Martinez", "Charlie Kim", "Diana Ross"],
                "tech_stack": ["Python", "TensorFlow", "React", "Node.js"],
                "progress": 75,
                "leader": "Alice Chen"
            },
            {
                "name": "DataDynamos",
                "project": "EcoTracker Mobile App",
                "description": "Track your carbon footprint and get personalized recommendations to go green.",
                "members": ["Eve Wilson", "Frank Zhang", "Grace Lee"],
                "tech_stack": ["Flutter", "Firebase", "Python", "APIs"],
                "progress": 60,
                "leader": "Eve Wilson"
            },
            {
                "name": "InnovatorsUnited",
                "project": "VirtualMeet Platform",
                "description": "Next-generation video conferencing with AR/VR integration.",
                "members": ["Henry Davis", "Iris Johnson", "Jack Thompson", "Kate Brown", "Leo Garcia"],
                "tech_stack": ["WebRTC", "Three.js", "Vue.js", "WebXR"],
                "progress": 45,
                "leader": "Henry Davis"
            },
            {
                "name": "TechTitans",
                "project": "SmartCity Dashboard",
                "description": "Real-time city analytics dashboard for urban planning and management.",
                "members": ["Maya Patel", "Noah Rodriguez", "Olivia Taylor"],
                "tech_stack": ["D3.js", "PostgreSQL", "FastAPI", "Docker"],
                "progress": 80,
                "leader": "Maya Patel"
            },
            {
                "name": "ByteBuilders",
                "project": "HealthMate Wearable",
                "description": "Smart health monitoring system with predictive analytics.",
                "members": ["Paul Anderson", "Quinn Murphy", "Rachel Green", "Sam Wilson"],
                "tech_stack": ["IoT", "Machine Learning", "React Native", "AWS"],
                "progress": 55,
                "leader": "Paul Anderson"
            },
            {
                "name": "PixelPioneers",
                "project": "CreativeCanvas AR",
                "description": "Augmented reality app for collaborative digital art creation.",
                "members": ["Tara Singh", "Uma Sharma", "Victor Chang"],
                "tech_stack": ["Unity", "ARCore", "C#", "Firebase"],
                "progress": 70,
                "leader": "Tara Singh"
            },
            {
                "name": "CloudChasers",
                "project": "FinanceFlow API",
                "description": "Microservices API for personal finance management with AI insights.",
                "members": ["Will Turner", "Xia Liu", "Yuki Tanaka", "Zoe Adams"],
                "tech_stack": ["Microservices", "Kubernetes", "Go", "MongoDB"],
                "progress": 40,
                "leader": "Will Turner"
            },
            {
                "name": "GameChangers",
                "project": "EduQuest Learning Game",
                "description": "Gamified learning platform that makes education fun and engaging.",
                "members": ["Alex Rivera", "Beth Cooper"],
                "tech_stack": ["Unity", "C#", "Node.js", "Socket.io"],
                "progress": 65,
                "leader": "Alex Rivera"
            }
        ]
        
        return teams
    
    @discord.slash_command(
        name="teams",
        description="Display all hackathon teams and their projects"
    )
    async def teams(self, ctx: discord.ApplicationContext):
        """
        Display all hackathon teams and their projects.
        
        Args:
            ctx: The application context
        """
        # Create main embed
        embed = discord.Embed(
            title="🏆 Hackathon Teams & Projects",
            description=f"Here are all {len(self.teams_data)} teams participating in our hackathon!",
            color=discord.Color.purple()
        )
        
        # Add teams to embed (limit to prevent message being too long)
        teams_per_page = 4
        current_teams = self.teams_data[:teams_per_page]
        
        for team in current_teams:
            # Create progress bar
            progress_bar = self._create_progress_bar(team['progress'])
            
            # Format team members
            members_text = ", ".join(team['members'])
            if len(members_text) > 50:
                members_text = f"{', '.join(team['members'][:2])} and {len(team['members']) - 2} others"
            
            # Format tech stack
            tech_stack = ", ".join(team['tech_stack'][:4])
            if len(team['tech_stack']) > 4:
                tech_stack += f" +{len(team['tech_stack']) - 4} more"
            
            embed.add_field(
                name=f"🚀 **{team['name']}** - {team['project']}",
                value=(
                    f"📝 **Description:** {team['description']}\n"
                    f"👥 **Team:** {members_text}\n"
                    f"👑 **Leader:** {team['leader']}\n"
                    f"🛠️ **Tech:** {tech_stack}\n"
                    f"📊 **Progress:** {progress_bar} {team['progress']}%"
                ),
                inline=False
            )
        
        # Add footer with navigation info if there are more teams
        if len(self.teams_data) > teams_per_page:
            embed.set_footer(
                text=f"Showing {teams_per_page} of {len(self.teams_data)} teams. Use /team <name> for specific team details.",
                icon_url=ctx.bot.user.avatar.url if ctx.bot.user.avatar else None
            )
        else:
            embed.set_footer(
                text="Good luck to all teams! 🍀",
                icon_url=ctx.bot.user.avatar.url if ctx.bot.user.avatar else None
            )
        
        embed.timestamp = discord.utils.utcnow()
        
        # Send the teams list
        await ctx.respond(embed=embed)
        
        # Log the command usage
        print(f"Teams list requested by {ctx.author} in {ctx.guild.name}#{ctx.channel.name}")
    
    @discord.slash_command(
        name="team",
        description="Get detailed information about a specific team"
    )
    async def team_info(
        self,
        ctx: discord.ApplicationContext,
        team_name: discord.Option(
            str,
            description="Name of the team to look up",
            required=True
        )
    ):
        """
        Get detailed information about a specific team.
        
        Args:
            ctx: The application context
            team_name: Name of the team to look up
        """
        # Find the team (case-insensitive search)
        team = None
        for t in self.teams_data:
            if t['name'].lower() == team_name.lower():
                team = t
                break
        
        if not team:
            # Create embed for team not found
            embed = discord.Embed(
                title="❌ Team Not Found",
                description=f"No team found with the name '{team_name}'.",
                color=discord.Color.red()
            )
            
            # Add available teams
            team_names = [t['name'] for t in self.teams_data]
            embed.add_field(
                name="Available Teams:",
                value=", ".join(team_names),
                inline=False
            )
            
            await ctx.respond(embed=embed, ephemeral=True)
            return
        
        # Create detailed team embed
        embed = discord.Embed(
            title=f"🚀 {team['name']}",
            description=f"**Project:** {team['project']}",
            color=discord.Color.gold()
        )
        
        embed.add_field(
            name="📝 Project Description",
            value=team['description'],
            inline=False
        )
        
        embed.add_field(
            name="👑 Team Leader",
            value=team['leader'],
            inline=True
        )
        
        embed.add_field(
            name="👥 Team Size",
            value=f"{len(team['members'])} members",
            inline=True
        )
        
        # Progress with bar
        progress_bar = self._create_progress_bar(team['progress'])
        embed.add_field(
            name="📊 Progress",
            value=f"{progress_bar} {team['progress']}%",
            inline=True
        )
        
        # Team members
        members_list = "\n".join([f"• {member}" for member in team['members']])
        embed.add_field(
            name="👥 Team Members",
            value=members_list,
            inline=False
        )
        
        # Tech stack with emojis
        tech_emojis = {
            "Python": "🐍", "JavaScript": "🟨", "React": "⚛️", "Node.js": "🟢",
            "TensorFlow": "🧠", "Flutter": "💙", "Firebase": "🔥", "Unity": "🎮",
            "C#": "💜", "Go": "🐹", "Vue.js": "💚", "Docker": "🐳",
            "Kubernetes": "☸️", "MongoDB": "🍃", "PostgreSQL": "🐘",
            "WebRTC": "📞", "Three.js": "🟦", "WebXR": "🥽", "D3.js": "📊",
            "FastAPI": "⚡", "IoT": "📡", "Machine Learning": "🤖",
            "React Native": "📱", "AWS": "☁️", "ARCore": "📱",
            "Microservices": "🔧", "Socket.io": "🔌", "APIs": "🔗"
        }
        
        tech_with_emojis = []
        for tech in team['tech_stack']:
            emoji = tech_emojis.get(tech, "🛠️")
            tech_with_emojis.append(f"{emoji} {tech}")
        
        embed.add_field(
            name="🛠️ Technology Stack",
            value="\n".join(tech_with_emojis),
            inline=False
        )
        
        # Add team color based on progress
        if team['progress'] >= 80:
            embed.colour = discord.Color.green()
        elif team['progress'] >= 60:
            embed.colour = discord.Color.gold()
        elif team['progress'] >= 40:
            embed.colour = discord.Color.orange()
        else:
            embed.colour = discord.Color.red()
        
        embed.set_footer(
            text=f"Keep up the great work, {team['name']}! 🎯",
            icon_url=ctx.bot.user.avatar.url if ctx.bot.user.avatar else None
        )
        embed.timestamp = discord.utils.utcnow()
        
        await ctx.respond(embed=embed)
        
        # Log the command usage
        print(f"Team info for '{team['name']}' requested by {ctx.author} in {ctx.guild.name}#{ctx.channel.name}")
    
    def _create_progress_bar(self, progress):
        """Create a visual progress bar."""
        filled = int(progress / 10)
        empty = 10 - filled
        bar = "🟩" * filled + "⬜" * empty
        return bar
    
    @discord.slash_command(
        name="randomteam",
        description="Get information about a random team"
    )
    async def random_team(self, ctx: discord.ApplicationContext):
        """
        Display information about a random team.
        
        Args:
            ctx: The application context
        """
        # Select a random team
        random_team = random.choice(self.teams_data)
        
        # Use the team_info logic but with a random team
        embed = discord.Embed(
            title=f"🎲 Random Team Spotlight: {random_team['name']}",
            description=f"**Project:** {random_team['project']}",
            color=discord.Color.from_rgb(
                random.randint(50, 255),
                random.randint(50, 255),
                random.randint(50, 255)
            )
        )
        
        embed.add_field(
            name="📝 Project Description",
            value=random_team['description'],
            inline=False
        )
        
        progress_bar = self._create_progress_bar(random_team['progress'])
        embed.add_field(
            name="📊 Progress",
            value=f"{progress_bar} {random_team['progress']}%",
            inline=False
        )
        
        members_list = ", ".join(random_team['members'])
        embed.add_field(
            name="👥 Team Members",
            value=members_list,
            inline=False
        )
        
        tech_stack = ", ".join(random_team['tech_stack'])
        embed.add_field(
            name="🛠️ Tech Stack",
            value=tech_stack,
            inline=False
        )
        
        embed.set_footer(
            text="🎲 Want to see another random team? Use /randomteam again!",
            icon_url=ctx.bot.user.avatar.url if ctx.bot.user.avatar else None
        )
        embed.timestamp = discord.utils.utcnow()
        
        await ctx.respond(embed=embed)
        
        # Log the command usage
        print(f"Random team ({random_team['name']}) requested by {ctx.author} in {ctx.guild.name}#{ctx.channel.name}")

def setup(bot):
    """Load the Teams cog."""
    bot.add_cog(Teams(bot))