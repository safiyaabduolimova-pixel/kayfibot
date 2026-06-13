from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

BOT_TOKEN = "8811495006:AAGSTwy2qhlEw7ar-hrPuaq9M20IWdFU7Jo"  
async def admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != 8811495006:
        return

    await update.message.reply_text(
        "🛠 ADMIN PANEL:\n\n"
        "/add code link - kino qo‘shish\n"
        "/del code - kino o‘chirish"
    )
CHANNELS = [
    {"name": "🎬 1-Kanal", "link": "https://t.me/+wjUyw6fsZMljYWIy", "id": -1003682399239},
    {"name": "🎬 2-Kanal", "link": "https://t.me/+_dN4PZbU6JlhNGZi", "id": -1003917279566},
    {"name": "🎬 3-Kanal", "link": "https://t.me/+zCtsotsXs51kNzhi", "id": -1003872504851},
    {"name": "🎬 4-Kanal", "link": "https://t.me/+9zINq1_GsZ1hNjky", "id": -1003881143182},
]

MOVIES = {
    "100": "🎬 Film 1: https://t.me/tarjimakinolarhd09/3",
    "101": "🎬 Film 2: https://t.me/tarjimakinolarhd09/5",
    "102": "🎬 Film 3: https://t.me/tarjimakinolarhd09/8",
}


async def check_subs(bot, user_id):
    not_joined = []
    for ch in CHANNELS:
        try:
            member = await bot.get_chat_member(ch["id"], user_id)
            if member.status not in ["member", "administrator", "creator"]:
                not_joined.append(ch)
        except Exception:
            not_joined.append(ch)
    return not_joined


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    not_joined = await check_subs(context.bot, user_id)

    if not_joined:
        buttons = [[InlineKeyboardButton(ch["name"], url=ch["link"])] for ch in CHANNELS]
        buttons.append([InlineKeyboardButton("🔄 Tekshirish", callback_data="check")])
        await update.message.reply_text(
            "❗ Botdan foydalanish uchun quyidagi kanallarga obuna bo'ling:",
            reply_markup=InlineKeyboardMarkup(buttons)
        )
        return

    await update.message.reply_text("✅ Siz barcha kanallarga obuna bo'lgansiz!\n\n🎬 Kino kodini kiriting:")


async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "check":
        user_id = query.from_user.id
        not_joined = await check_subs(context.bot, user_id)

        if not_joined:
            await query.answer("❌ Siz hali barcha kanallarga obuna bo'lmagansiz!", show_alert=True)
            return

        await query.message.edit_text("✅ Obuna tasdiqlandi!\n\n🎬 Kino kodini kiriting:")


async def get_movie(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    not_joined = await check_subs(context.bot, user_id)

    if not_joined:
        buttons = [[InlineKeyboardButton(ch["name"], url=ch["link"])] for ch in CHANNELS]
        buttons.append([InlineKeyboardButton("🔄 Tekshirish", callback_data="check")])
        await update.message.reply_text(
            "❗ Avval barcha kanallarga obuna bo'ling:",
            reply_markup=InlineKeyboardMarkup(buttons)
        )
        return

    code = update.message.text.strip()

    if code in MOVIES:
        await update.message.reply_text(MOVIES[code])
    else:
        await update.message.reply_text("❌ Bunday kodli kino topilmadi. Qaytadan urinib ko'ring.")


def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, get_movie))

    print("Bot ishladi...")
    app.run_polling()


if __name__ == "__main__":
    main()