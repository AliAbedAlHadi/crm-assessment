<template>
  <div class="max-w-sm mx-auto bg-white p-6 shadow rounded">
    <h1 class="text-xl font-semibold mb-4">Login</h1>
    <form @submit.prevent="submit">
      <input v-model="username" class="input" placeholder="Username" />
      <input v-model="password" class="input" type="password" placeholder="Password" />
      <button class="btn">Login</button>
    </form>
  </div>
</template>
<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '../store/user'
const router = useRouter()
const store = useUserStore()
const username = ref('')
const password = ref('')
async function submit(){
  await store.login(username.value, password.value)
  router.push('/')
}
</script>
<style scoped>
.input{ @apply w-full border p-2 mb-3 rounded }
.btn{ @apply bg-blue-600 text-white px-4 py-2 rounded }
</style>
