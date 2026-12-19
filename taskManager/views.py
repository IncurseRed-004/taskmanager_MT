from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from taskManager.forms import TaskForm
from taskManager.models import Task

@login_required
def allTasks(request):
    search = request.GET.get('search', '')
    tasks = Task.objects.filter(user=request.user).order_by('-created_at')

    if search:
        tasks = tasks.filter(
            Q(title__icontains=search) |
            Q(description__icontains=search)
        )

    paginator = Paginator(tasks, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'taskManager.html', {'page_obj': page_obj, 'search': search})

@login_required
def addTask(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('alltasks')
    else:
        form = TaskForm()

    return render(request, 'addTask.html', {'form': form})

@login_required
def taskDetails(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    return render(request, 'taskDetails.html', {'task': task})

@login_required
def updateTask(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('alltasks')
    else:
        form = TaskForm(instance=task)

    return render(request, 'updateTask.html', {'form': form})

@login_required
def deleteTask(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == "POST":
        task.delete()
        return redirect('alltasks')

    return render(request, 'deleteTask.html', {'task': task})

@login_required
def toggleTask(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == "POST":
        task.completed = not task.completed
        task.save()
    return redirect('alltasks')