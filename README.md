# Deribit Price Tracker

Backend-сервис для периодического получения цен криптовалют (BTC/USD, ETH/USD) с биржи Deribit  
и предоставления API для доступа к сохранённым данным.

---

## Описание

Сервис каждую минуту получает текущие index price для валютных пар `btc_usd` и `eth_usd`
с криптобиржи Deribit и сохраняет данные в PostgreSQL.

На основе сохранённых данных реализовано HTTP API на FastAPI,
позволяющее получать:
- все сохранённые цены по валюте
- последнюю цену валюты
- цены за указанный временной диапазон

---

## Стек

- Python 3.12
- FastAPI
- PostgreSQL
- SQLAlchemy 2.x
- Alembic
- Celery + Celery Beat
- Redis (broker)
- aiohttp (HTTP-клиент для Deribit)
- Docker / Docker Compose
- Pytest

---

## Архитектура

Проект состоит из нескольких сервисов:

- **API** — FastAPI приложение, предоставляет HTTP API
- **Worker** — Celery worker, выполняет периодические задачи
- **Beat** — Celery Beat, планировщик периодических задач
- **PostgreSQL** — база данных для хранения цен
- **Redis** — брокер сообщений для Celery

---

## Структура проекта

app/  
├── api/            # FastAPI роуты  
├── crud/           # CRUD-операции с БД  
├── db/             # Сессия БД и Base  
├── integrations/   # Клиент внешнего сервиса  
├── models/         # ORM-модели  
├── schemas/        # Pydantic-схемы  
├── services/       # Бизнес-логика  
├── worker/         # Celery задачи  
tests/              # Unit-тесты  

---

## Запуск проекта

### 1. Клонировать репозиторий

```bash
git clone https://github.com/Accurakiba/deribit-price-tracker.git
cd deribit-price-tracker
```

### 2. создать `.env` файл

```bash
cp .env.example .env
```

### 3.Запустить сервисы

```bash
docker-compose up --build
```

### После запуска:

API будет доступно на `http://localhost:8000`  
Swagger: `http://localhost:8000/docs`  

---

## Миграции 

Миграции базы данных выполняются с помощью Alembic.

### Применение миграций 

```bash
docker-compose exec api alembic upgrade head
```

---

## API

Все методы используют HTTP GET и обязательный query-параметр `ticker`.

### Получить все цены по валюте

```bash
curl "http://localhost:8000/prices?ticker=btc_usd"
```

### Получить последнюю цену

```bash
curl "http://localhost:8000/prices/last?ticker=btc_usd"
```

### Получить цены за период

```bash
curl "http://localhost:8000/prices/range?ticker=btc_usd&from_ts=1700000000&to_ts=1700003600"
```

---

## Unit-тесты

Для основных API-эндпоинтов реализованы Unit-тесты с использованием Pytest.

### Запуск тестов

```bash
docker-compose exec api pytest
```

### Описание тестов 

- Обязательность query-параметра ticker
- Получение последней цены
- Фильтрация по диапазону дат
- Обработка некорректных параметров

---

## Design decisions 

- **Redis + Celery** как стандартное решение для фоновых задач.
- **aiohttp** используется в клиенте Deribit, т.к. получение цен является I/O-операцией.
- **sync FastAPI + SQLAlchemy** выбраны для простоты архитектуры тестового задания, т.к. реальной нагрузки нет.
- **PostgreSQL** использована как простая и надёжная БД, удовлетворяющая требованиям ТЗ.
- **Отдельные контейнеры** для API, worker, beat, Redis и БД разделяют ответственность сервисов и упрощают масштабирование.
- Проект опубликован на **GitHub** вместо GitLab, т.к. регистрация на GitLab недоступна из моего региона.

---

## Статус проекта
Проект полностью реализует требования тестового задания, готов к запуску и проверке.