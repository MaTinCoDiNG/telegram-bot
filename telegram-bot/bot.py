import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("TOKEN")

bot = telebot.TeleBot(TOKEN)

CHANNELS = ["@channel1", "@channel2"]

@bot.message_handler(commands=['start'])
def start(message):

    markup = InlineKeyboardMarkup()

    markup.add(
        InlineKeyboardButton(
            "کانال اول",
            url="https://t.me/HyperVPNNet"
        )
    )

    markup.add(
        InlineKeyboardButton(
            "کانال دوم",
            url="https://t.me/ChannelMatinJahan"
        )
    )

    markup.add(
        InlineKeyboardButton(
            "عضو شدم ✅",
            callback_data="check"
        )
    )

    bot.send_message(
        message.chat.id,
        "برای دریافت کانفیگ عضو کانال‌ها شوید",
        reply_markup=markup
    )

@bot.callback_query_handler(func=lambda call: call.data == "check")
def check(call):

    user_id = call.from_user.id

    joined = True

    for channel in CHANNELS:

        member = bot.get_chat_member(channel, user_id)

        if member.status == "left":
            joined = False

    if joined:

        bot.send_message(
            call.message.chat.id,
            "✅ کانفیگ:\n\nTEST-CONFIG"
        )

    else:

        bot.send_message(
            call.message.chat.id,
            "❌ اول عضو کانال‌ها شو"
        )

bot.infinity_polling()