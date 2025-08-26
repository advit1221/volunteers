import discord
from discord.ext import commands
import json
import os
from datetime import datetime

class Helpdesk(commands.Cog):
    """
    Helpdesk cog for managing user questions and support requests.
    This cog provides the /helpdesk command for users to submit questions
    and for staff to view and manage support tickets.
    """
    
    def __init__(self, bot):
        self.bot = bot
        self.questions_file = 'helpdesk_questions.json'
        self.questions = self._load_questions()
    
    def _load_questions(self):
        """Load questions from JSON file or create empty list if file doesn't exist."""
        try:
            if os.path.exists(self.questions_file):
                with open(self.questions_file, 'r') as f:
                    return json.load(f)
            return []
        except Exception as e:
            print(f"Error loading questions: {e}")
            return []
    
    def _save_questions(self):
        """Save questions to JSON file."""
        try:
            with open(self.questions_file, 'w') as f:
                json.dump(self.questions, f, indent=2, default=str)
        except Exception as e:
            print(f"Error saving questions: {e}")
    
    @discord.slash_command(
        name="helpdesk",
        description="Submit a question or view helpdesk information"
    )
    async def helpdesk(
        self,
        ctx: discord.ApplicationContext,
        action: discord.Option(
            str,
            "What would you like to do?",
            choices=["ask", "status", "list"],
            default="ask"
        ),
        question: discord.Option(
            str,
            "Your question (required for 'ask' action)",
            required=False
        ),
        category: discord.Option(
            str,
            "Question category",
            choices=["technical", "general", "discord", "event"],
            default="general",
            required=False
        )
    ):
        """
        Main helpdesk command that handles different actions.
        
        Args:
            ctx: The application context
            action: What action to perform (ask, status, list)
            question: The question to ask (for 'ask' action)
            category: Category of the question
        """
        try:
            if action == "ask":
                await self._handle_ask_question(ctx, question, category)
            elif action == "status":
                await self._handle_status(ctx)
            elif action == "list":
                await self._handle_list_questions(ctx)
                
        except Exception as e:
            await ctx.respond(
                "❌ An error occurred while processing your request.",
                ephemeral=True
            )
            print(f"Error in helpdesk command: {e}")
    
    async def _handle_ask_question(self, ctx, question, category):
        """Handle submitting a new question."""
        if not question:
            await ctx.respond(
                "❌ Please provide a question when using the 'ask' action.\n"
                "Example: `/helpdesk ask question:How do I join a team?`",
                ephemeral=True
            )
            return
        
        # Create question record
        question_id = len(self.questions) + 1
        question_data = {
            "id": question_id,
            "user_id": ctx.author.id,
            "username": str(ctx.author),
            "question": question,
            "category": category,
            "timestamp": datetime.utcnow().isoformat(),
            "status": "open",
            "guild_id": ctx.guild.id if ctx.guild else None,
            "channel_id": ctx.channel.id
        }
        
        # Add to questions list and save
        self.questions.append(question_data)
        self._save_questions()
        
        # Create confirmation embed
        embed = discord.Embed(
            title="✅ Question Submitted",
            description="Your question has been recorded successfully!",
            color=0x00ff00
        )
        
        embed.add_field(
            name="🆔 Ticket ID",
            value=f"#{question_id}",
            inline=True
        )
        
        embed.add_field(
            name="📂 Category",
            value=category.title(),
            inline=True
        )
        
        embed.add_field(
            name="❓ Your Question",
            value=question[:500] + ("..." if len(question) > 500 else ""),
            inline=False
        )
        
        embed.set_footer(text="Staff will respond to your question soon!")
        embed.timestamp = discord.utils.utcnow()
        
        await ctx.respond(embed=embed)
        
        # Log the question
        print(f"New helpdesk question #{question_id} from {ctx.author}")
    
    async def _handle_status(self, ctx):
        """Handle showing helpdesk status and user's questions."""
        user_questions = [q for q in self.questions if q['user_id'] == ctx.author.id]
        
        embed = discord.Embed(
            title="🎫 Your Helpdesk Status",
            color=0x3498db
        )
        
        if not user_questions:
            embed.description = "You haven't submitted any questions yet."
            embed.add_field(
                name="📝 How to Submit",
                value="Use `/helpdesk ask question:Your question here`",
                inline=False
            )
        else:
            embed.description = f"You have {len(user_questions)} question(s) on record."
            
            # Show last 3 questions
            for question in user_questions[-3:]:
                status_emoji = "🟢" if question['status'] == "resolved" else "🟡"
                embed.add_field(
                    name=f"{status_emoji} Ticket #{question['id']} - {question['category'].title()}",
                    value=f"{question['question'][:100]}{'...' if len(question['question']) > 100 else ''}",
                    inline=False
                )
        
        # Add general stats
        total_questions = len(self.questions)
        open_questions = len([q for q in self.questions if q['status'] == 'open'])
        
        embed.add_field(
            name="📊 Helpdesk Stats",
            value=f"Total: {total_questions} | Open: {open_questions}",
            inline=True
        )
        
        embed.timestamp = discord.utils.utcnow()
        await ctx.respond(embed=embed, ephemeral=True)
    
    async def _handle_list_questions(self, ctx):
        """Handle listing recent questions (staff only)."""
        # Check if user has manage messages permission (basic staff check)
        if not ctx.author.guild_permissions.manage_messages:
            await ctx.respond(
                "❌ You don't have permission to view the question list.",
                ephemeral=True
            )
            return
        
        embed = discord.Embed(
            title="📋 Recent Helpdesk Questions",
            description="Last 5 submitted questions:",
            color=0xff9500
        )
        
        if not self.questions:
            embed.description = "No questions have been submitted yet."
        else:
            # Show last 5 questions
            for question in self.questions[-5:]:
                status_emoji = "🟢" if question['status'] == "resolved" else "🟡"
                user = self.bot.get_user(question['user_id'])
                username = user.display_name if user else question['username']
                
                embed.add_field(
                    name=f"{status_emoji} #{question['id']} - {question['category'].title()}",
                    value=f"**User:** {username}\n**Question:** {question['question'][:150]}{'...' if len(question['question']) > 150 else ''}",
                    inline=False
                )
        
        embed.set_footer(text="Use this for quick overview of recent questions")
        embed.timestamp = discord.utils.utcnow()
        
        await ctx.respond(embed=embed, ephemeral=True)

def setup(bot):
    """Function called by discord.py to load this cog."""
    bot.add_cog(Helpdesk(bot))