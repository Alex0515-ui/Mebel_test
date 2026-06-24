# Mebel API

Backend на FastAPI для интернет-магазина мебели: каталог товаров и оформление заказов с отправкой письма на email.

## Запуск

### 1. Создать и активировать виртуальное окружение

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 2. Установить зависимости

```bash
pip install -r requirements.txt
```

### 3. Настроить `.env`

В корне проекта создать файл `.env`:

```dotenv

DB_URL=Свой URL
POSTGRES_USER=Имя пользователя в БД
POSTGRES_PASSWORD=Пароль
POSTGRES_DB=Название БД



SMTP_HOST=mailhog
SMTP_PORT=1025
SMTP_EMAIL=Откуда отправлять

```


### 4. Применить миграции

```bash
alembic upgrade head
```

### 5. Запустить сервер

```bash
uvicorn main:app --reload
```

После запуска API будет доступно на `http://127.0.0.1:8000`, Письма email на `http://127.0.0.1:8025` документация Swagger — на `http://127.0.0.1:8000/docs`.

## Эндпоинты

| Метод | Путь | Описание |
|---|---|---|
| GET | `/furnitures` | Список мебели  |
| GET | `/furnitures/{id}` | Получить мебель по ID |
| POST | `/furniture` | Создать новую позицию мебели |
| POST | `/orders` | Создать заказ (email + список ID товаров), отправляет письмо |
| GET | `/orders` | Список заказов пользователя по email  |