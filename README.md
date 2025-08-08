# Mountain Pass API (FSTR)

REST API для учёта горных перевалов с системой модерации.

## 📌 Основные возможности

- Добавление новых перевалов
- Редактирование непромодерированных перевалов
- Просмотр всех перевалов пользователя
- Система статусов модерации (new, pending, accepted, rejected)

## 🚀 Быстрый старт

### Требования
- Python 3.8+
- PostgreSQL 12+
- Установленные переменные окружения (см. .env.example)

### Установка
```bash
git clone https://github.com/ваш-логин/fster_api.git
cd fster_api
python -m venv venv
source venv/bin/activate  
venv\Scripts\activate     

pip install -r requirements.txt
```

### Настройка БД
1. Создайте БД:
```bash
psql -U postgres -c "CREATE DATABASE pereval ENCODING 'UTF8'"
```

2. Примените миграции:
```bash
alembic upgrade head
```

### Запуск
```bash
uvicorn main:app --reload
```

## 📚 API Документация

### Эндпоинты

#### ➕ Добавить перевал
`POST /submitData/`
```json
{
  "beauty_title": "пер.",
  "title": "Пхия",
  "user": {
    "email": "user@example.com",
    "fam": "Иванов",
    "name": "Иван",
    "phone": "+79001234567"
  },
  "coords": {
    "latitude": "45.3842",
    "longitude": "7.1525",
    "height": "1200"
  }
}
```

#### ✏️ Редактировать перевал (только со статусом "new")
`PATCH /submitData/{id}`
```json
{
  "beauty_title": "новый заголовок",
  "coords": {
    "height": "1250"
  }
}
```

#### 👀 Получить данные перевала
`GET /submitData/{id}`

#### 📋 Список перевалов пользователя
`GET /submitData/?user__email=user@example.com`

## 🛠 Технологии
- Python 3.8
- FastAPI
- SQLAlchemy
- PostgreSQL
- Alembic (миграции)

## 🌐 Swagger UI
Доступен по адресу: `http://localhost:8000/docs`

## 🧪 Запуск тестов
```bash
pytest tests/
```