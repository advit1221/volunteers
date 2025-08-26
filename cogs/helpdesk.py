import discord
from discord.ext import commands
import json
import os
from datetime import datetime

class Helpdesk(commands.Cog):
    """
    Helpdesk cog for recording and managing user questions and support requests.
    
    This cog provides slash commands for participants to submit questions
    and for moderators to view and manage support tickets.
    """
    
    def __init__(self, bot):
        self.bot = bot
        self.questions_file = "helpdesk_questions.json"
        self.questions = self._load_questions()
    
    def _load_questions(self):
        """Load questions from JSON file."""
        if os.path.exists(self.questions_file):
            try:
                with open(self.questions_file, 'r') as f:
                    return json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                return []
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
        description="Submit a question or support request to the helpdesk"
    )
    async def helpdesk(
        self,
        ctx: discord.ApplicationContext,
        question: discord.Option(
            str,
            description="Your question or support request",
            required=True
        ),
        category: discord.Option(
            str,
            description="Category of your question",
            choices=["Technical", "General", "Registration", "Team Formation", "Judging", "Other"],
            required=False,
            default="General"
        ),
        urgent: discord.Option(
            bool,
            description="Is this an urgent request? (default: False)",
            required=False,
            default=False
        )
    ):
        """
        Submit a question to the helpdesk.
        
        Args:
            ctx: The application context
            question: The user's question or support request
            category: Category of the question
            urgent: Whether this is an urgent request
        """
        # Create a unique ticket ID
        ticket_id = f"TICKET-{len(self.questions) + 1:04d}"
        
        # Create question record
        question_record = {
            "ticket_id": ticket_id,
            "user_id": ctx.author.id,
            "user_name": str(ctx.author),
            "user_display_name": ctx.author.display_name,
            "question": question,
            "category": category,
            "urgent": urgent,
            "timestamp": datetime.now().isoformat(),
            "status": "open",
            "guild_id": ctx.guild.id,
            "guild_name": ctx.guild.name,
            "channel_id": ctx.channel.id,
            "channel_name": ctx.channel.name
        }
        
        # Add to questions list and save
        self.questions.append(question_record)
        self._save_questions()
        
        # Create response embed
        embed = discord.Embed(
            title="🎫 Support Ticket Created",
            description=f"Your question has been recorded with ticket ID: **{ticket_id}**",
            color=discord.Color.green() if not urgent else discord.Color.orange()
        )
        
        embed.add_field(
            name="📝 Your Question",
            value=question[:1000] + ("..." if len(question) > 1000 else ""),
            inline=False
        )
        
        embed.add_field(
            name="📂 Category",
            value=category,
            inline=True
        )
        
        embed.add_field(
            name="⚠️ Priority",
            value="🔥 Urgent" if urgent else "📋 Normal",
            inline=True
        )
        
        embed.add_field(
            name="📊 Status",
            value="🟢 Open",
            inline=True
        )
        
        embed.set_footer(
            text="Our team will review your question and get back to you soon!",
            icon_url=ctx.bot.user.avatar.url if ctx.bot.user.avatar else None
        )
        embed.timestamp = discord.utils.utcnow()
        
        # Send confirmation to user
        await ctx.respond(embed=embed, ephemeral=True)
        
        # Try to send notification to moderators (if there's a specific channel)
        # This is optional and will fail silently if no mod channel exists
        try:
            # Look for a channel named "mod-helpdesk" or similar
            mod_channels = [ch for ch in ctx.guild.text_channels 
                          if any(keyword in ch.name.lower() 
                                for keyword in ['mod', 'staff', 'admin', 'helpdesk'])]
            
            if mod_channels:
                mod_embed = discord.Embed(
                    title="🆘 New Support Ticket",
                    description=f"A new {'urgent ' if urgent else ''}support ticket has been created.",
                    color=discord.Color.red() if urgent else discord.Color.blue()
                )
                
                mod_embed.add_field(
                    name="🎫 Ticket ID",
                    value=ticket_id,
                    inline=True
                )
                
                mod_embed.add_field(
                    name="👤 User",
                    value=f"{ctx.author.mention} ({ctx.author})",
                    inline=True
                )
                
                mod_embed.add_field(
                    name="📂 Category",
                    value=category,
                    inline=True
                )
                
                mod_embed.add_field(
                    name="📝 Question",
                    value=question[:500] + ("..." if len(question) > 500 else ""),
                    inline=False
                )
                
                # Send to the first mod channel found
                await mod_channels[0].send(embed=mod_embed)
                
        except Exception as e:
            # Log error but don't fail the command
            print(f"Could not send mod notification: {e}")
        
        # Log the question
        priority_text = "URGENT" if urgent else "NORMAL"
        print(f"[{priority_text}] Helpdesk ticket {ticket_id} created by {ctx.author} in {ctx.guild.name}: {question[:100]}...")
    
    @discord.slash_command(
        name="tickets",
        description="View helpdesk tickets (moderators only)"
    )
    async def view_tickets(
        self,
        ctx: discord.ApplicationContext,
        status: discord.Option(
            str,
            description="Filter by ticket status",
            choices=["all", "open", "closed"],
            required=False,
            default="open"
        ),
        user: discord.Option(
            discord.Member,
            description="Filter by specific user",
            required=False,
            default=None
        )
    ):
        """
        View helpdesk tickets (moderators only).
        
        Args:
            ctx: The application context
            status: Filter by ticket status
            user: Filter by specific user
        """
        # Check if user has manage messages permission
        if not ctx.author.guild_permissions.manage_messages:
            await ctx.respond(
                "❌ You don't have permission to use this command. "
                "You need the 'Manage Messages' permission.",
                ephemeral=True
            )
            return
        
        # Filter questions
        filtered_questions = self.questions.copy()
        
        if status != "all":
            filtered_questions = [q for q in filtered_questions if q.get("status", "open") == status]
        
        if user:
            filtered_questions = [q for q in filtered_questions if q.get("user_id") == user.id]
        
        if not filtered_questions:
            embed = discord.Embed(
                title="🎫 No Tickets Found",
                description="No tickets match your criteria.",
                color=discord.Color.blue()
            )
            await ctx.respond(embed=embed, ephemeral=True)
            return
        
        # Create embed with tickets
        embed = discord.Embed(
            title=f"🎫 Helpdesk Tickets ({status.title()})",
            description=f"Found {len(filtered_questions)} ticket(s)",
            color=discord.Color.blue()
        )
        
        # Show up to 10 most recent tickets
        recent_tickets = sorted(filtered_questions, key=lambda x: x.get("timestamp", ""), reverse=True)[:10]
        
        for ticket in recent_tickets:
            priority = "🔥" if ticket.get("urgent", False) else "📋"
            status_emoji = "🟢" if ticket.get("status", "open") == "open" else "🔴"
            
            embed.add_field(
                name=f"{priority} {ticket['ticket_id']} - {ticket.get('category', 'General')}",
                value=(
                    f"{status_emoji} **User:** {ticket.get('user_display_name', 'Unknown')}\n"
                    f"📝 **Question:** {ticket['question'][:100]}{'...' if len(ticket['question']) > 100 else ''}\n"
                    f"🕐 **Created:** {ticket['timestamp'][:16].replace('T', ' ')}"
                ),
                inline=False
            )
        
        if len(filtered_questions) > 10:
            embed.set_footer(text=f"Showing 10 most recent tickets out of {len(filtered_questions)} total")
        
        await ctx.respond(embed=embed, ephemeral=True)

def setup(bot):
    """Load the Helpdesk cog."""
    bot.add_cog(Helpdesk(bot))