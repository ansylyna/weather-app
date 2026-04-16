# --- Stage 1: Build Stage ---
FROM python:3.12-slim AS builder

WORKDIR /app

# Install build tools (if any wheels need compiling)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install dependencies into a local folder
COPY requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt


# --- Stage 2: Final Runtime Stage ---
FROM python:3.12-slim

WORKDIR /app

# Copy only the installed python packages from the builder stage
COPY --from=builder /root/.local /root/.local
# Copy the application code
COPY . .

# Ensure the local bin is in the PATH so python can find the packages
ENV PATH=/root/.local/bin:$PATH
# Prevent python from writing .pyc files (keeps image clean)
ENV PYTHONDONTWRITEBYTECODE=1
# Ensure logs are sent straight to the terminal
ENV PYTHONUNBUFFERED=1

EXPOSE 5000

CMD ["python", "app.py"]