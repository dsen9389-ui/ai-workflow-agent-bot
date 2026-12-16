import asyncio
import logging
import os
import aiosqlite
from aiogram import Bot, Dispatcher, F, Router
from aiogram.filters import Command
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(level=logging.INFO)
router = Router()
DB_PATH = "bot.db"

async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            username TEXT,
            requests_count INTEGER DEFAULT 0
        )""")
        await db.commit()

main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Quick Start"), KeyboardButton(text="Dashboard")],
        [KeyboardButton(text="Settings")]
    ],
    resize_keyboard=True
)

@router.message(Command("start"))
async def cmd_start(message: Message):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "INSERT OR IGNORE INTO users (user_id, username) VALUES (?, ?)",
            (message.from_user.id, message.from_user.username or "unknown")
        )
        await db.commit()
    
    await message.answer(
        "Welcome to AI Workflow Agent Bot! Choose an option below to get started.",
        reply_markup=main_keyboard
    )

@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        "Use /start to open the main menu. This bot integrates language models to automate your daily workflows and group chats."
    )

@router.message(Command("status"))
async def cmd_status(message: Message):
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute("SELECT COUNT(*) FROM users") as cursor:
            row = await cursor.fetchone()
            total_users = row[0] if row else 0
    await message.answer(f"System Status: Online. Total registered users: {total_users}")

@router.message(F.text == "Quick Start")
async def handle_quick_start(message: Message):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "UPDATE users SET requests_count = requests_count + 1 WHERE user_id = ?",
            (message.from_user.id,)
        )
        await db.commit()
    await message.answer("Feature activated! Here is your requested information... AI agent plugins are ready.")

@router.message(F.text == "Dashboard")
async def handle_dashboard(message: Message):
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute("SELECT requests_count FROM users WHERE user_id = ?", (message.from_user.id,)) as cursor:
            row = await cursor.fetchone()
            count = row[0] if row else 0

if __name__ == '__main__':
    asyncio.run(main())
