FROM python:3.12

RUN apt-get update && apt-get install -y --no-install-recommends \
    libmagic1 libmagic-mgc \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY pyproject.toml poetry.lock* /app/

RUN poetry config virtualenvs.create false \
    && poetry install --no-root --no_interaction --no-ansi

COPY app /app/app
COPY .env /app/.env

RUN mkdir -p /app/uploads

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host","0.0.0.0", "--port","8000"]