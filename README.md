# CarouselAI 🎠

MVP-приложение для генерации Instagram-каруселей с помощью ИИ.

## Стек

| Слой | Технологии |
|------|-----------|
| Backend | Python, FastAPI, SQLAlchemy, Alembic |
| Frontend | Nuxt 3 (Vue 3) |
| База данных | PostgreSQL |
| Хранилище файлов | MinIO (S3-совместимое) |
| LLM | Groq API — Llama 3.3 70B (бесплатный тир) |
| Экспорт | Pillow (PNG 1080×1350) |
| Инфраструктура | Docker Compose |

## Функционал

- Создание карусели из текста, описания видео или ссылок
- Генерация слайдов через LLM (асинхронно с поллингом)
- Визуальный редактор слайдов (заголовок, текст, CTA)
- Настройка дизайна: шаблон, цвет фона, фото фона, затемнение, отступы, выравнивание, шапка/подвал
- Экспорт карусели в ZIP-архив с PNG-слайдами
- Поддержка языков: RU, EN, FR

## Быстрый старт

### 1. Клонируй репозиторий

```bash
git clone https://github.com/Realmirbek/carousel-app.git
cd carousel-app
```

### 2. Настрой переменные окружения

```bash
cp backend/.env.example backend/.env
```

Открой `backend/.env` и вставь свой Groq API ключ:
```
GROQ_API_KEY=your_key_here
```

Получить бесплатный ключ: https://console.groq.com

### 3. Запусти через Docker Compose

```bash
docker-compose up --build -d
```

### 4. Создай таблицы в БД (только первый раз)

```bash
docker exec -it carousel-app-backend-1 bash
alembic revision --autogenerate -m "initial"
alembic upgrade head
exit
```

### 5. Сделай MinIO bucket публичным (только первый раз)

```bash
docker exec carousel-app-minio-1 mc alias set local http://localhost:9000 minioadmin minioadmin
docker exec carousel-app-minio-1 mc anonymous set public local/carousel-files
```

### 6. Запусти фронтенд

```bash
cd frontend
npm install
npm run dev
```

Открой http://localhost:3000 🚀

## API

Документация доступна по адресу: http://localhost:8000/docs

Основные эндпоинты:

```
GET    /carousels              — список каруселей
POST   /carousels              — создать карусель
GET    /carousels/{id}         — получить карусель
PATCH  /carousels/{id}         — обновить карусель
PATCH  /carousels/{id}/design  — обновить дизайн
DELETE /carousels/{id}         — удалить карусель
GET    /carousels/{id}/slides  — слайды карусели
PATCH  /carousels/{id}/slides/{slide_id} — обновить слайд
POST   /generations            — запустить генерацию
GET    /generations/{id}       — статус генерации
POST   /exports                — запустить экспорт
GET    /exports/{id}           — статус экспорта
POST   /assets/upload          — загрузить файл
GET    /health                 — проверка сервиса
```

## Архитектура

```
carousel-app/
├── docker-compose.yml
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── models/       # SQLAlchemy модели
│   │   ├── schemas/      # Pydantic схемы
│   │   ├── routers/      # FastAPI роутеры
│   │   └── services/     # LLM, экспорт, хранилище
│   └── alembic/          # Миграции БД
└── frontend/
    └── app/
        ├── pages/        # index, create, editor/[id]
        └── composables/  # useApi
```

## Известные ограничения

- Источники `video` и `links` принимают текстовое описание. Автоматическая транскрипция видео и парсинг ссылок не реализованы.
- Экспорт использует Pillow — базовый рендеринг без кастомных шрифтов.
- Аутентификация пользователей не реализована.
- Обновление статуса генерации через поллинг каждые 3 секунды (без WebSocket).

## Локальные сервисы

| Сервис | URL |
|--------|-----|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:8000 |
| API Docs | http://localhost:8000/docs |
| MinIO Console | http://localhost:9001 |