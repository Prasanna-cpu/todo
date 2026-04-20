from django.http import HttpResponse
from django.shortcuts import render, redirect
from .models import Task


# Create your views here.
def home(request):
    pass

def addTask(request):
    task = request.POST['task']
    Task.objects.create(task = task)
    return redirect('home')

def mark_as_done(request, pk):
    return HttpResponse(pk)

