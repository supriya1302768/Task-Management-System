
from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm

from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required

from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required


# Home Page
def home(request):
    return render(request, 'tasks/home.html')


# Display All Tasks

@login_required
def task_list(request):
    tasks = Task.objects.filter(user=request.user)

    search_query = request.GET.get('search')

    if search_query:
       tasks = tasks.filter(title__icontains=search_query)
    status_filter = request.GET.get('status')

    if status_filter:
        tasks = tasks.filter(status=status_filter)
    priority_filter = request.GET.get('priority')

    if priority_filter:
        tasks = tasks.filter(priority=priority_filter)
    total_tasks = tasks.count()
    print("TOTAL TASKS:", total_tasks)
    pending_tasks = tasks.filter(status='Pending').count()
    completed_tasks = tasks.filter(status='Completed').count()
    high_priority_tasks = tasks.filter(priority='High').count()

    return render(request, 'tasks/task_list.html', {
        'tasks': tasks,
        'total_tasks': total_tasks,
        'pending_tasks': pending_tasks,
        'completed_tasks': completed_tasks,
        'high_priority_tasks': high_priority_tasks
    })



# Add New Task
def add_task(request):

    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()

            return redirect('task_list')

    else:
        form = TaskForm()

    return render(request, 'tasks/add_task.html', {
        'form': form
    })


# Edit Task
def edit_task(request, id):

    task = get_object_or_404(Task, id=id, user=request.user)

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            return redirect('task_list')

    else:
        form = TaskForm(instance=task)

    return render(request, 'tasks/edit_task.html', {
        'form': form
    })


# Delete Task
def delete_task(request, id):

    task = get_object_or_404(Task, id=id, user=request.user)

    if request.method == 'POST':
        task.delete()
        return redirect('task_list')

    return render(request, 'tasks/delete_task.html', {
        'task': task
    })


# User Registration
def register(request):

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('task_list')

    else:
        form = UserCreationForm()

    return render(request, 'tasks/register.html', {
        'form': form
    })


# User Login
def user_login(request):

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('task_list')

    else:
        form = AuthenticationForm()

    return render(request, 'tasks/login.html', {
        'form': form
    })


# User Logout
def user_logout(request):
    logout(request)
    return redirect('home')





@login_required
def add_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('task_list')

    else:
        form = TaskForm()

    return render(request, 'tasks/add_task.html', {'form': form})


@login_required
def edit_task(request, id):
    task = get_object_or_404(Task, id=id, user=request.user)

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            return redirect('task_list')

    else:
        form = TaskForm(instance=task)

    return render(request, 'tasks/edit_task.html', {'form': form})


@login_required
def delete_task(request, id):
    task = get_object_or_404(Task, id=id, user=request.user)

    if request.method == 'POST':
        task.delete()
        return redirect('task_list')

    return render(request, 'tasks/delete_task.html', {'task': task})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('task_list')

    else:
        form = UserCreationForm()

    return render(request, 'tasks/register.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('task_list')

    else:
        form = AuthenticationForm()

    return render(request, 'tasks/login.html', {'form': form})


def user_logout(request):
    logout(request)
    return redirect('home')


@login_required
def change_status(request, id):
    task = get_object_or_404(Task, id=id, user=request.user)

    if task.status == 'Pending':
        task.status = 'Completed'
    else:
        task.status = 'Pending'

    task.save()

    return redirect('task_list')
