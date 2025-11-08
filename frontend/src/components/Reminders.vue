<template>
  <div>
    <h2 class="text-xl font-semibold mb-2">Reminders</h2>
    <div class="flex gap-2 mb-3">
      <input v-model.number="leadId" type="number" placeholder="Lead ID" class="input"/>
      <input v-model="text" placeholder="Reminder text" class="input"/>
      <input v-model="when" type="datetime-local" class="input"/>
      <button class="btn" @click="create">Schedule</button>
    </div>
    <ul class="list-disc pl-6">
      <li v-for="r in reminders" :key="r.id">{{ r.reminder_text }} @ {{ r.remind_at }}</li>
    </ul>
  </div>
</template>
<script setup>
import { ref, onMounted } from 'vue'
import api from '../api/axios'
const leadId = ref('')
const text = ref('')
const when = ref('')
const reminders = ref([])
async function load(){ const { data } = await api.get('/reminders/'); reminders.value = data }
async function create(){ await api.post('/reminders/', { lead: Number(leadId.value), reminder_text: text.value, remind_at: new Date(when.value).toISOString() }); await load() }
onMounted(load)
</script>
<style scoped>
.input{ @apply border p-2 rounded }
.btn{ @apply bg-blue-600 text-white px-3 py-2 rounded }
</style>
