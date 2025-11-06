from django.urls import path
from .views import TodoListView, TodoListCreateView, TodoDetailView

urlpatterns = [
    path('todo-lists/', TodoListView.as_view(), name='todo-lists'),
    path('todos/', TodoListCreateView.as_view(), name='todos'),
    path('todos-create/', TodoListCreateView.as_view(), name='todo-list-create'),
    path('todos/<int:pk>/', TodoDetailView.as_view(), name='todo-detail'),
]
