import os
import telebot
from telebot import types

BOT_TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "👋 Привет! Я бот Amanah Caller. Используй команды:\n\n/all — отметить всех\n/online — отметить тех, кто онлайн.")

@bot.message_handler(commands=['all'])
def tag_all(message):
    try:
        chat_id = message.chat.id
        members = bot.get_chat_administrators(chat_id)
        members_list = bot.get_chat(chat_id).get_members_count()
        tagged = ""
        for member in bot.get_chat_administrators(chat_id):
            user = member.user
            if not user.is_bot:
                tagged += f"@{user.username or user.first_name} "
        bot.send_message(chat_id, f"{message.from_user.first_name} тегнул всех 👇\n\n{tagged}")
    except Exception as e:
        bot.reply_to(message, f"Ошибка: {e}")

@bot.message_handler(commands=['online'])
def tag_online(message):
    bot.reply_to(message, "⚡ Функция /online активна, но Telegram API не позволяет точно определить онлайн. Можно использовать /all 🙂")

bot.polling(non_stop=True)