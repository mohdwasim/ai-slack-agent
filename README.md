# AI Slack Agent

A Slack bot powered by Groq's LLM that responds to mentions using @your-bot.

## Prerequisites

- Python 3.11+
- Slack Workspace with a bot user
- Groq API key

## Setup

### 1. Clone and Install Dependencies

```bash
cd ai-slack-agent
uv sync
```

### 2. Configure Environment Variables

Copy the example environment file and fill in your credentials:

```bash
cp .env.example .env
```

Edit `.env` with your actual values:

| Variable | Description |
|----------|-------------|
| `SLACK_BOT_TOKEN` | Your Slack Bot User OAuth Token (starts with `xoxb-`) |
| `SLACK_APP_TOKEN` | Your Slack App Token (starts with `xapp-`) |
| `GROQ_MODEL` | Groq model to use (default: `openai/gpt-oss-120b`) |
| `GROQ_API_KEY` | Your Groq API key |

### 3. Run the Bot

```bash
uv run python main.py
```

## Usage

1. Invite the bot to a channel or mention it with `@your-bot`
2. The bot will respond to messages using the Groq LLM

## Project Structure

```
ai-slack-agent/
├── main.py           # Main application entry point
├── pyproject.toml    # Project dependencies
├── .env.example      # Environment variable template
└── README.md         # This file
```