<script setup>
import TodoList from "./components/TodoList.vue";
</script>

<template>
  <main class="p-4">
    <h1>✅ My Todo App</h1>
    <TodoList />
  </main>
</template>

<style scoped>
main {
  max-width: 600px;
  margin: 40px auto;
  font-family: Arial, sans-serif;
}
</style>
