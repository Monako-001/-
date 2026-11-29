import os
import asyncio
from datetime import datetime
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

TOKEN = os.getenv("BOT_TOKEN")

# ТУТ ТВОИ СОБЫТИЯ (можешь менять даты как хочешь)
EVENTS = {
    "новый год": datetime(2026, 1, 1, 0, 0),
    "лето": datetime(2026, 6, 1, 0, 0),
}

bot = Bot(token=TOKEN)
dp = Dispatcher()

def format_delta(delta):
    total = int(delta.total_seconds())
    if total <= 0:
        return "🎉 Уже наступило!"
    
    days = total // 86400
    hours = (total % 86400) // 3600
    minutes = (total % 3600) // 60
    seconds = total % 60
    
    return f"{days} дн. {hours} ч. {minutes} мин. {seconds} сек."

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("Привет! Напиши /all чтобы запустить живой таймер.")

@dp.message(Command("all"))
async def live_timer(message: types.Message):
    # Отправляем первое сообщение (заглушку)
    msg = await message.answer("⏳ Запускаю таймер...")
    
    # Бесконечный цикл обновления
    while True:
        now = datetime.now()
        lines = ["⏳ Живой таймер:"]
        
        all_finished = True  # Проверяем, не прошли ли все события
        
        for name, dt in EVENTS.items():
            delta = dt - now
            if delta.total_seconds() > 0:
                all_finished = False
            lines.append(f"• {name.capitalize()}: {format_delta(delta)}")
        
        text = "\n".join(lines)
        
        try:
            # Редактируем сообщение
            await msg.edit_text(text)
        except Exception:
            # Если сообщение не изменилось (например, бот перезапустился) - игнорируем ошибку
            pass
        
        # Если все события прошли, останавливаем таймер
        if all_finished:
            break
            
        # Ждем 1 секунду перед следующим обновлением
        await asyncio.sleep(1)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
