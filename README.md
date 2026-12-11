AI Workflow Agent Bot

Overview
Deploy intelligent workflow assistants inside your groups easily. Connect multiple LLM providers, build custom workflow orchestration, and integrate various tools.

Features
- Connect multiple LLM providers
- Custom workflow orchestration
- Plugin and tool integration
- SQLite persistent storage

Local Setup
1. Clone the repository.
2. Install dependencies: pip install -r requirements.txt
3. Copy .env.example to .env and fill in your BOT_TOKEN.
4. Run the bot: python main.py

Deployment (Render or Koyeb)
1. Create a new Web Service or Background Worker.
2. Connect your GitHub repository.
3. Set build command: pip install -r requirements.txt
4. Set start command: python main.py
5. Add environment variable BOT_TOKEN.
