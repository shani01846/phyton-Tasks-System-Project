from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from TasksSystem.forms import UserProfileForm, TeamForm, UserForm, TaskForm, TaskAssigmentForm, LoginForm, \
    TaskFilterForm
from django.contrib.auth import login
from django.http import HttpResponseForbidden
from django.contrib.auth import authenticate
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from TasksSystem.models import UserProfile
from TasksSystem.models import Task

@login_required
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
            UserProfile.objects.create(user=user)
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
                login(request, user)
                return redirect('task_list')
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

    profile = request.user.userProfile

    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = UserProfileForm(instance=profile)

    return render(request, 'user_profile.html', {'form': form})

@login_required
def task_list(request):
    user = request.user
    try:
        profile = request.user.userProfile
    except UserProfile.DoesNotExist:
        return redirect('user_profile')
    tasks = Task.objects.all()
    tasks = tasks.filter(teamId=request.user.userProfile.teamId)
    form = TaskFilterForm(request.GET)
    team = request.user.userProfile.teamId
    form.fields['userId'].queryset = User.objects.filter(userProfile__role='worker', userProfile__teamId=team)
    form.fields['userId'].empty_label = "כל הצוות"
    if form.is_valid():
        status = form.cleaned_data.get('status')
        user_id = form.cleaned_data.get('userId')
        if status:
            tasks = tasks.filter(status=status)
        if(user_id):
            tasks = tasks.filter(userId=user_id)

    return  render(request, 'task_list.html', {'form': form, 'tasks': tasks})
@login_required
def create_task(request):
    if request.user.userProfile.role != 'manager':
        return HttpResponseForbidden("אין לך הרשאה ליצור משימות")
    if(request.method == 'POST'):
        form = TaskForm(request.POST,user=request.user)
        if form.is_valid():
            task = form.save(commit=False)
            task.managerId = request.user.userProfile
            task.teamId = request.user.userProfile.teamId
            task.save()
            return redirect('task_list')
    else:
        form = TaskForm(user=request.user)
    return render(request, 'create.html', {'form': form})
@login_required
def edit_task(request, pk):
    if request.user.userProfile.role != 'manager':
        return HttpResponseForbidden("אין לך הרשאה ליצור משימות")
    task = get_object_or_404(Task, pk=pk)
    if task.userId is not None:
        return HttpResponseForbidden("אין לך הרשאה ליצור משימות")
    if(request.method == 'POST'):
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)
    return render(request, 'edit_task.html', {'form': form})
@login_required
def delete_task(request, pk):
    if request.user.userProfile.role != 'manager':
        return HttpResponseForbidden("אין לך הרשאה למחוק משימות")

    task = get_object_or_404(Task, pk=pk)
    if task.userId is not None:
        return HttpResponseForbidden("אין לך הרשאה למחוק משימות")
    task.delete()
    return (redirect('task_list'))



@login_required
def assign_to_me(request, pk):
    task = get_object_or_404(Task, pk=pk)

    # רק אם המשימה פנויה
    if not task.userId:
        task.userId = request.user
        task.status = Task.IN_PROGRESS
        task.save()
    return redirect('task_list')


@login_required
def update_status(request, task_id, new_status):
    task = get_object_or_404(Task, id=task_id)
    valid_statuses = [choice[0] for choice in Task.STATUS_CHOICES]

    if new_status in valid_statuses:
        task.status = new_status
        task.save()

    return redirect('task_list')
