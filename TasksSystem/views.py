from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from TasksSystem.forms import UserProfileForm,TeamForm,UserForm, TaskForm, TaskAssigmentForm
from django.contrib.auth import login
from django.http import HttpResponseForbidden
from django.contrib.auth import authenticate
from django.contrib import messages
from django.shortcuts import render, redirect
from TasksSystem.models import UserProfile

# @login_required
def create_team(request):
    # if request.user.userprofile.role != 'manager':
    #     return HttpResponseForbidden("אין לך הרשאה ליצור צוות חדש")
    if(request.method == 'POST'):
        form = TeamForm(request.POST)
        if form.is_valid():
            team = form.save(commit=False)
            team.managerId = request.user
            team.save()
            return redirect('create_task')
        else:
            form = TeamForm()
    return render(request, 'create_team.html', {'form': form})
def register(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            user = form.save()
            # כאן אנחנו יכולים גם למלא את פרופיל המשתמש אם יש צורך
            login(request, user)
            return redirect('profile')
    else:
        form = UserForm() # טופס חדש אם זו בקשת GET

    return render(request, 'register.html', {'form': form})
def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request,user)
                return redirect('profile')
            else:
                messages.error(request, 'שם המשתמש או הסיסמה שגויים')
        else:
            form = LoginForm()
        return render(request, 'login.html', {'form': form})


from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import UserProfileForm
from .models import UserProfile


@login_required
def user_profile(request):
    # נבדוק אם יש למשתמש פרופיל, אם לא ניצור אחד חדש


        if request.method == 'POST':
            form = UserProfileForm(request.POST)
            if form.is_valid():
                # שמירת הפרופיל החדש
                new_profile = form.save(commit=False)
                new_profile.user = request.user  # קישור בין המשתמש לפרופיל החדש
                new_profile.save()
                return redirect('task_list')  # הפניה לאחר שמירת הטופס
        else:
            form = UserProfileForm()  # אם זו בקשת GET, הצג את הטופס הריק



        return render(request, 'user_profile.html', {'form': form})


@login_required
def task_list(request):
    tasks = Task.objects.all()
    if(request.user.userprofile.role=='worker'):
        tasks = tasks.filter(teamId=request.user.userprofile.teamId)
    form = TaskFilterForm(request.GET)
    if form.is_valid():
        status = form.cleaned_data['status']
        user_id = form.cleaned_data['userId']
        if status:
            tasks = tasks.filter(status=status)
        if(user_id):
            tasks = tasks.filter(user_id=user_id)
    else:
        tasks = Task.objects.all()
    return  render(request, 'task_list.html', {'form': form, 'tasks': tasks})
@login_required
def create_task(request):
    if request.user.userprofile.role != 'manager':
        return HttpResponseForbidden("אין לך הרשאה ליצור משימות")
    if(request.method == 'POST'):
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.managerId = request.user
            task.save()
            return redirect('task_list')
        else:
            form = TaskForm()
        return render(request, 'tasks/create.html', {'form': form})
@login_required
def edit_task(request, pk):
    if request.user.userprofile.role != 'manager':
        return HttpResponseForbidden("אין לך הרשאה ליצור משימות")
    task = get_object_or_404(Task, pk=pk)
    if(request.method == 'POST'):
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)
    return render(request, 'tasks/edit.html', {'form': form})
@login_required
def delete_task(request, pk):
    if request.user.userprofile.role != 'manager':
        return HttpResponseForbidden("אין לך הרשאה ליצור משימות")
    task = get_object_or_404(Task, pk=pk)
    if(request.method == 'POST'):
        task.delete()
        return redirect('task_list')
    else:
        return render(request, 'tasks/delete.html', {'task': task})
@login_required
def assign_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if (request.method == 'POST'):
        if task.userId is not None:
            return HttpResponseForbidden("המשימה כבר הוקצתה לעובד אחר")
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
                task = form.save(commit=False)
                task.status = task.IN_PROGRESS
                task.save()
                return redirect('task_list')
    else:
        form = TaskAssigmentForm(instance=task)
    return render(request, 'tasks/assign.html', {'form': form,'task': task})


