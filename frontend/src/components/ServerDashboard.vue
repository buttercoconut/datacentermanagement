<template>
  <div class="server-dashboard">
    <h2>Server Dashboard</h2>
    <div v-if="loading" class="loading">Loading server data...</div>
    <div v-else>
      <table class="server-table">
        <thead>
          <tr>
            <th>ID</th>
            <th>IP Address</th>
            <th>CPU Usage (%)</th>
            <th>Memory Usage (%)</th>
            <th>Status</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="server in servers" :key="server.id">
            <td>{{ server.id }}</td>
            <td>{{ server.ip_address }}</td>
            <td>{{ server.cpu_usage.toFixed(1) }}</td>
            <td>{{ server.memory_usage.toFixed(1) }}</td>
            <td :class="{'critical': server.status === 'critical'}">
              {{ server.status }}
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import axios from 'axios';

const servers = ref([]);
const loading = ref(true);

const fetchServers = async () => {
  try {
    const response = await axios.get('/api/servers');
    servers.value = response.data;
  } catch (err) {
    console.error('Failed to fetch servers', err);
  } finally {
    loading.value = false;
  }
};

onMounted(() => {
  fetchServers();
});
</script>

<style scoped>
.server-dashboard {
  padding: 1rem;
}
.server-table {
  width: 100%;
  border-collapse: collapse;
}
.server-table th,
.server-table td {
  border: 1px solid #ddd;
  padding: 0.5rem;
  text-align: left;
}
.server-table th {
  background-color: #f5f5f5;
}
.critical {
  color: red;
  font-weight: bold;
}
.loading {
  font-style: italic;
}
</style>
