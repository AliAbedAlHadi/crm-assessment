<template>
  <div>
    <div class="flex gap-2 mb-3">
      <input v-model="q" placeholder="Search" class="input"/>
      <button class="btn" @click="fetchLeads">Search</button>
      <button class="btn" @click="createLead">New Lead</button>
    </div>
    <table class="min-w-full bg-white">
      <thead><tr><th class="th">Name</th><th class="th">Status</th><th class="th">Owner</th><th class="th"></th></tr></thead>
      <tbody>
        <tr v-for="l in leads" :key="l.id" class="border-t">
          <td class="td"><RouterLink :to="`/leads/${l.id}`">{{ l.name }}</RouterLink></td>
          <td class="td">{{ l.status }}</td>
          <td class="td">{{ l.owner_username }}</td>
          <td class="td text-right">
            <button class="link" @click="remove(l.id)">Delete</button>
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>
<script setup>
import { ref, onMounted } from 'vue'
import api from '../api/axios'
import { useUserStore } from '../store/user'
const user = useUserStore()
const leads = ref([])
const q = ref('')
async function fetchLeads(){
  const { data } = await api.get('/leads/', { params: { search: q.value } })
  leads.value = data
}
async function createLead(){
  const name = prompt('Lead name?')
  if(name){ await api.post('/leads/', { name }); await fetchLeads() }
}
async function remove(id){
  if(user.role === 'agent'){ return alert('Agents cannot delete leads') }
  await api.delete(`/leads/${id}/`); await fetchLeads()
}
onMounted(fetchLeads)
</script>
<style scoped>
.input{ @apply border p-2 rounded }
.btn{ @apply bg-blue-600 text-white px-3 py-2 rounded }
.th,.td{ @apply p-2 text-left }
.link{ @apply text-red-600 }
</style>
