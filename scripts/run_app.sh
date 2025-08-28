cd /app/catalog/
python manage.py makemigrations
python manage.py migrate
python manage.py collectstatic --noinput
gunicorn catalog.wsgi -b 0.0.0.0:8000 -w 3
