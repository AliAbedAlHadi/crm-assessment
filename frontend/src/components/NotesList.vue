<template>
  <div>
    <h2 class="text-xl font-semibold mb-2">Notes</h2>
    <ul class="list-disc pl-6">
      <li v-for="n in notes" :key="n.id">{{ n.content }} — {{ n.created_at }}</li>
    </ul>
    <textarea v-model="content" class="w-full border p-2 rounded mt-3" rows="4"></textarea>
    <button class="btn mt-2" @click="add">Add Note</button>
  </div>
</template>
<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import api from '../api/axios'
const route = useRoute()
const notes = ref([])
const content = ref('')
async function load(){ const { data } = await api.get(`/leads/${route.params.id}/notes/`); notes.value = data }
async function add(){ if(!content.value) return; await api.post(`/leads/${route.params.id}/notes/`, { content: content.value }); content.value=''; await load() }
onMounted(load)
</script>
<style scoped>
.btn{ @apply bg-blue-600 text-white px-3 py-2 rounded }
</style>
