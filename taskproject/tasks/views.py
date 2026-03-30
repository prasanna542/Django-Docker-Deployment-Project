from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse
from .models import Task

def get_tasks(request):
    tasks = list(Task.objects.values())
    return JsonResponse(tasks, safe=False)