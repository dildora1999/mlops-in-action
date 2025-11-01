FROM python:3.10-slim

WORKDIR /app

# Install system deps (if any) and copy requirements first for caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Ensure model directory exists (when running without prior training)
RUN mkdir -p /app/model

# Port Render uses $PORT env var; uvicorn will use it if provided at runtime
CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
