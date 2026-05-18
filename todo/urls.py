from django.urls import path
from .views import *

app_name = 'todo'

urlpatterns = [
   path('tasks/', show_all_tasks, name="all_tasks"),
   path('task/<int:id>/', show_single_task, name='single_task'),
   path('add_task/', add_task, name="add_task"),
   path('add_step/<int:task_id>', add_step, name='add_step'),
   path('task/<int:task_id>/toggle/', toggle_task, name='toggle_task'),
   path('step/<int:step_id>/toggle/', toggle_step, name='toggle_step'),
   path('tasks/completed/', show_completed, name="completed")
]