import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000/api/",
  headers: { "Content-Type": "application/json" },
});

export const fetchTodoLists = async () => {
  const response = await api.get("todo-lists/");
  return Array.isArray(response.data) ? response.data : []
};

export const fetchTodos = async (listId) => {
  const response = await api.get(`todos/?todo_list=${listId}`);
  return Array.isArray(response.data) ? response.data : [];
};

export const createTodo = async (data) => {
  const response = await api.post("todos-create/", data);
  return response.data;
};
