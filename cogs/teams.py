import discord
from discord.ext import commands
import random

class Teams(commands.Cog):
    """
    Teams cog for managing hackathon teams and participants.
    This cog provides the /teams command to view teams, join teams, and manage team information.
    """
    
    def __init__(self, bot):
        self.bot = bot
        # Mock team data - in a real bot, this would come from a database
        self.hackathon_teams = [
            {
                "id": 1,
                "name": "Code Crusaders",
                "project": "AI-Powered Study Assistant",
                "members": ["Alice Johnson", "Bob Smith", "Charlie Brown"],
                "tech_stack": ["Python", "TensorFlow", "React"],
                "looking_for": ["UI/UX Designer"],
                "contact": "@alice_j"
            },
            {
                "id": 2,
                "name": "Digital Innovators", 
                "project": "Sustainable Campus App",
                "members": ["Diana Prince", "Ethan Hunt"],
                "tech_stack": ["Node.js", "MongoDB", "Flutter"],
                "looking_for": ["Backend Developer", "Mobile Developer"],
                "contact": "@diana_wp"
            },
            {
                "id": 3,
                "name": "Pixel Pirates",
                "project": "Interactive Learning Game",
                "members": ["Frank Castle", "Grace Hopper", "Henry Ford", "Ivy League"],
                "tech_stack": ["Unity", "C#", "Firebase"],
                "looking_for": [],
                "contact": "@frank_c"
            },
            {
                "id": 4,
                "name": "Tech Titans",
                "project": "Blockchain Voting System",
                "members": ["Jack Ryan", "Karen Page"],
                "tech_stack": ["Solidity", "Web3.js", "React"],
                "looking_for": ["Smart Contract Developer", "Security Expert"],
                "contact": "@jack_r"
            },
            {
                "id": 5,
                "name": "Future Builders",
                "project": "Mental Health Support Bot",
                "members": ["Luna Lovegood"],
                "tech_stack": ["Python", "NLTK", "Discord.py"],
                "looking_for": ["Frontend Developer", "Data Scientist", "Psychologist"],
                "contact": "@luna_l"
            }
        ]
    
    @discord.slash_command(
        name="teams",
        description="View and manage hackathon teams"
    )
    async def teams(
        self,
        ctx: discord.ApplicationContext,
        action: discord.Option(
            str,
            "What would you like to do?",
            choices=["list", "details", "random", "looking"],
            default="list"
        ),
        team_id: discord.Option(
            int,
            "Team ID (for details action)",
            required=False,
            min_value=1,
            max_value=10
        )
    ):
        """
        Main teams command that handles different team-related actions.
        
        Args:
            ctx: The application context
            action: What action to perform
            team_id: Specific team ID for details view
        """
        try:
            if action == "list":
                await self._handle_list_teams(ctx)
            elif action == "details":
                await self._handle_team_details(ctx, team_id)
            elif action == "random":
                await self._handle_random_team(ctx)
            elif action == "looking":
                await self._handle_teams_looking(ctx)
                
        except Exception as e:
            await ctx.respond(
                "❌ An error occurred while processing your request.",
                ephemeral=True
            )
            print(f"Error in teams command: {e}")
    
    async def _handle_list_teams(self, ctx):
        """Handle listing all teams."""
        embed = discord.Embed(
            title="🏆 Hackathon Teams",
            description="Here are all the teams participating in our hackathon!",
            color=0x9b59b6
        )
        
        for team in self.hackathon_teams:
            member_count = len(team['members'])
            looking_count = len(team['looking_for'])
            status = f"👥 {member_count} members"
            
            if looking_count > 0:
                status += f" | 🔍 Looking for {looking_count} more"
            else:
                status += " | ✅ Team Complete"
            
            embed.add_field(
                name=f"**{team['id']}. {team['name']}**",
                value=f"**Project:** {team['project']}\n{status}\n**Contact:** {team['contact']}",
                inline=False
            )
        
        embed.add_field(
            name="📋 How to Join",
            value="Use `/teams details team_id:[number]` for more info about a specific team",
            inline=False
        )
        
        embed.set_footer(text=f"Total teams: {len(self.hackathon_teams)}")
        embed.timestamp = discord.utils.utcnow()
        
        await ctx.respond(embed=embed)
    
    async def _handle_team_details(self, ctx, team_id):
        """Handle showing detailed information about a specific team."""
        if not team_id:
            await ctx.respond(
                "❌ Please provide a team ID.\nExample: `/teams details team_id:1`",
                ephemeral=True
            )
            return
        
        # Find the team
        team = next((t for t in self.hackathon_teams if t['id'] == team_id), None)
        if not team:
            await ctx.respond(
                f"❌ Team with ID {team_id} not found.",
                ephemeral=True
            )
            return
        
        embed = discord.Embed(
            title=f"🏆 {team['name']} (Team #{team['id']})",
            description=f"**Project:** {team['project']}",
            color=0x3498db
        )
        
        # Team members
        members_text = "\n".join([f"• {member}" for member in team['members']])
        embed.add_field(
            name=f"👥 Team Members ({len(team['members'])})",
            value=members_text,
            inline=False
        )
        
        # Tech stack
        tech_text = " • ".join(team['tech_stack'])
        embed.add_field(
            name="💻 Tech Stack",
            value=tech_text,
            inline=False
        )
        
        # Looking for
        if team['looking_for']:
            looking_text = "\n".join([f"• {role}" for role in team['looking_for']])
            embed.add_field(
                name="🔍 Looking For",
                value=looking_text,
                inline=False
            )
        else:
            embed.add_field(
                name="✅ Team Status",
                value="Team is complete!",
                inline=False
            )
        
        # Contact info
        embed.add_field(
            name="📞 Contact",
            value=f"Reach out to {team['contact']} to join this team!",
            inline=False
        )
        
        embed.timestamp = discord.utils.utcnow()
        await ctx.respond(embed=embed)
    
    async def _handle_random_team(self, ctx):
        """Handle showing a random team."""
        team = random.choice(self.hackathon_teams)
        
        embed = discord.Embed(
            title="🎲 Random Team Spotlight",
            description=f"Here's a randomly selected team for you to check out!",
            color=0xe74c3c
        )
        
        embed.add_field(
            name=f"🏆 {team['name']}",
            value=f"**Project:** {team['project']}\n**Members:** {len(team['members'])}\n**Contact:** {team['contact']}",
            inline=False
        )
        
        if team['looking_for']:
            embed.add_field(
                name="🔍 They're Looking For",
                value=" • ".join(team['looking_for']),
                inline=False
            )
        
        embed.add_field(
            name="💡 Interested?",
            value=f"Use `/teams details team_id:{team['id']}` for more info!",
            inline=False
        )
        
        embed.timestamp = discord.utils.utcnow()
        await ctx.respond(embed=embed)
    
    async def _handle_teams_looking(self, ctx):
        """Handle showing teams that are looking for members."""
        looking_teams = [team for team in self.hackathon_teams if team['looking_for']]
        
        embed = discord.Embed(
            title="🔍 Teams Looking for Members",
            description="These teams are actively recruiting new members!",
            color=0xf39c12
        )
        
        if not looking_teams:
            embed.description = "All teams are currently complete! Check back later."
            embed.add_field(
                name="💡 Want to Start a New Team?",
                value="Contact the organizers to register your new team!",
                inline=False
            )
        else:
            for team in looking_teams:
                looking_text = " • ".join(team['looking_for'])
                embed.add_field(
                    name=f"**{team['name']}** (ID: {team['id']})",
                    value=f"**Project:** {team['project']}\n**Looking for:** {looking_text}\n**Contact:** {team['contact']}",
                    inline=False
                )
        
        embed.add_field(
            name="📋 How to Join",
            value="Contact the team directly or use `/teams details` for more information",
            inline=False
        )
        
        embed.set_footer(text=f"{len(looking_teams)} teams looking for members")
        embed.timestamp = discord.utils.utcnow()
        
        await ctx.respond(embed=embed)

def setup(bot):
    """Function called by discord.py to load this cog."""
    bot.add_cog(Teams(bot))