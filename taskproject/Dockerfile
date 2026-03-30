# # Base image
FROM python:3.11-slim

# # Environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# # Set working directory
WORKDIR /app

# # Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# # Copy requirements first (for caching)
COPY requirements.txt .

# # Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# # Copy project
COPY . .

# # Expose port
EXPOSE 8000

# # Run server
CMD ["gunicorn", "taskproject.wsgi:application", "--bind", "0.0.0.0:8000"]
# 

# FROM ubuntu

# WORKDIR /app

# COPY requirements.txt . 

# COPY . . 

# RUN apt-get update && apt-get install -y python 

# RUN pip install --no-cache-dir -r requirements.txt

# EXPOSE 8000

# CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]

