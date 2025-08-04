from django.urls import path
from . import views

app_name = 'task'  # namespacing üçün

urlpatterns = [
    path('tasks/', views.todo_list, name='task_list'),  # task_list kimi saxla
    path('add/', views.add_task, name='add_task'),
    path('toggle/<int:task_id>/', views.toggle_complete, name='toggle_complete'),
    path('delete/<int:task_id>/', views.delete_task, name='delete_task'),
]
