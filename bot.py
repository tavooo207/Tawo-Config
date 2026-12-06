import telebot

bot = telebot.TeleBot("9128829861:AAHB3Jo1wg4UDXdnnLLw3JzRUmfyr6vKPdg")

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "سلام دوست من به ربات TAWO خوش اومدی اینجا قراره با خرید کانفیگ هام اینترنتت رو ازاد کنم تا دیگه موقع کارت کلافگی نکشی❤️")

bot.infinity_polling()
