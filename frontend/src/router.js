import { createRouter, createWebHistory } from 'vue-router';
import ServerDashboard from '@/components/ServerDashboard.vue';
import NetworkDashboard from '@/components/NetworkDashboard.vue';

const routes = [
  { path: '/', redirect: '/servers' },
  { path: '/servers', component: ServerDashboard },
  { path: '/networks', component: NetworkDashboard },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;