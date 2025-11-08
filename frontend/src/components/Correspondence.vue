<template>
  <div>
    <h2 class="text-xl font-semibold mb-2">Correspondence</h2>
    <div class="flex gap-2 mb-3">
      <input v-model.number="contactId" type="number" placeholder="Contact ID" class="input"/>
      <select v-model="type" class="input"><option>email</option><option>call</option><option>meeting</option></select>
      <input v-model="summary" placeholder="Summary" class="input"/>
      <input v-model="date" type="date" class="input"/>
      <button class="btn" @click="create">Log</button>
    </div>
    <ul class="list-disc pl-6">
      <li v-for="c in items" :key="c.id">[{{ c.type }}] {{ c.summary }} on {{ c.date }}</li>
    </ul>
  </div>
</template>
<script setup>
import { ref, onMounted } from 'vue'
import api from '../api/axios'
const contactId = ref('')
const type = ref('email')
const summary = ref('')
const date = ref('')
const items = ref([])
async function load(){ const { data } = await api.get('/correspondence/'); items.value = data }
async function create(){ await api.post('/correspondence/', { contact: Number(contactId.value), type: type.value, summary: summary.value, date: date.value }); await load() }
onMounted(load)
</script>
<style scoped>
.input{ @apply border p-2 rounded }
.btn{ @apply bg-blue-600 text-white px-3 py-2 rounded }
</style>
