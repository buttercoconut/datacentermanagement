<template>
  <div>
    <h2>Server Dashboard</h2>
    <ul>
      <li v-for="server in servers" :key="server.id">
        <strong>{{ server.ip_address }}</strong> - CPU: {{ server.cpu_usage }}% - Memory: {{ server.memory_usage }}% - Status: {{ server.status }}
      </li>
    </ul>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const servers = ref([])

const fetchServers = async () => {
  try {
    const res = await axios.get('http://localhost:8000/api/server/')
    servers.value = res.data
  } catch (e) {
    console.error(e)
  }
}

onMounted(() => {
  fetchServers()
})
</script>

<style scoped>
ul {
  list-style: none;
  padding: 0;
}
li {
  margin-bottom: 8px;
}
</style>
