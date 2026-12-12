# Базовый образ: Python 3.12 на минимальном Debian
FROM python:3.12-slim

# Не создавать .pyc, сразу выводить логи; порт приложения внутри контейнера
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PORT=8120

# Непривилегированный пользователь для запуска приложения
RUN addgroup --system app && \
    adduser --system --ingroup app --no-create-home app

WORKDIR /app

# Сначала зависимости: слой кэшируется, пока requirements.txt не меняется
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Исходный код приложения
COPY --chown=app:app . .

USER app

# Порт, который слушает приложение внутри контейнера
EXPOSE 8120

# Запуск веб-приложения
CMD ["python", "app.py"]
