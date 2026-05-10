<template>
  <v-container fluid>
    <v-row>
      <v-col cols="12">
        <h1>Server Dashboard</h1>
        <v-data-table
          :headers="headers"
          :items="servers"
          :loading="loading"
          class="elevation-1"
        >
          <template #item.cpu_usage="{ item }">
            <v-progress-linear
              :value="item.cpu_usage"
              height="10"
              color="primary"
            />
            <span>{{ item.cpu_usage }}%</span>
          </template>
          <template #item.memory_usage="{ item }">
            <v-progress-linear
              :value="item.memory_usage"
              height="10"
              color="secondary"
            />
            <span>{{ item.memory_usage }}%</span>
          </template>
        </v-data-table>
      </v-col>
    </v-row>
  </v-container>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useStore } from 'vuex';
import axios from 'axios';

const store = useStore();
const servers = ref([]);
const loading = ref(false);
const headers = [
  { text: 'ID', value: 'id' },
  { text: 'IP Address', value: 'ip_address' },
  { text: 'CPU Usage', value: 'cpu_usage' },
  { text: 'Memory Usage', value: 'memory_usage' },
  { text: 'Status', value: 'status' },
];

const fetchServers = async () => {
  loading.value = true;
  try {
    const res = await axios.get('http://localhost:8000/api/servers');
    servers.value = res.data;
  } catch (e) {
    console.error(e);
  } finally {
    loading.value = false;
  }
};

onMounted(() => {
  fetchServers();
});
</script>

<style scoped>
/* component specific styles */
</style>