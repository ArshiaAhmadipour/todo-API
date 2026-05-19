from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from todo.models import Task, Step
from .forms import Task_form, Step_form

# Create your views here.
def show_all_tasks(request):
    tasks = Task.objects.all()
    context = {'tasks':tasks}
    return render(request, 'todo/tasks.html', context)

def show_single_task(request, id):
    task = get_object_or_404(Task ,pk=id)
    context = {'task':task, 'steps':task.steps.all()}
    return render(request, 'todo/single_task.html', context)

def add_task(request):
    if request.method == 'GET':
        form = Task_form()
        context = {'form': form}
        return render(request, 'todo/add_task.html', context)
    if request.method == 'POST':
        form = Task_form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('todo:all_tasks') 

def add_step(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    if request.method == 'GET':
        form = Step_form()
        context = {'form': form, 'task':task}
        return render(request, 'todo/add_step.html', context)
    if request.method == 'POST':
        form = Step_form(request.POST)
        if form.is_valid():
            step = form.save(commit=False) 
            step.step_task = task            
            step.save()
            return redirect('todo:single_task', id=task.pk)
        
def toggle_task(request, task_id):
    if request.method == 'POST':
        task = get_object_or_404(Task, pk=task_id)
        task.is_done = not task.is_done
        task.save()
        return redirect('todo:single_task', id=task_id)

def toggle_step(request, step_id):
    if request.method == 'POST':
        step = get_object_or_404(Step, pk=step_id)
        task_id = step.step_task.pk
        step.is_done = not step.is_done
        step.save()
        return redirect('todo:single_task', id=task_id)
    
def show_completed(request):
    if request.method == 'GET':
        tasks = Task.objects.exclude(is_done=False)
        context = {'tasks':tasks}
        return render(request,'todo/completed.html', context)
    
def delete_task(request, id):
    if request.method == "POST":
        task = get_object_or_404(Task, pk=id)
        task.delete()
        return redirect('todo:all_tasks')

def delete_step(request, id):
    if request.method == "POST":
        step = get_object_or_404(Step, pk = id)
        task_id = step.step_task.pk
        step.delete()
        return redirect('todo:single_task', pk=task_id)
    