import telebot
from telebot.types import ReplyKeyboardMarkup

TOKEN = "8946232785:AAHxuzb_4w1CkUECXxFTWdWZudffEaiLP7Y"
bot = telebot.TeleBot(TOKEN)

# لما المستخدم يكتب start
@bot.message_handler(commands=['start'])
def start(message):
    kb = ReplyKeyboardMarkup(resize_keyboard=True)

    kb.row("🎬 فيلم 1", "🎬 فيلم 2")
    kb.row("🎬 فيلم 3", "🎬 فيلم 4")

    bot.send_message(message.chat.id, "اختار فيلم 👇", reply_markup=kb)

# التعامل مع الاختيار
@bot.message_handler(func=lambda message: True)
def handle(message):

    text = message.text

    if text == "🎬 فيلم 1":
        bot.send_message(message.chat.id, "بتشغل فيلم 1 🎥")

    elif text == "🎬 فيلم 2":
        bot.send_message(message.chat.id, "بتشغل فيلم 2 🎥")

    elif text == "🎬 فيلم 3":
        bot.send_message(message.chat.id, "بتشغل فيلم 3 🎥")

    elif text == "🎬 فيلم 4":
        bot.send_message(message.chat.id, "بتشغل فيلم 4 🎥")

    else:
        bot.send_message(message.chat.id, "اختار من الأزرار 👆")

bot.infinity_polling()