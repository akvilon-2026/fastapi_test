"""" удаление создоние и запросы"""

from fastapi import FastAPI,HTTPException
import uvicorn
from pydantic import BaseModel

# СОЗДАЁМ ЭКЗЕМПЛЯР ПРИЛОЖЕНИЯ ОДИН РАЗ
app = FastAPI()

# НАШИ ДАННЫЕ (список книг)
books = [
    {"id": 1, "title": "Книга 1", "author": "Автор 1"},
    {"id": 2, "title": "Книга 2", "author": "Автор 2"}
]

# МАРШРУТ ДЛЯ ПОЛУЧЕНИЯ ВСЕХ КНИГ
@app.get("/books", tags=["Книги"],summary="Получить все книги")  # tags должен быть списком!
async def get_all_books():
    return books

# МАРШРУТ ДЛЯ ПОЛУЧЕНИЯ КНИГИ ПО ID
@app.get("/books/{book_id}", tags=["Книги"],summary="поиск книги по id")
async def get_book_by_id(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    # Если книга не найдена
    raise HTTPException(status_code=404,detail=f"Книга с ID {book_id} не найдена")

class NewBook(BaseModel):
    tittle:str
    author:str

@app.post("/books",tags={"Добавление книги"})
async def create_book(new_book:NewBook):
    books.append({
        "id":len(books)+1,
        "title:":new_book.tittle,
        "author":new_book.author
    })
    return "книга добавлена"

@app.delete("/book/{book_id}",tags=["удаление книги"])
async def book_delete(book_id:int):
    for index,book in enumerate(books):
       if book["id"]==book_id:
           books.pop(index)
           return "Книга удалена"

    raise HTTPException(status_code=404,detail= "кнрига не сушествует")





# ЗАПУСК
if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)







