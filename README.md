# API Менеджер задач

FastAPI для управления задачами с помощью операций CRUD. Для хранения данных используется PostgreSQL, а для тестирования — Gauge.

## Зависимости
- Docker & Docker Compose
- Python 3.9+
- Gauge
- Gauge Python plugin

## Установка
1. Клонируйте репозиторий.
2. Создайте файл `.env` с предоставленным содержанием.
3. Скомпилируйте и запустите: `docker-compose up --build -d`.
4. Получите доступ к API по адресу http://localhost:8000 (/docs - для Swagger UI).
5. Запустите тесты: `gauge run specs/`.

## Фичи
- CRUD для задач (UUID, название, описание, статус).
- Постоянное хранилище с PostgreSQL.
- BDD-тесты с Gauge.
- PEP8.

## Примечания
- Статусы: «создано», «в работе, «завершено».
- Тесты очищаются самостоятельно.
- Для локальной разработки без Docker: `uvicorn main:app --reload`.

### .env (HARDCODED!!!)
```
DATABASE_URL=postgresql://user:password@db:5432/tasks_db
APP_URL=http://app:8000
POSTGRES_USER=user
POSTGRES_PASSWORD=password
POSTGRES_DB=tasks_db
```