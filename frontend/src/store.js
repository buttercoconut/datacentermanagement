import { createStore } from 'vuex';

export default createStore({
  state: {
    servers: [],
    networks: [],
  },
  mutations: {
    setServers(state, servers) {
      state.servers = servers;
    },
    setNetworks(state, networks) {
      state.networks = networks;
    },
  },
  actions: {
    fetchServers({ commit }) {
      // placeholder for API call
      commit('setServers', []);
    },
    fetchNetworks({ commit }) {
      commit('setNetworks', []);
    },
  },
});