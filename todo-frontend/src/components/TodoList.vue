<template>
    <div class="p-4">
        <h2>🗂️ Todo Lists</h2>

        <ul>
            <li v-for="list in todoLists" :key="list.id">
                <strong>{{ list.title }}</strong>
                <ul>
                <li v-for="todo in list.todos" :key="todo.id">
                    {{ todo.title }} <span v-if="todo.completed">(Done)</span>
                </li>
                </ul>
            </li>
        </ul>

        <hr />

        <h3>Add a New Todo</h3>
        <form @submit.prevent="addTodo">
            <select v-model="newTodo.todo_list">
                <option disabled value="">Select Todo List</option>
                <option v-for="list in todoLists" :key="list.id" :value="list.id">
                {{ list.title }}
                </option>
            </select>

            <input v-model="newTodo.title" placeholder="Todo title" />
            <button type="submit">Add</button>
        </form>
    </div>
</template>

<script>
import { fetchTodoLists, fetchTodos, createTodo } from "@/api/todoClient";

export default {
    data() {
        return {
        todoLists: [],
        newTodo: {
            todo_list: "",
            title: "",
            completed: false,
        },
        };
    },
    async mounted() {
        await this.loadTodoLists();
    },
    methods: {
        async loadTodoLists() {
            try {
                const lists = await fetchTodoLists();
                this.todoLists = await Promise.all(
                    lists.map(async (list) => {
                        const todos = await fetchTodos(list.id);
                        return { ...list, todos };
                    })
                );
            } catch (error) {
                this.todoLists = [];
            }
        },

        async addTodo() {
            if (!this.newTodo.todo_list || !this.newTodo.title) {
                return;
            }

            try {
                await createTodo(this.newTodo);
                this.newTodo.title = "";
                await this.loadTodoLists();
            } catch (error) {
                this.newTodo = {};
            }
        },
    },
};
</script>

<style scoped>
h2, h3 {
  margin-bottom: 10px;
}
ul {
  list-style: none;
  padding: 0;
}
form {
  margin-top: 20px;
  display: flex;
  gap: 8px;
}
</style>
