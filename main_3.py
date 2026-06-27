
"""Работа с базой данных sqlalchemy"""

from typing import Annotated
from sqlalchemy import select
from fastapi import FastAPI,Depends
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


app = FastAPI()

engine = create_async_engine("sqlite+aiosqlite:///book.db")

new_session = async_sessionmaker(engine, expire_on_commit=False)  # ✅ исправлено

async def get_session():
    async with new_session() as session:  # ✅ исправлено
        yield session

SessionDep=Annotated[AsyncSession,Depends(get_session)]


class Base(DeclarativeBase):
    pass

class BookModel(Base):
    __tablename__ = "books"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    author: Mapped[str]

@app.post("/setup_database")
async def setup_database():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
    return {"ok": "таблица создана"}  # ✅ исправлено

class BookAddSchema(BaseModel):

    title: str
    author: str

class BookSchema(BookAddSchema):

     id:int


@app.post("/books",tags=["Добавления книги"],summary="работаем с базой данных")
async def add_book(data: BookAddSchema,session:SessionDep):
    new_book=BookModel(title=data.title,
                       author=data.author)
    session.add(new_book)  
    await session.commit() 
    return {"ok": "книга добавлена", "id": new_book.id}       




@app.get("/books", tags=["Получение книг"])
async def get_books(session: SessionDep):
    # 1. Выполняем запрос к базе данных
    result = await session.execute(select(BookModel))
    
    # 2. Получаем все книги из результата
    books = result.scalars().all()
    
    # 3. Возвращаем список книг
    return books


@app.delete("/book_del/{book_id}",tags=["Удаляем книгу"])
async def book_del(book_id: int,session:SessionDep):
    result = await session.execute(select(BookModel).filter_by(id=book_id))
    book=result.scalar()
    
    if not book:
        return {"error":"Книга не найдена"}
    await session.delete(book)
    await session.commit()
    return {"ok":f"Книга {book.title} удалена"}


@app.patch("/book_patch/{book_id}",tags=["Частичная замена в книге"])
async def book_patch(book_id:int,data: BookAddSchema, session:SessionDep):
    book=await session.get(BookModel,book_id)
    if not book:
        return {"error":"Книга не найдена"}

    if data.title is not None:
        book.title=data.title
    if data.author is not None:
        book.author=data.author

    await session.commit()
    return {"ok":"Книга частично обновленна"}


@app.put("/book_put/{book_id}",tags=["Полная замена книги"])
async def book_put(book_id: int, data:BookAddSchema,session:SessionDep):
    book=await session.get(BookModel,book_id)
    if not book:
        return {"error":"Книга не найдена"}
    else:
        book.title=data.title
        book.author=data.author
    await session.commit()
    return {"ok":"Книга полностью замешена"}