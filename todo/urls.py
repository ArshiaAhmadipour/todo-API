from django.urls import path
from .views import *


urlpatterns = [
   path('<str:name>/<int:student_id>', show_req_type),
   path('task', read_tasks)
]