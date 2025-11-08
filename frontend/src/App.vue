<template>
  <div class="min-h-screen bg-gray-50">
    <nav class="bg-white border-b p-4 flex gap-4">
      <RouterLink to="/">Leads</RouterLink>
      <RouterLink to="/contacts">Contacts</RouterLink>
      <RouterLink to="/reminders">Reminders</RouterLink>
      <RouterLink to="/correspondence">Correspondence</RouterLink>
      <RouterLink to="/login" class="ml-auto" v-if="!userStore.isAuthenticated">Login</RouterLink>
      <button v-else @click="userStore.logout()">Logout</button>
    </nav>
    <main class="p-4 max-w-5xl mx-auto">
      <RouterView/>
    </main>
  </div>
</template>
<script setup>
import { RouterLink, RouterView } from 'vue-router'
import { useUserStore } from './store/user'
const userStore = useUserStore()
</script>
