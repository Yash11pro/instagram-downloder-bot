from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
import instaloader
import os

TOKEN = "8578342056:AAECsErxc-KYKw2stdadfmyAp8vQVpTZias"

L = instaloader.Instaloader(
    download_videos=True,
    download_video_thumbnails=False,
    download_geotags=False,
    download_comments=False,
    save_metadata=False,
    post_metadata_txt_pattern=""
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📥 Instagram Profile Downloader Bot\n\n"
        "👉 Instagram profile link पाठव."
    )

async def handle_link(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if "instagram.com" not in text:
        await update.message.reply_text("❌ Valid Instagram profile link पाठव.")
        return

    username = text.rstrip("/").split("/")[-1]
    await update.message.reply_text(f"⏳ Download सुरू आहे: {username}")

    try:
        profile = instaloader.Profile.from_username(L.context, username)

        count = 0
        for post in profile.get_posts():
            L.download
