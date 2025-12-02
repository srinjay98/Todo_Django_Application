from django.shortcuts import render
from django.http import HttpResponse 
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from .models import Task
from .forms import TaskForm
from django.views.decorators.http import require_POST

# Create your views here.

# def say_hello(request):
#     return HttpResponse("hi srinjay")
#Username (leave blank to use 'asus'): kali
# Email address: kali@gmail.com
# Password: Kali@1234 

# tasks/views.py

def task_list(request):
    tasks = Task.objects.all()
    return render(request, 'task/task_list.html', {'tasks': tasks})

def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task:task-list')
    else:
        form = TaskForm()
    return render(request, 'task/task_create.html', {'form': form})

def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task:task-list')
    else:
        form = TaskForm(instance=task)
    return render(request, 'task/task_update.html', {'form': form, 'task': task})

def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.delete()
        return redirect('task:task-list')
    return render(request, 'task/task_delete.html', {'task': task})

@require_POST
def task_toggle_complete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save()
    return redirect('task:task-list')
