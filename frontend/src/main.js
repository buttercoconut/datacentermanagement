import { createApp } from 'vue';
import App from './App.vue';
import axios from 'axios';

// Set base URL for axios to match backend proxy
axios.defaults.baseURL = process.env.NODE_ENV === 'production' ? '' : 'http://localhost:8000';

createApp(App).mount('#app');
