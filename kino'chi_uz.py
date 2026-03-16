import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# 🔹 Tokenni bu yerga qo'ying
TOKEN = "8246306807:AAG2URcT6LvbPmM0Bgqst10ylI98CXen5Es"
bot = telebot.TeleBot(TOKEN)

# 🔹 Obuna bo‘lish kerak bo‘lgan kanallar
channels = ["@LootXpubgm", "@kinochi_uz_no1"]

# 🔹 Kino kodlari va kanal post ID
movies = {
    "101": 4,
    "102": 9,
    "103": 11,
    "104": 12,
    "105": 13,
    "106": 15,
    "107": 16,
    "108": 17,
    "109": 18,
    "110": 20,
    "111": 21,
    "112": 22,
    "113": 23,
    "114": 24,
    "115": 25,
    "116": 26,
    "117": 27,
    "118": 28,
    "119": 29,
    "120": 30,
    "121": 31,
    "122": 32,
    "123": 33,
    "124": 34,
    "125": 35,
    "126": 36,
    "127": 37,
    "128": 38,
    "129": 39,
    "130": 40,
    "131": 41,
    "132": 42,
    "133": 43,
    "134": 44,
    "135": 45,
    "136": 46,
    "137": 47,
    "138": 48,
    "139": 49,
    "140": 52,
    "141": 53,
    "142": 54,
    "143": 55,
    "144": 156,
    "145": 158,
    "146": 160,
    "147": 162,
    "148": 164,
    "149": 166,
    "150": 168,
    "151": 170,
    "152": 172,
    "153": 174,
    "154": 176,
    "155": 178,
    "156": 180,
    "157": 182,
    "158": 184,
    "159": 186,
    "160": 188,
    "161": 190,
    "162": 192,
    "163": 194,
    "164": 196,
    "165": 198,
    "166": 200,
    "167": 202,
    "168": 204,
    "169": 206,
    "170": 208,
    "171": 210,
    "172": 212,
    "173": 214,
    "174": 216,
    "175": 219,
    "176": 221,
    "177": 223,
    "178": 225,
    "179": 227,
    "180": 229,
    "181": 231,
    "182": 233,
    "183": 235,
    "184": 237,
    "185": 239,
    "186": 241,
    "187": 243,
    "188": 245,
    "189": 247,
    "190": 249,
    "191": 251,
    "192": 253,
    "193": 255,
    "194": 256,
    "195": 257,
    "196": 258,
    "197": 259,
    "198": 260,
    "199": 264,
    "200": 265,
    "201": 266,
    "202": 267,
    "203": 268
}

# 🔹 Obuna tekshirish
def check_sub(user_id):
    for channel in channels:
        try:
            status = bot.get_chat_member(channel, user_id).status
            if status not in ["member", "administrator", "creator"]:
                return False
        except:
            return False
    return True

# 🔹 /start buyrug‘i
@bot.message_handler(commands=['start'])
def start(message):
    if check_sub(message.from_user.id):
        bot.send_message(message.chat.id, "🎬 Kino kodini yuboring")
    else:
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton("📢 Kanal 1", url="https://t.me/LootXpubgm"))
        markup.add(InlineKeyboardButton("📢 Kanal 2", url="https://t.me/kinochi_uz_no1"))
        markup.add(InlineKeyboardButton("✅ Tekshirish", callback_data="check"))
        bot.send_message(
            message.chat.id,
            "❗️ Botdan foydalanish uchun kanallarga obuna bo‘ling",
            reply_markup=markup
        )

# 🔹 Tekshirish tugmasi
@bot.callback_query_handler(func=lambda call: call.data == "check")
def check(call):
    if check_sub(call.from_user.id):
        bot.send_message(
            call.message.chat.id,
            "✅ Obuna tasdiqlandi\n\n🎬 Kino kodini yuboring"
        )
    else:
        bot.answer_callback_query(
            call.id,
            "❌ Siz hali obuna bo‘lmagansiz",
            show_alert=True
        )

# 🔹 Kino kodi yozilganda
@bot.message_handler(func=lambda message: True)
def movie(message):
    if not check_sub(message.from_user.id):
        bot.send_message(
            message.chat.id,
            "❗️ Avval kanallarga obuna bo‘ling /start"
        )
        return

    code = message.text.strip()  # bo'sh joylarni olib tashlaymiz

    if code in movies:
        bot.copy_message(
            chat_id=message.chat.id,
            from_chat_id="@kinochi_uz_no1",  # real kanal username
            message_id=movies[code]
        )
    else:
        bot.send_message(
            message.chat.id,
            "❌ Bunday kino kodi topilmadi"
        )

# 🔹 Botni ishga tushirish
bot.infinity_polling()
