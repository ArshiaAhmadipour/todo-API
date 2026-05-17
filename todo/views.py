from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from todo.models import Task, Step


# Create your views here.
def show_req_type(request, name, student_id):
    return HttpResponse(f"hello {name} | ID: {student_id} | Req: {request.method}")
    

def read_tasks(request):
    task_name = request.GET.get('name')

    task = get_object_or_404(Task, name=task_name)
    return HttpResponse(task.description)