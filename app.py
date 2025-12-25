import os
import random
import logging

import telebot
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("BOT_TOKEN is not set")

# Logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

bot = telebot.TeleBot(TOKEN)

# Keyboard
keyboard = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
keyboard.add('1d4', '1d6', '1d8', '1d10', '1d12', '1d20', '2d20+', '2d20-')


def roll_dice(text: str):
    # text like "1d20"
    sides = int(text[2:])
    return random.randint(1, sides)


@bot.message_handler(commands=['start', 'help'])
def handle_start_help(message):
    bot.send_message(
        message.chat.id,
        f'Dice bot is ready 🎲\nChoose a roll',
        reply_markup=keyboard)


@bot.message_handler(content_types=['text'])
def handle_text(message):
    text = (message.text or "").strip().lower()

    try:
        if text.startswith("1d") and text[2:].isdigit():
            bot.reply_to(message, str(roll_dice(text)))
            return

        if text in ("2d20+", "2d20-"):
            a = random.randint(1, 20)
            b = random.randint(1, 20)
            chosen = max(a, b) if text.endswith("+") else min(a, b)
            label = "highest" if text.endswith("+") else "lowest"
            bot.reply_to(message, f"first {a}, second: {b}\n{label}: {chosen}")
            return

        # Unknown input
        bot.reply_to(
            message,
            "I didn't understand. Use the keyboard buttons(e.g. 1d20)",
            reply_markup=keyboard,
        )

    except Exception as e:
        logging.exception("Error handling message")
        bot.reply_to(message, f"Error: {e}")



if __name__ == "__main__":
    bot.remove_webhook()
    bot.infinity_polling(skip_pending=True)