#!/bin/sh
set -e

echo "Ожидание PostgreSQL..."

python << 'EOF'
import os
import time

import psycopg2

while True:
    try:
        psycopg2.connect(
            dbname=os.environ['POSTGRES_DB'],
            user=os.environ['POSTGRES_USER'],
            password=os.environ['POSTGRES_PASSWORD'],
            host=os.environ.get('POSTGRES_HOST', 'db'),
            port=os.environ.get('POSTGRES_PORT', '5432'),
        )
        break
    except psycopg2.OperationalError:
        time.sleep(1)
EOF

echo "Применение миграций..."
python manage.py migrate --noinput

echo "Сбор статических файлов..."
python manage.py collectstatic --noinput

echo "Создание суперпользователя..."
python manage.py shell -c "
import os
from django.contrib.auth import get_user_model
User = get_user_model()
username = os.environ.get('DJANGO_SUPERUSER_USERNAME', 'admin')
password = os.environ.get('DJANGO_SUPERUSER_PASSWORD', 'admin123')
email = os.environ.get('DJANGO_SUPERUSER_EMAIL', 'admin@example.com')
if not User.objects.filter(username=username).exists():
    User.objects.create_superuser(username, email, password)
"

echo "Заполнение тестовыми данными..."
python manage.py seed_exosuit || true

echo "Запуск Gunicorn..."
exec gunicorn newproject.wsgi:application --bind 0.0.0.0:8000 --workers 4
