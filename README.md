🚀 Django Docker Deployment Project (Step-by-Step Guide)

📌 Introduction
This project is a complete beginner-to-intermediate DevOps project where we:
Build a Django application from scratch
Containerize it using Docker
Push the image to Docker Hub
Deploy it on an AWS EC2 instance
👉 This guide is written so that any beginner can follow step-by-step and recreate the project

🧠 What You Will Learn
How Django applications work
How to create APIs
How Docker works (Image, Container)
How to build Docker images
How to deploy apps using Docker
How to host apps on EC2

🛠️ Prerequisites
Make sure you have installed:
Python (3.x)
Git
Docker
AWS Account
🧠 Why Python 3.x?
Python 2 is deprecated (no support after 2020) ❌
Modern frameworks like Django require Python 3 ✅
Python 3.x ensures compatibility with latest libraries and features
“3.x” gives flexibility (3.10 / 3.11 / 3.12)
👉 In production: always use a fixed version (e.g., Python 3.11) for consistency


🚀 PHASE 1: Create Django Application

Step 1: Create Project Folder
mkdir django-devops-project
cd django-devops-project

❓ Why are we using Django?
We need a backend framework that can:
Handle HTTP requests
Connect to a database
Provide APIs
👉 Django gives all this out of the box.


Step 2: Create Virtual Environment
python -m venv venv

Activate:
Windows (Git Bash)
source venv/Scripts/activate


❓ Why create venv?
python -m venv venv
🧠 Reason:
Without venv:
All Python projects share same global packages ❌
Version conflicts happen ❌
With venv:
Each project has isolated dependencies ✅
👉 Example:
Project A → Django 4
Project B → Django 5
No conflict



Step 3: Install Django
pip install django


Step 4: Create Django Project
django-admin startproject taskproject
cd taskproject


Step 5: Run Server
python manage.py runserver

Open:
http://127.0.0.1:8000


Step 6: Create App
python manage.py startapp tasks


❓ Why both?
django-admin startproject taskproject
python manage.py startapp tasks
🧠 Concept:
Thing
Meaning
Project
Entire system
App
Feature/module

👉 Real-world:
Project = E-commerce site
Apps = users, orders, payments


Step 7: Register App
Open taskproject/settings.py
Add:
INSTALLED_APPS = [
    ...
    'tasks',
]


Step 8: Create Model
Open tasks/models.py
from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title



❓ Why create models?
class Task(models.Model):
🧠 Reason:
Django uses ORM (Object Relational Mapping)
👉 Instead of writing SQL:
CREATE TABLE task ...
👉 You write Python:
class Task(models.Model)


Step 9: Migrations
python manage.py makemigrations
python manage.py migrate



❓ Why run:
python manage.py makemigrations
python manage.py migrate
🧠 Internal working:
makemigrations
→ Creates a plan (like SQL script)
migrate
→ Applies it to DB
👉 Without this:
Tables are NOT created ❌


Step 10: Admin Setup
Create superuser:
python manage.py createsuperuser (give userid password)

Register model in tasks/admin.py:
from django.contrib import admin
from .models import Task

admin.site.register(Task)


Step 11: Create API View
Open tasks/views.py
from django.http import JsonResponse
from .models import Task

def get_tasks(request):
    tasks = list(Task.objects.values())
    return JsonResponse(tasks, safe=False)


Step 12: Add URL
Create tasks/urls.py
from django.urls import path
from .views import get_tasks

urlpatterns = [
    path('', get_tasks),
]

Update main urls.py:
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('tasks/', include('tasks.urls')),
]


✅ Test API
http://127.0.0.1:8000/tasks/


🚀 PHASE 2: Dockerize Application

Step 13: Create requirements.txt
pip freeze > requirements.txt


Step 14: Create Dockerfile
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

CMD ["gunicorn", "taskproject.wsgi:application", "--bind", "0.0.0.0:8000"]


–explaination : 

FROM python:3.11-slim
❓ Why?
Base OS + Python already installed
slim → lightweight image

ENV PYTHONDONTWRITEBYTECODE=1
❓ Why?
Prevents .pyc files
Keeps container clean

ENV PYTHONUNBUFFERED=1
❓ Why?
Shows logs instantly
Important for debugging

WORKDIR /app
❓ Why?
Sets working directory inside container
All commands run from here

🔍 Step-by-step
1️⃣ apt-get update
👉 Updates package list
Downloads latest list of available packages
Without this → install may fail ❌

2️⃣ apt-get install -y build-essential
👉 Installs:
gcc (C compiler)
make
other build tools
👉 Needed when:
Python packages require compilation (e.g., psycopg2, numpy)

3️⃣ && (chaining)
👉 Runs all commands in one layer
Faster builds
Better caching

4️⃣ rm -rf /var/lib/apt/lists/*
👉 Deletes package list after install
Why?
Saves space ✅
Keeps image small ✅


COPY requirements.txt .
❓ Why separate copy?
👉 Docker layer caching:
If requirements don’t change:
Dependencies NOT reinstalled → faster builds

RUN pip install --no-cache-dir -r requirements.txt
❓ Why?
Installs dependencies
--no-cache-dir → reduces image size

COPY . .
❓ Why after install?
👉 Again for caching:
Code changes frequently
Dependencies don’t

EXPOSE 8000
❓ Why?
Documentation for port usage
Not mandatory, but good practice


🧠 Choosing Base Image & Version
Select base image based on application language
👉 Python app → python image
Match Python version with project/framework compatibility
👉 Prefer stable version (e.g., Python 3.11)
Use lightweight images
👉 slim → smaller size, faster builds
Avoid latest tag
👉 Can cause unexpected issues

🎯 Best Practice
FROM python:3.11-slim


🧠 One-line
👉 Choose base image based on app language, use a stable version, and prefer slim images for efficiency.


Step 16: Build Docker Image
docker build -t django-app .


Step 17: Run Container
docker run -p 8000:8000 django-app

Open:
http://localhost:8000


🚀 PHASE 3: Push to Docker Hub

Step 18: Login
docker login


Step 19: Tag Image
docker tag django-app yourusername/django-app:latest


Step 20: Push
docker push yourusername/django-app:latest


🚀 PHASE 4: Deploy on AWS EC2

Step 21: Launch EC2 Instance
Ubuntu instance
Allow port 8000 in Security Group

Step 22: Install Docker on EC2
sudo apt update
sudo apt install docker.io -y


Step 23: Start Docker
sudo systemctl start docker
sudo systemctl enable docker


Step 24: Pull Image
docker pull yourusername/django-app:latest


Step 25: Run Container
docker run -d -p 8000:8000 yourusername/django-app:latest


Step 26: Fix ALLOWED_HOSTS
Open settings.py:
ALLOWED_HOSTS = ['<your-ec2-public-ip>']

Rebuild → Push → Pull again

🌐 Access App
http://<your-ec2-ip>:8000


🧠 Common Errors & Fixes

❌ Port already allocated
docker ps
docker stop <container_id>


❌ DisallowedHost
Fix:
ALLOWED_HOSTS = ['*']


❌ Migrations error
Run:
python manage.py migrate


🧠 Key Learnings
Docker Image vs Container
Dependency management
Django migrations
Cloud deployment basics
Debugging real issues

🎯 Final Result
You have successfully:
Built backend app ✔
Containerized it ✔
Pushed to Docker Hub ✔
Deployed on EC2 ✔


🙌 Conclusion
This project gives a strong foundation in:
👉 Backend + Docker + Deployment




