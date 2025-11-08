<template>
  <div>
    <div class="flex gap-2 mb-3">
      <input v-model="entityType" class="input" placeholder="Entity type (lead/contact)" />
      <input v-model.number="entityId" class="input" type="number" placeholder="Entity ID" />
      <button class="btn" @click="load">Filter</button>
    </div>
    <table class="min-w-full bg-white">
      <thead>
        <tr>
          <th class="th">When</th>
          <th class="th">Entity</th>
          <th class="th">By</th>
          <th class="th">Changes</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="log in logs" :key="log.id" class="border-t align-top">
          <td class="td whitespace-nowrap">{{ new Date(log.changed_at).toLocaleString() }}</td>
          <td class="td">{{ log.entity_type }} #{{ log.entity_id }}</td>
          <td class="td">{{ log.changed_by_username || log.changed_by }}</td>
          <td class="td"><pre class="text-xs bg-gray-50 p-2 rounded overflow-auto">{{ pretty(log.changes) }}</pre></td>
        </tr>
      </tbody>
    </table>
  </div>
</template>
<script setup>
import { ref, onMounted } from 'vue'
import api from '../../api/axios'
const logs = ref([])
const entityType = ref('')
const entityId = ref('')
const pretty = (obj) => JSON.stringify(obj, null, 2)
async function load(){
  const params = {}
  if(entityType.value) params.entity_type = entityType.value
  if(entityId.value) params.entity_id = entityId.value
  const { data } = await api.get('/audit-logs/', { params })
  logs.value = data
}
onMounted(load)
</script>
<style scoped>
.input{ @apply border p-2 rounded }
.btn{ @apply bg-blue-600 text-white px-3 py-2 rounded }
.th,.td{ @apply p-2 text-left }
</style>
