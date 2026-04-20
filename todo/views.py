from django.http import HttpResponse
from todo_app.models import Task
from django.shortcuts import render

def home(request):
    tasks = Task.objects.filter(is_completed = False).order_by('-created_at').order_by('-updated_at')

    completed_tasks = Task.objects.filter(is_completed = True)

    response = {
        "tasks": tasks,
        "completed_tasks": completed_tasks
    }
    print(tasks)
    return render(request, 'home.html', response)