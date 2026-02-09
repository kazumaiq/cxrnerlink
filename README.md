# CXRNER LINK

CXRNER LINK — сервис для генерации ссылок на музыкальные релизы: Telegram‑бот + backend API + React‑фронтенд.

## Структура
- `backend/` — FastAPI API (модульная архитектура, БД, кеш, rate limit)
- `bot/` — Telegram‑бот (aiogram 3)
- `web/` — React (Vite) UI: панель генерации + страница релиза
- `api/` — Vercel serverless функции (прокси к backend API)

## Локальный запуск
1. Установите Python 3.10+ и Node.js 18+.
2. Установите зависимости Python:
   - `pip install -r requirements.txt`
3. Создайте `.env` (см. блок «Переменные окружения»).
4. Запустите backend:
   - `uvicorn backend.app:app --reload`
5. Запустите бота:
   - `python -m bot.main`
6. Запустите frontend:
   - `cd web`
   - `npm install`
   - `npm run dev`

## Переменные окружения
### Общее
- `BOT_TOKEN` — токен Telegram‑бота.
- `BACKEND_URL` — базовый URL backend API, например `http://localhost:8000/api`.
- `WEB_APP_URL` — базовый URL фронтенда, например `http://localhost:5173`.

### Frontend
- `VITE_API_BASE_URL` — базовый URL API для фронтенда (обычно `/api`).
- `VITE_TELEGRAM_BOT` — username Telegram‑бота без `@`.

### Backend
- `DATABASE_URL` — строка подключения (по умолчанию SQLite `sqlite:///./backend/data/app.db`).
- `CORS_ORIGINS` — список или CSV доменов.
- `CORS_ALLOW_ORIGIN_REGEX` — regex для CORS (опционально).
- `ADMIN_TOKEN` — токен для защищенных admin API.
- `MUSICBRAINZ_USER_AGENT` — User‑Agent для MusicBrainz.
- `REQUEST_TIMEOUT_SECONDS` — таймаут запросов к внешним API.
- `CACHE_TTL_SECONDS` — TTL кеша.
- `RATE_LIMIT_PER_MINUTE` — лимит запросов на IP.

### Vercel
- `API_BASE_URL` — URL внешнего backend API (используется serverless функциями в `api/`).

## Vercel деплой
1. Разверните backend отдельно (Render/Fly/VM) и получите `API_BASE_URL`.
2. В Vercel добавьте переменные окружения:
   - `API_BASE_URL`
   - `VITE_API_BASE_URL=/api`
   - (опционально) `VITE_TELEGRAM_BOT=...`
3. Деплойте проект, Vercel соберет `web/` и прокси‑эндпоинты `api/`.
