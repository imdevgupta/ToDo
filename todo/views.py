from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

# Create your views here.


def home(request):

    task = Task.objects.filter(is_completed=False).order_by("created_at")
    completed_task = Task.objects.filter(is_completed=True).order_by("updated_at")
    context = {"tasks": task, "completed_task": completed_task}
    return render(request, "todo/home.html", context)


# Action on the active task


def addTask(request):
    task = request.POST["task"]
    Task.objects.create(task=task)
    return redirect(home)


def mark_as_done(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.is_completed = True
    task.save()
    return redirect(home)


def edit_task(request, pk):
    edit = request.POST["edit_task"]
    task = Task.objects.get(id=pk)
    task.task = edit
    task.save()
    return redirect(home)


def deleteTask(request, pk):
    task = Task.objects.get(id=pk)
    task.delete()
    return redirect(home)


# Action on the Completed Task


def mark_as_undone(request, pk):
    task = Task.objects.get(id=pk)
    task.is_completed = False
    task.save()
    return redirect(home)
