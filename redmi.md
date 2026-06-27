
# Создаём папку для проекта и заходим в неё
mkdir my_fastapi_project
cd my_fastapi_project

# Создаём виртуальное окружение
python -m venv venv

# Активируем его:
# Для Windows:
venv\Scripts\activate
# Для Mac/Linux:
source venv/bin/activate

Установите FastAPI вместе со всеми необходимыми зависимостями (включая сервер Uvicorn):
pip install "fastapi[standard]"

создаеи файл
new-Item main.py 

запускаем сервер способы
fastapi dev main.py
uvicorn main:app --reload

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True) 

python main:app запуск того что выше

pip show pydantic проверка версии 

при работе с базой даных устанавливаем 
pip install aiosqlite  для ассинхроной работы
pip install sqlalchemy база данных
pip install greenlet  

работа с базой данных
Представьте, что база данных - это библиотека, а вы - библиотекарь:

select(BookModel) - вы говорите: "Хочу посмотреть все книги"

await session.execute(...) - вы идёте и ищете книги на полках

.scalars().all() - вы собираете все книги в стопку

return books - вы показываете стопку читателю

Всё просто! 😊

GET – получить
POST – создать
PUT – полностью заменить
PATCH – частично изменить
DELETE – удалить

Внедрение зависимостей (Dependency Injection) 

class AsyncSession:
    # Основные методы (все с await)
    async def execute(self, statement): ...    # Выполнить запрос
    async def commit(self): ...                # Сохранить изменения
    async def rollback(self): ...              # Отменить изменения
    async def close(self): ...                 # Закрыть сессию
    async def refresh(self, obj): ...          # Обновить объект
    async def delete(self, obj): ...           # Удалить объект
    def add(self, obj): ...                    # Добавить объект (без await!)
    async def get(self, entity, ident): ...    # Найти по ID

работа с авторизацией
pip install authx 

Посмотрите все Python файлы в папке
dir *.py

загрузка на тест
pip install pytest pytrst-asyncio
 pip install httpx

Команда	Что делает
pytest tests/test_api.py -v	Подробный вывод
pytest tests/test_api.py -s	Показывает print() из тестов
pytest tests/test_api.py -v -k "test_get_books"	Запустить конкретный тест по имени
pytest --maxfail=1	Остановиться после первой ошибки
pytest -x	Остановиться после первого падения теста



рвбота с докерам
Перейдите на сайт: https://www.docker.com/products/docker-desktop/
проверка установленой версии
wsl --version
обновление после установки если надо
wsl.exe --update


pip freeze > requirements.txt    
cmd
ren Docerfile Dockerfile    замена одного названия папки на другой

powershell

Rename-Item -Path "Docerfile" -NewName "Dockerfile"

проверка версии пайтон что стоит

python --version       

docker build -t my_first_image . запуск докера даем название


# Остановить контейнер
docker stop my_app_container

# Удалить контейнер
docker rm my_app_container

# Удалить образ
docker rmi my_first_image

# Зайти внутрь контейнера (для отладки)
docker exec -it my_app_container bash

# Посмотреть логи в реальном времени
docker logs -f my_app_container


 САМЫЕ ЧАСТЫЕ КОМАНДЫ (шпаргалка)
powershell
# 1️⃣ Базовые
docker build -t my_app .          # Собрать образ
docker run -d -p 8000:8000 my_app # Запустить контейнер
docker ps                          # Посмотреть запущенные
docker ps -a                       # Посмотреть ВСЕ контейнеры (включая остановленные)
docker stop my_container           # Остановить
docker start my_container          # Запустить
docker rm my_container             # Удалить контейнер
docker rmi my_image                # Удалить образ

# 2️⃣ Отладка
docker logs my_container           # Посмотреть логи
docker logs -f my_container        # Логи в реальном времени
docker exec -it my_container bash  # Зайти внутрь контейнера
docker inspect my_container        # Вся информация о контейнере

# 3️⃣ Очистка
docker system prune                # Удалить все неиспользуемые контейнеры, образы, сети
docker system prune -a             # Жесткая очистка (удалит ВСЕ неиспользуемые)

docker image ls   проверяем что образ создался
docker run -d -p 8000:8000 --name my_app_container my_first_image запускаем его

Объяснение:

docker run - запустить контейнер
-d - в фоновом режиме (detached)
-p 8000:8000 - пробросить порт (локальный:контейнерный)
--name my_app_container - дать имя контейнеру
my_first_image - из какого образа запускать


# Список запущенных контейнеров
docker ps

Если нужно изменить код:
powershell
# 1. Остановить и удалить старый контейнер
docker stop my_app_container
docker rm my_app_container

# 2. Пересобрать образ с новым кодом
docker build -t my_first_image .

# 3. Запустить новый контейнер
docker run -d -p 8000:8000 --name my_app_container my_first_image



