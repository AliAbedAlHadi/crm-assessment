<template>
  <div>
    <div class="flex gap-2 mb-3">
      <input v-model.number="leadId" type="number" placeholder="Lead ID" class="input"/>
      <button class="btn" @click="fetchContacts">Load</button>
      <button class="btn" @click="add">Add Contact</button>
    </div>
    <table class="min-w-full bg-white">
      <thead><tr><th class="th">Name</th><th class="th">Email</th><th class="th">Phone</th><th class="th"></th></tr></thead>
      <tbody>
        <tr v-for="c in contacts" :key="c.id" class="border-t">
          <td class="td">{{ c.name }}</td>
          <td class="td">{{ c.email }}</td>
          <td class="td">{{ c.phone }}</td>
          <td class="td text-right"><button class="link" @click="remove(c.id)">Delete</button></td>
        </tr>
      </tbody>
    </table>
  </div>
</template>
<script setup>
import { ref } from 'vue'
import api from '../api/axios'
import { useUserStore } from '../store/user'
const user = useUserStore()
const contacts = ref([])
const leadId = ref('')
async function fetchContacts(){
  const params = leadId.value ? { params: { lead: leadId.value } } : {}
  const { data } = await api.get('/contacts/', params)
  contacts.value = data
}
async function add(){
  if(!leadId.value) return alert('Enter Lead ID')
  const name = prompt('Name?')
  const email = prompt('Email?')
  if(name && email){ await api.post('/contacts/', { lead: Number(leadId.value), name, email }); await fetchContacts() }
}
async function remove(id){ if(user.role==='agent') return alert('Agents cannot delete contacts'); await api.delete(`/contacts/${id}/`); await fetchContacts() }
</script>
<style scoped>
.input{ @apply border p-2 rounded }
.btn{ @apply bg-blue-600 text-white px-3 py-2 rounded }
.th,.td{ @apply p-2 text-left }
.link{ @apply text-red-600 }
</style>
