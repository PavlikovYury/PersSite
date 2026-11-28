# Персональный сайт на FastAPI + PostgreSQL

Трёхстраничный персональный сайт с использованием FastAPI, PostgreSQL и Jinja2 шаблонов.

## Страницы

1. **Главная** (`/`) — информация о разработчике, навыки, статистика
2. **Проекты** (`/projects`) — портфолио с описанием проектов и технологиями
3. **Контакты** (`/contact`) — контактная информация и форма обратной связи

## Технологии

- **Backend:** FastAPI (Python 3.10+)
- **Database:** PostgreSQL + SQLAlchemy (async)
- **Templates:** Jinja2
- **Styling:** CSS3 (адаптивный дизайн, тёмная тема)

## Структура проекта

```
.
├── main.py              # FastAPI приложение
├── config.py            # Конфигурация
├── database.py          # Подключение к БД
├── models.py            # Модели SQLAlchemy
├── requirements.txt     # Зависимости
├── templates/
│   ├── base.html        # Базовый шаблон
│   ├── index.html       # Главная страница
│   ├── projects.html    # Страница проектов
│   └── contact.html     # Страница контактов
└── static/
    └── css/
        └── style.css    # Стили
```

## Установка и запуск

### 1. Создайте базу данных PostgreSQL

```sql
CREATE DATABASE personal_site;
```

### 2. Установите зависимости

```bash
pip install -r requirements.txt
```

### 3. Настройте подключение к БД

Создайте файл `.env` или установите переменную окружения:

```bash
export DATABASE_URL="postgresql+asyncpg://user:password@localhost:5432/personal_site"
```

Или создайте файл `.env`:

```
DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/personal_site
```

### 4. Запустите приложение

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 5. Откройте в браузере

```
http://localhost:8000
```

## API

Приложение также предоставляет REST API:

- `GET /api/projects` — список всех опубликованных проектов

## База данных

При первом запуске автоматически создаются таблицы и заполняются демо-данными:

- **profile_info** — информация о профиле
- **projects** — проекты портфолио
- **contact_messages** — сообщения из контактной формы

## Docker (опционально)

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Запуск с docker-compose:

```yaml
version: '3.8'
services:
  web:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql+asyncpg://postgres:postgres@db:5432/personal_site
    depends_on:
      - db

  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=personal_site
      - POSTGRES_USER=postgres
      - POSTGRES_PASSWORD=postgres
    volumes:
      - pgdata:/var/lib/postgresql/data
    ports:
      - "5432:5432"

volumes:
  pgdata:
```
