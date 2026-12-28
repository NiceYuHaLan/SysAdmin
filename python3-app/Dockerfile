FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV REDIS_HOST=localhost \
    REDIS_PORT=6379 \
    PORT=8888

EXPOSE 8888

CMD ["python3", "main.py"]
