from django import forms
from TasksSystem.models import Team, Task, UserProfile
from django.contrib.auth.models import User


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description','deadLine','status','managerId','userId','teamId']

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['role','teamId']
class TaskStatusForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['status']
    def __init__(self, *args, **kwargs):
        super(TaskStatusForm, self).__init__(*args, **kwargs)
        self.fields['status'].widget = forms.Select(choices=Task.STATUS_CHOICES)

class TaskAssigmentForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['userId']
    def __init__(self, *args, **kwargs):
        super(TaskAssigmentForm, self).__init__(*args, **kwargs)
        self.fields['userId'].widget = User.objects.filter(userProfile__role='worker')
class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username','email','password']
    password = forms.CharField(widget=forms.PasswordInput)
    def save(self, commit=True):
        user = super().save(commit=False)
        if commit:
            user.set_password(self.cleaned_data['password'])
            user.save()
        return user

class TaskFilterForm(forms.ModelForm):
    status = forms.ChoiceField(choices=Task.STATUS_CHOICES,required=False)
    userId = forms.ModelChoiceField(queryset=User.objects.filter(userProfile__role='worker'))

class LoginForm(forms.Form):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)

class TeamForm(forms.ModelForm):
    class Meta:
        model = Team
        fields = ['name']
