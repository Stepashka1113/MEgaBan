import telebot # библиотека telebot
from config import token # импорт токена
from aiogram import Bot, Dispatcher, types, F
from aiogram.types import Message
from aiogram.filters import Command
import asyncio
import re


bot = telebot.TeleBot('8393825184:AAGeDHgluK1iZUTsaM5YKimNHvfKMiZ8AUg') 
dp = Dispatcher()
@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Привет! Я бот для управления чатом.")




@bot.message_handler 
async def ban_links(message: Message):
    
    url_pattern = re.compile('https://github\.com/Stepashka1113/S1gma-ban/blob/main/main\.py')
    
    if message.text and url_pattern.search(message.text):
        try:
           
            await message.chat.ban(user_id=message.from_user.id)
            
            await message.delete()
            
            await message.answer(f"Пользователь @{message.from_user.username} забанен за отправку ссылки")
        except Exception as e:
            print(f"Ошибка при бане: {e}")


@bot.message_handler(commands=['ban'])
def ban_user(message):
    if message.reply_to_message: 
        chat_id = message.chat.id 
        user_id = message.reply_to_message.from_user.id
        user_status = bot.get_chat_member(chat_id, user_id).status 
        if user_status == 'administrator' or user_status == 'creator':
            bot.reply_to(message, "Невозможно забанить администратора.")
        else:
            bot.ban_chat_member(chat_id, user_id) # пользователь с user_id будет забанен в чате с chat_id
            bot.reply_to(message, f"Пользователь @{message.reply_to_message.from_user.username} был забанен.")
    else:
        bot.reply_to(message, "Эта команда должна быть использована в ответ на сообщение пользователя, которого вы хотите забанить.")

bot.infinity_polling(none_stop=True)
