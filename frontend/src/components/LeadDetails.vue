<template>
  <div v-if="lead">
    <h1 class="text-2xl font-semibold mb-2">{{ lead.name }}</h1>
    <div class="mb-4">Status: {{ lead.status }}</div>
    <div class="flex gap-2 mb-4">
      <RouterLink :to="`/leads/${lead.id}/notes`" class="btn">Notes</RouterLink>
      <RouterLink to="/reminders" class="btn">Reminders</RouterLink>
    </div>
    <h2 class="font-semibold mb-2">Contacts</h2>
    <ul class="list-disc pl-6">
      <li v-for="c in contacts" :key="c.id">{{ c.name }} ({{ c.email }}) <button class="link" @click="remove(c.id)">Delete</button></li>
    </ul>
    <button class="btn" @click="addContact">Add Contact</button>
  </div>
</template>
<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import api from '../api/axios'
const route = useRoute()
const lead = ref(null)
const contacts = ref([])
async function load(){
  const { data } = await api.get(`/leads/${route.params.id}/`)
  lead.value = data
  const { data: cs } = await api.get('/contacts/', { params: { lead: route.params.id } })
  contacts.value = cs
}
async function addContact(){
  const name = prompt('Contact name?')
  const email = prompt('Contact email?')
  if(name && email){ await api.post('/contacts/', { lead: lead.value.id, name, email }); await load() }
}
async function remove(id){ await api.delete(`/contacts/${id}/`); await load() }
onMounted(load)
</script>
<style scoped>
.btn{ @apply bg-blue-600 text-white px-3 py-2 rounded }
.link{ @apply text-red-600 }
</style>
