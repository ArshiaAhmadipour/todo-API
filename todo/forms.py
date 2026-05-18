from django import forms
from .models import Task, Step

class Task_form(forms.ModelForm):
    class Meta:
        model = Task
        fields = ('name', 'due_date', 'is_done', 'description')

class Step_form(forms.ModelForm):
    class Meta:
        model = Step
        fields = ('name', 'is_done')