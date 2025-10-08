from django.shortcuts import render
from .models import Status, Task

def task_list(request):
    statuses = Status.objects.all()
    grouped_tasks = {status.name: Task.objects.filter(status=status) for status in statuses}
    return render(request, 'task_list.html', {'grouped_tasks': grouped_tasks})
