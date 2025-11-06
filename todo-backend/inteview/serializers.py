from rest_framework import serializers
from .models import Todo, TodoList

class TodoSerializer(serializers.ModelSerializer):
    todo_list = serializers.PrimaryKeyRelatedField(
        queryset=TodoList.objects.all()
    )

    class Meta:
        model = Todo
        fields = ['id', 'title', 'completed', 'created_at', 'todo_list']


class TodoListSerializer(serializers.ModelSerializer):
    todos = TodoSerializer(many=True, read_only=True)

    class Meta:
        model = TodoList
        fields = ['id', 'title', 'created_at', 'todos']
