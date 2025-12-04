###############################################
# Stage 1: Builder
###############################################
FROM python:3.11-slim AS builder

WORKDIR /app

# Copy dependency file
COPY requirements.txt .

# Install dependencies (optimized for caching)
RUN pip install --no-cache-dir -r requirements.txt


###############################################
# Stage 2: Runtime
###############################################
FROM python:3.11-slim

WORKDIR /app

###############################################
# Install system dependencies (cron + timezone)
###############################################
RUN apt-get update && \
    apt-get install -y cron tzdata && \
    rm -rf /var/lib/apt/lists/*

###############################################
# Set timezone to UTC
###############################################
ENV TZ=UTC
RUN ln -snf /usr/share/zoneinfo/$TZ /etc/localtime && echo $TZ > /etc/timezone

###############################################
# Copy Python dependencies from builder stage
###############################################
COPY --from=builder /usr/local /usr/local


###############################################
# Copy application code
###############################################
COPY app app
COPY scripts scripts
COPY student_private.pem .
COPY student_public.pem .
COPY instructor_public.pem .


###############################################
# Copy cron configuration (MUST use LF endings)
###############################################
COPY cron/2fa-cron /etc/cron.d/2fa-cron

# Set proper permissions for cron job file
RUN chmod 0644 /etc/cron.d/2fa-cron

# Register cron job
RUN crontab /etc/cron.d/2fa-cron


###############################################
# Create volume mount points
###############################################
RUN mkdir -p /data /cron && chmod -R 755 /data /cron

VOLUME ["/data", "/cron"]


###############################################
# Expose application port
###############################################
EXPOSE 8080


###############################################
# Start cron + FastAPI application
###############################################
CMD ["sh", "-c", "cron && uvicorn app.main:app --host 0.0.0.0 --port 8080"]
