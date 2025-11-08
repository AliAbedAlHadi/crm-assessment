<template>
  <div>
    <div class="grid grid-cols-2 md:grid-cols-5 gap-4">
      <div class="card"><div class="k">Users</div><div class="v">{{ stats.users }}</div></div>
      <div class="card"><div class="k">Leads</div><div class="v">{{ stats.leads }}</div></div>
      <div class="card"><div class="k">Contacts</div><div class="v">{{ stats.contacts }}</div></div>
      <div class="card"><div class="k">Reminders</div><div class="v">{{ stats.reminders }}</div></div>
      <div class="card"><div class="k">Correspondence</div><div class="v">{{ stats.correspondence }}</div></div>
    </div>
  </div>
</template>
<script setup>
import { ref, onMounted } from 'vue'
import api from '../../api/axios'
const stats = ref({ users: 0, leads: 0, contacts: 0, reminders: 0, correspondence: 0 })
async function load(){ const { data } = await api.get('/admin/stats/'); stats.value = data }
onMounted(load)
</script>
<style scoped>
.card{ @apply bg-white border rounded p-4 text-center }
.k{ @apply text-gray-500 text-sm }
.v{ @apply text-2xl font-semibold }
</style>
