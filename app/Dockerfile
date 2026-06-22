FROM python:3.12-slim

LABEL maintainer="L1CH7"
LABEL description="DevOps lab application"

WORKDIR /app

# Копирование зависимостей для кэширования слоев
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копирование исходного кода
COPY . .

# Создание и переключение на непривилегированного пользователя для безопасности
RUN useradd --create-home appuser
USER appuser

EXPOSE 5000

# Настройка HEALTHCHECK
HEALTHCHECK --interval=30s --timeout=3s \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')" || exit 1

CMD ["python", "app.py"]
