from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .tasks import send_task_created_email  # Celery taskını çağırırıq


def todo_list(request):
    tasks = Task.objects.all().order_by('-created_at')
    return render(request, 'task/task_list.html',  {'tasks': tasks})

def add_task(request):
    if request.method == "POST":
        title = request.POST.get('title')
        if title:
            task = Task.objects.create(title=title)
            send_task_created_email.delay(task.title)
        return redirect('task:task_list')
    return render(request, "task/add_task.html")  # BU SƏTİR VACİBDİR

def toggle_complete(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    task.is_completed = not task.is_completed  # Dəyəri tərsinə çevirir
    task.save()
    return redirect('task:task_list')

def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect('task:task_list')
