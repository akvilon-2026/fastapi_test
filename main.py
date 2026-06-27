
"""Введение"""

from fastapi import FastAPI
import uvicorn  # uvicorn импортируется отдельно

app = FastAPI()

@app.get("/", summary="Заменяем root", tags=["Главная страница"])
async def root():
    return {"message": "Первый вызов"}

@app.get("/hello/{name}")  # Убрали лишний пробел
async def say_hello(name: str):  # Исправили название функции
    return {"message": f"Привет, {name}!"}  # Исправили massage → message

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)  # reload=True для автоматической перезагрузки