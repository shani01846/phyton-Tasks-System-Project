from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Team(models.Model):
    name = models.CharField(max_length=100)
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE,related_name='userProfile')
    role_choices = [
        ('manager', 'Manager'),
        ('worker', 'Worker')
    ]
    role = models.CharField(choices=role_choices,null=True,blank=True)
    teamId = models.ForeignKey(Team,null=True,blank=True, on_delete=models.CASCADE)
    def __str__(self):
        return self.user.username

class Task(models.Model):
    NEW = 'new'
    IN_PROGRESS = 'in_progress'
    COMPLETED = 'completed'

    STATUS_CHOICES = [
        (NEW, 'New'),
        (IN_PROGRESS, 'In Progress'),
        (COMPLETED, 'Completed')
    ]

    title = models.CharField(max_length=100)
    description = models.TextField()
    deadLine = models.DateField()
    managerId = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    status = models.CharField(choices=STATUS_CHOICES,default=NEW)
    userId = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    teamId = models.ForeignKey(Team, on_delete=models.CASCADE)

    def __str__(self):
        return self.title


