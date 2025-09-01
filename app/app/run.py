import os
import asyncio
import time
import httpx

TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
CHAT_ID        = os.getenv("TELEGRAM_CHAT_ID", "")  # число: ваш chat_id

assert TELEGRAM_TOKEN, "TELEGRAM_BOT_TOKEN is required"

API_SEND = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"

async def tg_send(text: str):
    if not CHAT_ID:
        print("⚠️ TELEGRAM_CHAT_ID не задан. Получи chat_id и добавь в переменные окружения.")
        return
    async with httpx.AsyncClient(timeout=15) as cli:
        r = await cli.post(API_SEND, data={"chat_id": CHAT_ID, "text": text, "disable_web_page_preview": True})
        r.raise_for_status()

async def health_ping():
    # отправим «бот запущен» при старте
    await tg_send("✅ Бот запущен на Render. Готов к работе.")

async def main_loop():
    # Простой бесконечный цикл с паузой — место, куда добавим правила S1/S2
    await health_ping()
    while True:
        # TODO: сюда подключим Coinalyze/Binance и фильтры сигналов
        # Пока просто «пульс», чтобы видеть, что воркер жив
        await tg_send("⏱ Пульс: воркер в онлайне (тестовое сообщение).")
        await asyncio.sleep(60)  # период 60 сек

if __name__ == "__main__":
    asyncio.run(main_loop())
