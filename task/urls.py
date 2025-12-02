from django.urls import path
from . import views

# tasks/urls.py

app_name = 'task'

urlpatterns = [
    path('', views.task_list, name='task-list'),
    path('create/', views.task_create, name='task-create'),
    path('<int:pk>/update/', views.task_update, name='task-update'),
    path('<int:pk>/delete/', views.task_delete, name='task-delete'),
    path('<int:pk>/toggle/', views.task_toggle_complete, name='task-toggle'),
]
