# Telethon Admin Assigner

A simple Telegram bot built with [Telethon](https://github.com/LonamiWebs/Telethon) that promotes a user to admin in a configured channel when a predefined command is received in private chat.

## Features

- Listens for a specific private command
- Checks whether the bot is already an admin in the target channel
- Promotes the command sender to admin
- Uses environment variables for configuration

## Requirements

- Python 3.10+
- A valid Telegram API ID and API Hash
- A Telegram bot token
- The bot must already be added to the target channel with admin rights

## Installation

Clone the repository:
```bash
git clone https://github.com/your-username/telethon-admin-assigner.git
cd telethon-admin-assigner
cp .env.example .env # and add data
pip install uv
uv sync
uv run bot/main.py
```
