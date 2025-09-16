import os
import asyncio
from telegram import Bot
from apscheduler.schedulers.asyncio import AsyncIOScheduler

# ✅ Фикс таймзоны для Termux (где нет tzdata)
os.environ["TZ"] = "Europe/Kyiv"

# 🔑 Данные твоего бота
TOKEN = "8268984813:AAHoa7vvkAqFDf7fDd74lBest0ChoF7dv24"
CHAT_ID = "-2951069650"

# 📝 Текст напоминания
REMINDER_TEXT = """🤖 Бот продаж @LTOP010_BOT
👤 Оператор @LTOP1 
❗ Первые в ЛС пишут только мошенники от лица шопа, мы первые не пишем ❗
Все продажи только через БОТ ❗"""

bot = Bot(token=TOKEN)

async def send_reminder():
    try:
        await bot.send_message(chat_id=CHAT_ID, text=REMINDER_TEXT)
        print("✅ Напоминание отправлено")
    except Exception as e:
        print(f"⚠ Ошибка при отправке: {e}")

async def main():
    scheduler = AsyncIOScheduler()
    scheduler.add_job(send_reminder, "interval", hours=1)  # каждые 1 час
    scheduler.start()

    # сразу отправляем при старте
    await send_reminder()

    # держим процесс активным
    await asyncio.Event().wait()

if __name__ == "__main__":
    asyncio.run(main())
