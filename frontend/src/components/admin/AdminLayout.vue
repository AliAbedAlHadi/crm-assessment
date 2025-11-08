<template>
  <div>
    <div class="flex items-center justify-between mb-4">
      <h1 class="text-2xl font-semibold">Admin</h1>
      <div class="flex gap-2">
        <RouterLink class="btn" to="/admin">Dashboard</RouterLink>
        <RouterLink class="btn" to="/admin/users">Users</RouterLink>
        <RouterLink class="btn" to="/admin/audit">Audit Logs</RouterLink>
      </div>
    </div>
    <RouterView />
  </div>
</template>
<script setup>
import { RouterLink, RouterView } from 'vue-router'
</script>
<style scoped>
.btn{ @apply bg-gray-800 text-white px-3 py-2 rounded }
</style>
