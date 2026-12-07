FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1

WORKDIR /auvk6-parlament

COPY requirements.txt /auvk6-parlament/
RUN pip install --no-cache-dir -r requirements.txt

COPY . /auvk6-parlament/

EXPOSE 8000

CMD sh -c "python manage.py collectstatic --noinput && python manage.py migrate && gunicorn core.wsgi:application --bind 0.0.0.0:${PORT:-8000}"
