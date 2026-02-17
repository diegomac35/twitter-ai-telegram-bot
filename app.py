import os
import time
import requests
from openai import OpenAI
from telegram import Bot

# === VARIABLES DE ENTORNO ===
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
TWITTER_LIST_URL = os.getenv("TWITTER_LIST_URL")

client = OpenAI(api_key=OPENAI_API_KEY)
bot = Bot(token=TELEGRAM_TOKEN)


def get_tweets():
    """Obtiene el HTML de la lista de Twitter"""
    r = requests.get(TWITTER_LIST_URL)
    return r.text[:4000]  # recortamos para no gastar tokens


def summarize(text):
    """Resume con IA"""
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "You summarize crypto Twitter news."},
            {"role": "user", "content": text},
        ],
    )
    return response.choices[0].message.content


def send_telegram(message):
    bot.send_message(chat_id=TELEGRAM_CHAT_ID, text=message)


def main():
    print("Running bot...")
    tweets = get_tweets()
    summary = summarize(tweets)
    send_telegram(summary)


if __name__ == "__main__":
    while True:
        main()
        time.sleep(43200)  # 12 horas

