import telebot
from telebot import types

# Не забудь вставить НОВЫЙ токен от второго бота
TOKEN = '8611273363:AAEhq-_HEg5ZlttUC79mufMWngGyqat-LLM'
bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("📝 Создать форму")
    bot.send_message(message.chat.id, "Бот-генератор форм запущен.", reply_markup=markup)


@bot.message_handler(func=lambda m: m.text == "📝 Создать форму")
def ask_cmd(message):
    markup = types.ReplyKeyboardMarkup(one_time_keyboard=True, resize_keyboard=True)
    # Добавил все команды по твоему списку
    markup.add("/permban", "/sban", "/spermban", "/bot", "/ban", "/cheat")
    msg = bot.send_message(message.chat.id, "Выберите команду:", reply_markup=markup)
    bot.register_next_step_handler(msg, ask_nicks)


def ask_nicks(message):
    cmd = message.text
    msg = bot.send_message(message.chat.id, "Введите ники (через пробел или с новой строки):")
    bot.register_next_step_handler(msg, ask_reason, cmd)


def ask_reason(message, cmd):
    nicks = message.text.split()
    msg = bot.send_message(message.chat.id, "Введите причину:")
    bot.register_next_step_handler(msg, send_forms, cmd, nicks)


def send_forms(message, cmd, nicks):
    reason = message.text
    count = len(nicks)

    # Формируем список строк
    result = "\n\n".join([f"`{cmd} {n} {reason}`" for n in nicks])

    # Выводим количество игроков сверху
    response = (
        f"📊 **Всего игроков в списке:** `{count}`\n\n"
        f"✅ **Ваш список готов (нажми на форму, чтобы скопировать):**\n\n"
        f"{result}"
    )

    bot.send_message(message.chat.id, response, parse_mode='Markdown')


if __name__ == '__main__':
    print("Бот-генератор запущен!")
    bot.infinity_polling()