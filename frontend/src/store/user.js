import { defineStore } from 'pinia'
import api from '../api/axios'

export const useUserStore = defineStore('user', {
  state: () => ({ access: localStorage.getItem('access') || null, user: null }),
  getters: {
    isAuthenticated: (state) => !!state.access,
    role: (state) => state.user?.role || 'agent',
  },
  actions: {
    async login(username, password) {
      const { data } = await api.post('/auth/login/', { username, password })
      this.access = data.access
      localStorage.setItem('access', data.access)
      await this.fetchMe()
    },
    async fetchMe() {
      try {
        const { data } = await api.get('/users/me/')
        this.user = data
      } catch (e) {
        this.logout()
      }
    },
    logout() { this.access = null; this.user = null; localStorage.removeItem('access') }
  }
})
