<template>
  <v-container fluid>
    <v-row>
      <v-col cols="12">
        <h1>Network Dashboard</h1>
        <v-data-table
          :headers="headers"
          :items="networks"
          :loading="loading"
          class="elevation-1"
        >
          <template #item.bandwidth_usage="{ item }">
            <v-progress-linear
              :value="item.bandwidth_usage"
              height="10"
              color="primary"
            />
            <span>{{ item.bandwidth_usage }}%</span>
          </template>
        </v-data-table>
      </v-col>
    </v-row>
  </v-container>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import axios from 'axios';

const networks = ref([]);
const loading = ref(false);
const headers = [
  { text: 'ID', value: 'id' },
  { text: 'Name', value: 'name' },
  { text: 'Bandwidth Usage', value: 'bandwidth_usage' },
  { text: 'Status', value: 'status' },
];

const fetchNetworks = async () => {
  loading.value = true;
  try {
    const res = await axios.get('http://localhost:8000/api/networks');
    networks.value = res.data;
  } catch (e) {
    console.error(e);
  } finally {
    loading.value = false;
  }
};

onMounted(() => {
  fetchNetworks();
});
</script>

<style scoped>
/* component specific styles */
</style>