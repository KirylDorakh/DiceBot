# 🎲 DiceBot — Telegram Dice Roller Bot

DiceBot is a simple Telegram bot for rolling dice commonly used in tabletop RPGs (D&D, etc.).

The bot supports classic dice notation like `1d6`, `1d20`, and special rolls such as advantage/disadvantage (`2d20+`, `2d20-`).

---

## 🚀 Features

- Roll standard dice: `1d4`, `1d6`, `1d8`, `1d10`, `1d12`, `1d20`
- Telegram reply keyboard for quick access
- Environment-based token configuration (`.env`)

---
## ⚙️ Local Setup

### 1. Clone the repository
```bash
git clone https://github.com/KirylDorakh/DiceBot.git
cd DiceBot
```

### 2) Create and activate a virtual environment (recommended)

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows (PowerShell):
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3) Install dependencies
```bash
pip install -r requirements.txt
```

### 4) Configure environment variables
Create a `.env` file in the project root:
```dotenv
BOT_TOKEN=your_telegram_bot_token
```

### 5) Run the bot
```bash
python app.py
```