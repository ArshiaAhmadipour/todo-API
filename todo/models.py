from django.db import models

# Create your models here.
class Task(models.Model):

    name = models.CharField(max_length=50, null=False)
    date = models.DateField(blank=True, null=True)
    is_done = models.BooleanField(default=False)
    description = models.CharField(max_length=200, null=True)


class Step(models.Model):

    name = models.CharField(max_length=50, null=False)
    is_done =models.BooleanField(default=False)
    step_task = models.ForeignKey(Task,related_name='steps' ,on_delete=models.CASCADE)
