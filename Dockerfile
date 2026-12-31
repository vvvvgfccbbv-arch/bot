# ============================================================
# DOCKERFILE - BOT TELEGRAM YUL
# File: Dockerfile
# Build: docker build -t yul-bot .
# Chạy:  docker run -d --name yul-bot yul-bot
# ============================================================

FROM python:3.12-slim

WORKDIR /app

ENV DEBIAN_FRONTEND=noninteractive
ENV DISPLAY=:99

# Cài thư viện hệ thống cho Camoufox (Firefox) và Xvfb
RUN apt-get update && apt-get install -y --no-install-recommends \
    xvfb \
    libgtk-3-0 \
    libdbus-glib-1-2 \
    libxt6 \
    libx11-xcb1 \
    libglib2.0-0 \
    libxext6 \
    libnss3 \
    libatk1.0-0 \
    libatk-bridge2.0-0 \
    libcups2 \
    libdrm2 \
    libxkbcommon0 \
    libxcomposite1 \
    libxdamage1 \
    libxfixes3 \
    libxrandr2 \
    libgbm1 \
    libasound2 \
    libpango-1.0-0 \
    libcairo2 \
    fonts-liberation \
    ca-certificates \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Sao chép danh sách thư viện phụ thuộc
COPY requirements.txt .

# Cài thư viện Python và tải trình duyệt Camoufox
RUN pip install --no-cache-dir -r requirements.txt \
    && python -m camoufox fetch

# Sao chép mã nguồn bot và tool
COPY bot.py .
COPY fl.py .

# Khởi chạy Xvfb và bot, dọn lock trước khi chạy
CMD ["sh", "-c", "rm -f /tmp/.X99-lock && Xvfb :99 -screen 0 1920x1080x24 -nolisten tcp & sleep 2 && export DISPLAY=:99 && python bot.py"]
