# Discord Hackathon Bot

A feature-rich Discord bot built with py-cord that uses slash commands and a modular cogs structure. Perfect for managing hackathon events, teams, announcements, and helpdesk support.

## ✨ Features

This bot includes the following slash commands organized into separate cogs:

### 📢 Announcements (`/announce`)
- Send formatted announcements to channels
- Supports custom embed colors and @everyone pings
- Requires "Manage Messages" permission

### 📅 Schedule (`/schedule`)
- Display hackathon event schedules
- Multiple view types: full schedule, today's events, next event
- Interactive and informative embeds

### 🎫 Helpdesk (`/helpdesk`)
- Submit and track support questions
- Categorized question system
- Staff can view and manage questions
- Persistent storage using JSON files

### 🏆 Teams (`/teams`)
- View all hackathon teams
- Get detailed team information
- Find teams looking for members
- Random team spotlight feature

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- A Discord bot token (see setup instructions below)

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Up Discord Bot

1. Go to the [Discord Developer Portal](https://discord.com/developers/applications)
2. Click "New Application" and give it a name
3. Go to the "Bot" section in the sidebar
4. Click "Add Bot"
5. Copy the bot token (keep this secret!)
6. Under "Privileged Gateway Intents", enable:
   - Server Members Intent (if you plan to use member-related features)
   - Message Content Intent

### 3. Configure Environment

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and add your bot token:
   ```env
   DISCORD_BOT_TOKEN=your_actual_bot_token_here
   ```

### 4. Invite Bot to Server

1. In the Discord Developer Portal, go to "OAuth2" > "URL Generator"
2. Select scopes:
   - `bot`
   - `applications.commands`
3. Select bot permissions:
   - Send Messages
   - Use Slash Commands
   - Embed Links
   - Manage Messages (for announcements)
4. Copy the generated URL and open it to invite the bot to your server

### 5. Run the Bot

```bash
python bot.py
```

You should see output like:
```
Loaded cog: cogs.announce
Loaded cog: cogs.schedule
Loaded cog: cogs.helpdesk
Loaded cog: cogs.teams
YourBotName#1234 has connected to Discord!
Bot is in 1 guilds
Slash commands synced!
```

## 📁 Project Structure

```
discord-hackathon-bot/
├── bot.py                 # Main bot file
├── cogs/                  # Command modules
│   ├── __init__.py
│   ├── announce.py        # Announcement commands
│   ├── schedule.py        # Schedule commands
│   ├── helpdesk.py        # Helpdesk commands
│   └── teams.py           # Team management commands
├── requirements.txt       # Python dependencies
├── .env.example          # Environment template
├── .env                  # Your actual environment (create this)
└── README.md             # This file
```

## 🎮 Usage Examples

### Announcement Command
```
/announce message:Welcome to our hackathon! ping_everyone:True color:ff0000
```

### Schedule Commands
```
/schedule view_type:full      # Show complete schedule
/schedule view_type:today     # Show today's events
/schedule view_type:next      # Show next upcoming event
```

### Helpdesk Commands
```
/helpdesk action:ask question:How do I join a team? category:general
/helpdesk action:status       # Check your submitted questions
/helpdesk action:list         # View recent questions (staff only)
```

### Teams Commands
```
/teams action:list            # List all teams
/teams action:details team_id:1  # Get detailed team info
/teams action:random          # Show random team spotlight
/teams action:looking         # Show teams recruiting members
```

## 🔧 Customization

### Adding New Commands

1. Create a new cog file in the `cogs/` directory
2. Follow the existing cog structure:
   ```python
   import discord
   from discord.ext import commands

   class YourCog(commands.Cog):
       def __init__(self, bot):
           self.bot = bot
       
       @discord.slash_command(name="yourcommand", description="Your description")
       async def your_command(self, ctx):
           await ctx.respond("Hello!")

   def setup(bot):
       bot.add_cog(YourCog(bot))
   ```
3. Add the cog to the `cog_files` list in `bot.py`

### Modifying Data

- **Schedule**: Edit the `hackathon_schedule` list in `cogs/schedule.py`
- **Teams**: Edit the `hackathon_teams` list in `cogs/teams.py`
- **Helpdesk**: Questions are automatically saved to `helpdesk_questions.json`

## 🛡️ Permissions

The bot requires these permissions:
- **Send Messages**: Basic communication
- **Use Slash Commands**: For all slash commands
- **Embed Links**: For rich embeds
- **Manage Messages**: For announcement commands (optional)

## 🐛 Troubleshooting

### Common Issues

1. **"Invalid bot token" error**
   - Double-check your token in the `.env` file
   - Make sure there are no extra spaces or characters

2. **Commands not appearing**
   - Ensure the bot has "applications.commands" scope
   - Try kicking and re-inviting the bot
   - Commands may take a few minutes to sync

3. **Permission errors**
   - Check if the bot has required permissions in your server
   - For announcements, ensure "Manage Messages" permission

4. **Cog loading errors**
   - Check console output for specific error messages
   - Ensure all files are in the correct directory structure

### Debug Mode

Enable debug logging by setting `DEBUG=True` in your `.env` file for more detailed error information.

## 📝 Development

### Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

### Code Style

- Follow PEP 8 guidelines
- Use descriptive variable and function names
- Add docstrings to classes and methods
- Include error handling for user-facing commands

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Support

If you encounter any issues or have questions:

1. Check the troubleshooting section above
2. Review the Discord.py documentation
3. Create an issue in the repository
4. Join the Discord.py community for help

---

**Happy Hacking! 🚀**