# Product Parser API

Это проект на **FastAPI**, который позволяет парсить товары по запросу и сохранять их в **PostgreSQL** с возможностью обновления существующих записей.

Проект поддерживает следующие функции:
- Парсинг товаров по ключевому слову.  
- Сохранение товаров в базу данных PostgreSQL.  
- Автоматическое обновление товара, если он уже существует.  
- Эндпоинт для запроса поиска: `/parse/?search=<query>`.

## Технологии
- **Python 3.10+**  
- **FastAPI** — веб-фреймворк  
- **SQLAlchemy** — ORM для работы с PostgreSQL  
- **PostgreSQL** — база данных  
- **Uvicorn** — ASGI сервер  

## Структура проекта
project/
│
├─ main.py # Точка входа FastAPI
├─ save_to_db.py # Сохранение и обновление товаров в базе
├─ parser.py # Логика парсинга товаров
├─ models.py # Модели SQLAlchemy
├─ db.py # Настройки подключения к PostgreSQL
└─ requirements.txt # Зависимости проекта


## Установка и запуск

1. Клонировать репозиторий:
```bash
git clone <your-repo-url>
cd project

2 Создать виртуальное окружение и активировать его:
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

3 Установить зависимости:
pip install -r requirements.txt

4 Настроить подключение к PostgreSQL в db.py:
DATABASE_URL = "postgresql://user:password@localhost:5432/dbname"

5 uvicorn main:app --reload

"# Product-Parser-API" 
