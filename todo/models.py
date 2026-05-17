from django.db import models

# Create your models here.
class Task(models.Model):

    name = models.CharField(max_length=50, null=False)
    due_date = models.DateField(blank=True, null=True)
    is_done = models.BooleanField(default=False)
    description = models.CharField(max_length=200, null=True)


    def save(self, *args, **kwargs):

        if self.is_done == True:
            super().save(*args, **kwargs)
            self.steps.all().update(is_done= True)
            return
        
        super().save(*args, **kwargs)
        


class Step(models.Model):

    name = models.CharField(max_length=50, null=False)
    is_done =models.BooleanField(default=False)
    step_task = models.ForeignKey(Task,related_name='steps' ,on_delete=models.CASCADE)

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        if not self.step_task.steps.filter(is_done=False).exists():
            Task.objects.filter(pk=self.step_task.pk).update(is_done=True)      
            
