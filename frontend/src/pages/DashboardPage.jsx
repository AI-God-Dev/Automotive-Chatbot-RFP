import { useState, useEffect } from 'react'
import { Car, MessageSquare, Users, TrendingUp } from 'lucide-react'
import api from '../services/api'
import { useAuthStore } from '../store/authStore'

function DashboardPage() {
  const [stats, setStats] = useState(null)
  const [conversations, setConversations] = useState([])
  const [loading, setLoading] = useState(true)
  const { user } = useAuthStore()

  useEffect(() => {
    loadData()
  }, [])

  const loadData = async () => {
    try {
      // Load conversations
      const convResponse = await api.get('/conversations/', { params: { limit: 10 } })
      setConversations(convResponse.data)

      // Load stats if admin
      if (user?.role === 'admin') {
        const statsResponse = await api.get('/analytics/stats', { params: { days: 7 } })
        setStats(statsResponse.data)
      }
    } catch (error) {
      console.error('Error loading dashboard data:', error)
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return (
      <div className="flex items-center justify-center h-full">
        <div className="text-gray-400">Loading dashboard...</div>
      </div>
    )
  }

  return (
    <div className="p-6 space-y-6">
      <h1 className="text-3xl font-bold text-white">Dashboard</h1>

      {user?.role === 'admin' && stats && (
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          <div className="bg-gray-800 rounded-lg p-6 border border-gray-700">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-gray-400 text-sm">Total Messages</p>
                <p className="text-2xl font-bold text-white mt-1">{stats.total_messages}</p>
              </div>
              <MessageSquare className="w-8 h-8 text-primary-500" />
            </div>
          </div>

          <div className="bg-gray-800 rounded-lg p-6 border border-gray-700">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-gray-400 text-sm">Conversations</p>
                <p className="text-2xl font-bold text-white mt-1">{stats.total_conversations}</p>
              </div>
              <Car className="w-8 h-8 text-primary-500" />
            </div>
          </div>

          <div className="bg-gray-800 rounded-lg p-6 border border-gray-700">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-gray-400 text-sm">New Users</p>
                <p className="text-2xl font-bold text-white mt-1">{stats.total_users}</p>
              </div>
              <Users className="w-8 h-8 text-primary-500" />
            </div>
          </div>

          <div className="bg-gray-800 rounded-lg p-6 border border-gray-700">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-gray-400 text-sm">Period</p>
                <p className="text-2xl font-bold text-white mt-1">{stats.period_days}d</p>
              </div>
              <TrendingUp className="w-8 h-8 text-primary-500" />
            </div>
          </div>
        </div>
      )}

      <div className="bg-gray-800 rounded-lg border border-gray-700">
        <div className="p-6 border-b border-gray-700">
          <h2 className="text-xl font-bold text-white">Recent Conversations</h2>
        </div>
        <div className="p-6">
          {conversations.length === 0 ? (
            <p className="text-gray-400">No conversations yet. Start chatting to see them here!</p>
          ) : (
            <div className="space-y-4">
              {conversations.map((conv) => (
                <div
                  key={conv.id}
                  className="bg-gray-700 rounded-lg p-4 hover:bg-gray-600 transition-colors"
                >
                  <div className="flex items-center justify-between">
                    <div>
                      <p className="text-white font-semibold">
                        {conv.title || `Conversation ${conv.id.slice(0, 8)}`}
                      </p>
                      <p className="text-gray-400 text-sm mt-1">
                        {conv.message_count} messages • {new Date(conv.updated_at).toLocaleDateString()}
                      </p>
                    </div>
                    <MessageSquare className="w-5 h-5 text-gray-400" />
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

export default DashboardPage

