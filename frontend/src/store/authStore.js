import { create } from 'zustand'
import { persist } from 'zustand/middleware'
import { api } from '../services/api'

const useAuthStore = create(
  persist(
    (set) => ({
      user: null,
      token: null,
      isAuthenticated: false,

      login: async (username, password) => {
        try {
          const response = await api.post('/auth/login', new URLSearchParams({
            username,
            password,
          }), {
            headers: {
              'Content-Type': 'application/x-www-form-urlencoded',
            },
          })

          const { access_token, user } = response.data
          
          set({
            token: access_token,
            user,
            isAuthenticated: true,
          })

          // Set token in API client
          api.defaults.headers.common['Authorization'] = `Bearer ${access_token}`

          return { success: true }
        } catch (error) {
          return {
            success: false,
            error: error.response?.data?.detail || 'Login failed',
          }
        }
      },

      register: async (userData) => {
        try {
          const response = await api.post('/auth/register', userData)
          const { access_token, user } = response.data
          
          set({
            token: access_token,
            user,
            isAuthenticated: true,
          })

          api.defaults.headers.common['Authorization'] = `Bearer ${access_token}`
          return { success: true }
        } catch (error) {
          return {
            success: false,
            error: error.response?.data?.detail || 'Registration failed',
          }
        }
      },

      logout: () => {
        set({
          user: null,
          token: null,
          isAuthenticated: false,
        })
        delete api.defaults.headers.common['Authorization']
      },

      setUser: (user) => set({ user }),
    }),
    {
      name: 'auth-storage',
      partialize: (state) => ({
        token: state.token,
        user: state.user,
        isAuthenticated: state.isAuthenticated,
      }),
    }
  )
)

// Initialize token in API client if it exists
const token = useAuthStore.getState().token
if (token) {
  api.defaults.headers.common['Authorization'] = `Bearer ${token}`
}

export default useAuthStore

