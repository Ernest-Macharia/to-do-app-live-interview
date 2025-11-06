from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Todo, TodoList
from .serializers import TodoSerializer, TodoListSerializer
from django.shortcuts import get_object_or_404


class TodoListView(APIView):
    """
    Handles listing and creating Todo Lists.
    """
    def get(self, request):
        lists = TodoList.objects.all()
        serializer = TodoListSerializer(lists, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = TodoListSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TodoListCreateView(APIView):
    """
    Handles listing and creating individual Todos.
    Supports optional filtering by ?todo_list=<id>.
    """

    def get(self, request):
        todo_list_id = request.query_params.get('todo_list')
        if todo_list_id:
            todos = Todo.objects.filter(todo_list_id=todo_list_id)
        else:
            todos = Todo.objects.all()
        serializer = TodoSerializer(todos, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = TodoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TodoDetailView(APIView):
    """
    Handles retrieve, update (partial), and delete for a specific Todo.
    """
    def get(self, request, pk):
        todo = get_object_or_404(Todo, pk=pk)
        serializer = TodoSerializer(todo)
        return Response(serializer.data)

    def patch(self, request, pk):
        todo = get_object_or_404(Todo, pk=pk)
        serializer = TodoSerializer(todo, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        todo = get_object_or_404(Todo, pk=pk)
        todo.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
