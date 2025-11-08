<template>
  <div>
    <div class="flex gap-2 mb-3">
      <input v-model="username" class="input" placeholder="Username"/>
      <input v-model="email" class="input" placeholder="Email"/>
      <select v-model="role" class="input"><option>agent</option><option>manager</option></select>
      <input v-model="password" class="input" type="password" placeholder="Password"/>
      <button class="btn" @click="create">Create</button>
    </div>
    <table class="min-w-full bg-white">
      <thead><tr><th class="th">ID</th><th class="th">Username</th><th class="th">Email</th><th class="th">Role</th></tr></thead>
      <tbody>
        <tr v-for="u in users" :key="u.id" class="border-t">
          <td class="td">{{ u.id }}</td>
          <td class="td">{{ u.username }}</td>
          <td class="td">{{ u.email }}</td>
          <td class="td">
            <select v-model="u.role" @change="updateRole(u)" class="input">
              <option>agent</option>
              <option>manager</option>
            </select>
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>
<script setup>
import { ref, onMounted } from 'vue'
import api from '../../api/axios'
const users = ref([])
const username = ref('')
const email = ref('')
const role = ref('agent')
const password = ref('')
async function load(){ const { data } = await api.get('/users/'); users.value = data }
async function create(){ await api.post('/users/', { username: username.value, email: email.value, role: role.value, password: password.value }); username.value=''; email.value=''; role.value='agent'; password.value=''; await load() }
async function updateRole(u){ await api.patch(`/users/${u.id}/`, { role: u.role }) }
onMounted(load)
</script>
<style scoped>
.input{ @apply border p-2 rounded }
.btn{ @apply bg-blue-600 text-white px-3 py-2 rounded }
.th,.td{ @apply p-2 text-left }
</style>
