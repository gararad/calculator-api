FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

EXPOSE 8000 3000

CMD ["sh", "-c", "python app/frontend.py & exec uvicorn app.backend:app --host 0.0.0.0 --port 8000"]