from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, MessageHandler, CallbackQueryHandler, filters, ContextTypes
import os

TOKEN = 8565136797:AAHoCKQ0d4DCuh5g5rrXQZxdv6sCpBx4pms
ADMIN_ID = 375779454

user_map = {}

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message:
        return

    uid = update.message.from_user.id
    msg = update.message

    await msg.reply_text("👀 Отправлено")

    kb = InlineKeyboardMarkup([
        [InlineKeyboardButton("💬 Ответить", callback_data=f"r_{uid}")]
    ])

    if msg.text:
        sent = await context.bot.send_message(ADMIN_ID, f"📩 {msg.text}", reply_markup=kb)
    elif msg.photo:
        sent = await context.bot.send_photo(ADMIN_ID, msg.photo[-1].file_id, caption="📩 Фото", reply_markup=kb)
    elif msg.video:
        sent = await context.bot.send_video(ADMIN_ID, msg.video.file_id, caption="📩 Видео", reply_markup=kb)
    elif msg.voice:
        sent = await context.bot.send_voice(ADMIN_ID, msg.voice.file_id, caption="📩 Голос", reply_markup=kb)

async def btn(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    context.user_data["uid"] = int(q.data.split("_")[1])
    await q.message.reply_text("✍️ Напиши ответ:")

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if "uid" not in context.user_data:
        return

    uid = context.user_data["uid"]
    msg = update.message

    if msg.text:
        await context.bot.send_message(uid, msg.text)
    elif msg.photo:
        await context.bot.send_photo(uid, msg.photo[-1].file_id)
    elif msg.video:
        await context.bot.send_video(uid, msg.video.file_id)
    elif msg.voice:
        await context.bot.send_voice(uid, msg.voice.file_id)

    await msg.reply_text("✅ Отправлено")
    del context.user_data["uid"]

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(MessageHandler(filters.ALL & (~filters.COMMAND), handle))
app.add_handler(CallbackQueryHandler(btn))
app.add_handler(MessageHandler(filters.ALL & (~filters.COMMAND), reply))

app.run_polling()
