import time
import asyncio
from fastapi import FastAPI,BackgroundTasks

app = FastAPI()

def sync_task():
    time.sleep(3)
    print("Отправлена посылка")
    return "Синхронная задача"

async def async_task():
    await asyncio.sleep(3)
    print("сделано в стороннем")
    return "Асинхронная задача"

@app.post("/sync")
async def sync_route():
    # ВЫЗЫВАЕМ СИНХРОННУЮ ФУНКЦИЮ
    result = sync_task()  # <-- Здесь будет задержка 3 секунды!
    return {"ok": True, "result": result}

@app.post("/async")
async def async_route():
    # ВЫЗЫВАЕМ АСИНХРОННУЮ ФУНКЦИЮ
    result = await async_task()  # <-- Здесь тоже задержка 3 секунды!
    return {"ok": True, "result": result}