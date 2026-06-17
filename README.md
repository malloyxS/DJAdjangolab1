# Django — лабораторные работы

Тема проекта: **Проект создания силового скафандра** (интернет-магазин комплектующих ExoForge).

## Структура проекта

- `newproject/` — основной Django-проект
- `hello/` — приложение с моделями, CRUD и HTML-страницами
- `venv/` — виртуальное окружение

## Запуск (локально, без Docker)

```powershell
cd C:\Users\tropi\Desktop\DJAdjangolab1
.\venv\Scripts\activate
python manage.py runserver
```

Без переменных `POSTGRES_*` используется SQLite (`db.sqlite3`).

## Запуск в Docker Compose

1. Запустите **Docker Desktop**.
2. Скопируйте `.env.example` в `.env` (уже создан) и при необходимости измените пароли.
3. Соберите и запустите контейнеры:

```powershell
cd C:\Users\tropi\Desktop\DJAdjangolab1
docker compose up -d --build
```

4. Проверьте логи: `docker compose logs -f web`
5. Остановка: `docker compose down`

Страницы через Nginx (порт 80):

- Главная: http://localhost/
- Админ-панель: http://localhost/admin/ (логин `admin`, пароль `admin123`)

Сервисы: `postgres_db` (PostgreSQL), `django_web` (Gunicorn), `nginx_web` (статика и прокси).

## Страницы (локальный runserver, порт 8000)

- Главная: http://127.0.0.1:8000/
- Каталог: http://127.0.0.1:8000/catalog/
- Корзина: http://127.0.0.1:8000/cart/ (только для авторизованных)
- Мои заказы: http://127.0.0.1:8000/orders/
- Вход: http://127.0.0.1:8000/login/
- Регистрация: http://127.0.0.1:8000/register/
- CRUD (список): http://127.0.0.1:8000/clothes/
- Админ-панель: http://127.0.0.1:8000/admin/ (логин `admin`, пароль `admin123`)

**Права доступа:**
- Обычный пользователь — просмотр, корзина, заказы
- Сотрудник (`is_staff`, admin) — добавление/изменение/удаление комплектующих

Заполнение тестовыми данными:

```powershell
python manage.py seed_exosuit
```



API: http://127.0.0.1:8000/api/
