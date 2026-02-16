import { useState, useEffect } from 'react'
import { History as HistoryIcon, Loader2, AlertCircle, Trash2, RefreshCw } from 'lucide-react'
import { waferAPI } from '../services/api'

function HistoryPage() {
  const [history, setHistory] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    fetchHistory()
  }, [])

  const fetchHistory = async () => {
    setLoading(true)
    try {
      const data = await waferAPI.getHistory(100)
      setHistory(data.history || [])
      setError(null)
    } catch (err) {
      setError('Failed to load history')
    } finally {
      setLoading(false)
    }
  }

  const handleClearHistory = async () => {
    if (!confirm('Are you sure you want to clear all prediction history?')) {
      return
    }

    try {
      await waferAPI.clearHistory()
      setHistory([])
    } catch (err) {
      setError('Failed to clear history')
    }
  }

  const getSeverityBadge = (severity) => {
    const colors = {
      'None': 'bg-green-100 text-green-800',
      'Low': 'bg-blue-100 text-blue-800',
      'Medium': 'bg-yellow-100 text-yellow-800',
      'High': 'bg-orange-100 text-orange-800',
      'Critical': 'bg-red-100 text-red-800'
    }
    return colors[severity] || colors['Low']
  }

  if (loading) {
    return (
      <div className="flex items-center justify-center py-20">
        <Loader2 className="w-8 h-8 animate-spin text-sandisk-blue" />
      </div>
    )
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-4xl font-bold text-gray-900">Prediction History</h1>
          <p className="text-gray-600 mt-2">
            {history.length} prediction{history.length !== 1 ? 's' : ''} recorded
          </p>
        </div>
        <div className="flex space-x-3">
          <button
            onClick={fetchHistory}
            className="btn-secondary flex items-center"
          >
            <RefreshCw className="w-4 h-4 mr-2" />
            Refresh
          </button>
          <button
            onClick={handleClearHistory}
            className="btn-secondary text-red-600 hover:bg-red-50 flex items-center"
            disabled={history.length === 0}
          >
            <Trash2 className="w-4 h-4 mr-2" />
            Clear History
          </button>
        </div>
      </div>

      {error && (
        <div className="card bg-red-50 border-red-200">
          <div className="flex items-center text-red-800">
            <AlertCircle className="w-5 h-5 mr-3" />
            <p>{error}</p>
          </div>
        </div>
      )}

      {history.length === 0 ? (
        <div className="card text-center py-12">
          <HistoryIcon className="w-16 h-16 mx-auto text-gray-300 mb-4" />
          <h3 className="text-xl font-semibold text-gray-500 mb-2">No predictions yet</h3>
          <p className="text-gray-400">Upload a wafer image to get started</p>
        </div>
      ) : (
        <div className="card overflow-hidden">
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead className="bg-gray-50 border-b border-gray-200">
                <tr>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Filename
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Defect Type
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Confidence
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Severity
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Time
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Timestamp
                  </th>
                </tr>
              </thead>
              <tbody className="bg-white divide-y divide-gray-200">
                {history.slice().reverse().map((prediction, index) => (
                  <tr key={index} className="hover:bg-gray-50">
                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                      {prediction.filename || 'Unknown'}
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap">
                      <span className="font-medium text-gray-900">
                        {prediction.predicted_class}
                      </span>
                      {prediction.is_defective && (
                        <span className="ml-2 text-red-600">⚠️</span>
                      )}
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap">
                      <div className="flex items-center">
                        <div className="w-16 bg-gray-200 rounded-full h-2 mr-2">
                          <div
                            className="bg-sandisk-blue h-2 rounded-full"
                            style={{ width: `${prediction.confidence * 100}%` }}
                          />
                        </div>
                        <span className="text-sm text-gray-900">
                          {(prediction.confidence * 100).toFixed(1)}%
                        </span>
                      </div>
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap">
                      <span className={`px-2 py-1 text-xs font-semibold rounded-full ${getSeverityBadge(prediction.severity)}`}>
                        {prediction.severity}
                      </span>
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                      {prediction.inference_time_ms?.toFixed(0)} ms
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                      {new Date(prediction.timestamp).toLocaleString()}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {/* Summary Stats */}
      {history.length > 0 && (
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          <StatCard
            label="Total Predictions"
            value={history.length}
          />
          <StatCard
            label="Defects Found"
            value={history.filter(p => p.is_defective).length}
          />
          <StatCard
            label="Avg Confidence"
            value={`${(history.reduce((sum, p) => sum + p.confidence, 0) / history.length * 100).toFixed(1)}%`}
          />
          <StatCard
            label="Avg Time"
            value={`${(history.reduce((sum, p) => sum + (p.inference_time_ms || 0), 0) / history.length).toFixed(0)} ms`}
          />
        </div>
      )}
    </div>
  )
}

function StatCard({ label, value }) {
  return (
    <div className="card text-center">
      <div className="text-3xl font-bold text-gray-900 mb-1">{value}</div>
      <div className="text-sm text-gray-600">{label}</div>
    </div>
  )
}

export default HistoryPage
