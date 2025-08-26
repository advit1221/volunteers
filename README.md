# 🤖 Hackathon Discord Bot

A feature-rich Discord bot built with py-cord for managing hackathon events. The bot uses slash commands and a modular cogs structure for easy maintenance and extensibility.

## 🚀 Features

- **📢 Announcements** (`/announce`) - Send formatted announcements with optional @everyone ping
- **📅 Schedule** (`/schedule`) - Display hackathon event timeline with detailed information
- **🎫 Helpdesk** (`/helpdesk`) - Submit and manage support tickets with categorization
- **👥 Teams** (`/teams`, `/team`, `/randomteam`) - View team information and project details
- **🔒 Permission System** - Role-based access control for moderation commands
- **📊 Logging** - Comprehensive command usage logging
- **🎨 Rich Embeds** - Beautiful, informative message formatting

## 📋 Requirements

- Python 3.8 or higher
- A Discord Bot Token
- Basic understanding of Discord server management

## 🛠️ Installation & Setup

### Step 1: Clone or Download the Project

```bash
git clone <repository-url>
cd hackathon-discord-bot
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Create Your Discord Bot

1. Go to the [Discord Developer Portal](https://discord.com/developers/applications)
2. Click "New Application" and give it a name
3. Go to the "Bot" section in the left sidebar
4. Click "Add Bot"
5. Under "Token", click "Copy" to copy your bot token
6. **Keep this token secure and never share it publicly!**

### Step 4: Set Up Environment Variables

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Edit the `.env` file and replace `your_bot_token_here` with your actual bot token:
   ```env
   DISCORD_BOT_TOKEN=YOUR_ACTUAL_BOT_TOKEN_HERE
   ```

### Step 5: Configure Bot Permissions

In the Discord Developer Portal, go to the "OAuth2" > "URL Generator" section:

**Required Scopes:**
- `bot`
- `applications.commands`

**Required Bot Permissions:**
- Send Messages
- Use Slash Commands
- Embed Links
- Read Message History
- Manage Messages (for announcements)

Copy the generated URL and use it to invite the bot to your server.

### Step 6: Run the Bot

```bash
python bot.py
```

If everything is set up correctly, you should see:
```
YourBotName#1234 has connected to Discord!
Bot is in 1 guilds
Loaded cog: cogs.announce
Loaded cog: cogs.schedule
Loaded cog: cogs.helpdesk
Loaded cog: cogs.teams
Synced X command(s)
```

## 📚 Available Commands

### 🔓 Public Commands (Anyone can use)

| Command | Description | Usage |
|---------|-------------|-------|
| `/schedule` | Display hackathon timeline | `/schedule` |
| `/teams` | List all participating teams | `/teams` |
| `/team` | Get details about a specific team | `/team CodeCrafters` |
| `/randomteam` | Show a random team spotlight | `/randomteam` |
| `/helpdesk` | Submit a support ticket | `/helpdesk How do I submit my project?` |

### 🔒 Moderator Commands (Manage Messages permission required)

| Command | Description | Usage |
|---------|-------------|-------|
| `/announce` | Send formatted announcements | `/announce Welcome to our hackathon!` |
| `/tickets` | View helpdesk tickets | `/tickets` or `/tickets open` |

## 🏗️ Project Structure

```
hackathon-discord-bot/
├── bot.py              # Main bot file and entry point
├── requirements.txt    # Python dependencies
├── .env.example       # Environment variables template
├── .env              # Your actual environment variables (create this)
├── helpdesk_questions.json  # Helpdesk tickets storage (auto-created)
└── cogs/             # Bot command modules
    ├── __init__.py   # Makes cogs a Python package
    ├── announce.py   # Announcement commands
    ├── schedule.py   # Schedule display commands
    ├── helpdesk.py   # Support ticket system
    └── teams.py      # Team management commands
```

## 🎯 Customization

### Adding New Commands

1. Create a new file in the `cogs/` directory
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
3. Add the cog to the `load_cogs()` function in `bot.py`

### Modifying Team/Schedule Data

- **Teams**: Edit the `_create_mock_teams()` method in `cogs/teams.py`
- **Schedule**: Edit the `_create_mock_schedule()` method in `cogs/schedule.py`

### Customizing Helpdesk Categories

Edit the `choices` parameter in the `category` option in `cogs/helpdesk.py`:
```python
choices=["Technical", "General", "Registration", "Your Custom Category"]
```

## 🐛 Troubleshooting

### Bot doesn't respond to commands
- Ensure the bot has proper permissions in your server
- Check that slash commands are synced (restart the bot)
- Verify the bot token is correct in your `.env` file

### Missing dependencies error
```bash
pip install --upgrade py-cord python-dotenv
```

### Permission errors
- Make sure the bot has "Use Slash Commands" permission
- For announcement commands, ensure "Manage Messages" permission

### Bot goes offline frequently
- Check your hosting environment
- Ensure stable internet connection
- Consider using a proper hosting service for production

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

## 📞 Support

If you need help or have questions:
1. Check the troubleshooting section above
2. Open an issue on the repository
3. Join our Discord server (if available)

---

**Happy Hacking! 🎉**