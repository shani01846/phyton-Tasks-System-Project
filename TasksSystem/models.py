from django.db import models

# Create your models here.


class Task(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    date = models.DateField()
    managerId = models.ForeignKey(User, on_delete=models.CASCADE)
    operator = models.ForeignKey(User, on_delete=models.CASCADE)
    status = models.BooleanField(default=False)
    def __str__(self):
        return self.title

