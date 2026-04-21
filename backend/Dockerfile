# ═══════════════════════════════════════════════════════════════
# FOMS - Dockerfile
# Deployment Configuration
# ═══════════════════════════════════════════════════════════════

FROM python:3.11-slim

WORKDIR /app

# نسخ الملفات
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# المستخدم
RUN useradd -m appuser && chown -R appuser:appuser /app
USER appuser

# المنافذ
EXPOSE 8000

# بدء التشغيل
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]