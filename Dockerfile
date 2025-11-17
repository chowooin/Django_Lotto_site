FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*


COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt

COPY . /app/

ENV DJANGO_SETTINGS_MODULE=lotto_site.settings

RUN mkdir -p /app/static

EXPOSE 8000

CMD ["gunicorn", "lotto_site.wsgi:application", "--bind", "0.0.0.0:8000"]
