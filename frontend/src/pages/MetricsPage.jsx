import { useState, useEffect } from 'react'
import { DollarSign, Clock, TrendingUp, Loader2, AlertCircle } from 'lucide-react'
import { waferAPI } from '../services/api'

function MetricsPage() {
  const [metrics, setMetrics] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    fetchMetrics()
  }, [])

  const fetchMetrics = async () => {
    setLoading(true)
    try {
      const data = await waferAPI.getMetrics()
      setMetrics(data)
      setError(null)
    } catch (err) {
      setError('Failed to load metrics')
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return (
      <div className="flex items-center justify-center py-20">
        <Loader2 className="w-8 h-8 animate-spin text-sandisk-blue" />
      </div>
    )
  }

  if (error) {
    return (
      <div className="card max-w-2xl mx-auto">
        <div className="flex items-center text-red-600">
          <AlertCircle className="w-6 h-6 mr-3" />
          <p>{error}</p>
        </div>
      </div>
    )
  }

  const roi = metrics?.roi_summary || {}
  const timeSavings = metrics?.time_savings || {}
  const costSavings = metrics?.cost_savings || {}
  const yieldImprovement = metrics?.yield_improvement || {}

  return (
    <div className="space-y-8">
      <div className="text-center">
        <h1 className="text-4xl font-bold text-gray-900 mb-2">Business Metrics</h1>
        <p className="text-gray-600">Real-time ROI and performance analytics</p>
      </div>

      {/* Key Metrics Banner */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <MetricCard
          icon={DollarSign}
          title="Total Annual Savings"
          value={`$${(roi.total_savings || 0).toLocaleString()}`}
          subtitle="Combined savings"
          color="bg-green-500"
        />
        <MetricCard
          icon={Clock}
          title="Time Speedup"
          value={`${timeSavings.speedup_factor || 0}x`}
          subtitle={`${timeSavings.time_saved_percentage || 0}% faster`}
          color="bg-blue-500"
        />
        <MetricCard
          icon={TrendingUp}
          title="Cost Reduction"
          value={`${costSavings.cost_reduction_percentage || 0}%`}
          subtitle="Inspection efficiency"
          color="bg-purple-500"
        />
      </div>

      {/* Detailed Metrics */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Cost Savings */}
        <div className="card">
          <h2 className="text-xl font-semibold mb-4 flex items-center">
            <DollarSign className="w-6 h-6 mr-2 text-green-600" />
            Cost Savings Breakdown
          </h2>
          <div className="space-y-3">
            <MetricRow
              label="Monthly Manual Cost"
              value={`$${(costSavings.monthly_manual_cost || 0).toLocaleString()}`}
            />
            <MetricRow
              label="Monthly AI Cost"
              value={`$${(costSavings.monthly_ai_cost || 0).toLocaleString()}`}
              highlight="text-green-600"
            />
            <MetricRow
              label="Monthly Savings"
              value={`$${(costSavings.monthly_savings || 0).toLocaleString()}`}
              highlight="text-green-600 font-bold"
            />
            <div className="border-t border-gray-200 pt-3">
              <MetricRow
                label="Annual Savings (Inspection)"
                value={`$${(costSavings.annual_savings || 0).toLocaleString()}`}
                highlight="text-green-600 font-bold text-lg"
              />
            </div>
          </div>
        </div>

        {/* Time Savings */}
        <div className="card">
          <h2 className="text-xl font-semibold mb-4 flex items-center">
            <Clock className="w-6 h-6 mr-2 text-blue-600" />
            Time Efficiency
          </h2>
          <div className="space-y-3">
            <MetricRow
              label="Manual Inspection Time"
              value={`${timeSavings.manual_inspection_time_sec || 0} sec/wafer`}
            />
            <MetricRow
              label="AI Inspection Time"
              value={`${timeSavings.ai_inspection_time_sec || 0} sec/wafer`}
              highlight="text-blue-600"
            />
            <MetricRow
              label="Time Saved Per Wafer"
              value={`${timeSavings.time_saved_per_wafer_sec || 0} sec`}
              highlight="text-blue-600"
            />
            <div className="border-t border-gray-200 pt-3">
              <MetricRow
                label="Speedup Factor"
                value={`${timeSavings.speedup_factor || 0}x faster`}
                highlight="text-blue-600 font-bold text-lg"
              />
            </div>
          </div>
        </div>

        {/* Yield Improvement */}
        <div className="card">
          <h2 className="text-xl font-semibold mb-4 flex items-center">
            <TrendingUp className="w-6 h-6 mr-2 text-purple-600" />
            Yield Improvement
          </h2>
          <div className="space-y-3">
            <MetricRow
              label="Wafers Saved/Month"
              value={(yieldImprovement.wafers_saved_per_month || 0).toFixed(0)}
            />
            <MetricRow
              label="Monthly Yield Savings"
              value={`$${(yieldImprovement.cost_savings_from_yield_monthly || 0).toLocaleString()}`}
              highlight="text-purple-600"
            />
            <div className="border-t border-gray-200 pt-3">
              <MetricRow
                label="Annual Yield Savings"
                value={`$${(yieldImprovement.cost_savings_from_yield_annual || 0).toLocaleString()}`}
                highlight="text-purple-600 font-bold text-lg"
              />
            </div>
          </div>
        </div>

        {/* ROI Summary */}
        <div className="card">
          <h2 className="text-xl font-semibold mb-4">ROI Summary</h2>
          <div className="space-y-3">
            <MetricRow
              label="Inspection Cost Savings"
              value={`$${(roi.inspection_cost_savings || 0).toLocaleString()}/year`}
            />
            <MetricRow
              label="Yield Improvement Savings"
              value={`$${(roi.yield_improvement_savings || 0).toLocaleString()}/year`}
            />
            <div className="border-t border-gray-200 pt-3">
              <MetricRow
                label="Total Annual Savings"
                value={`$${(roi.total_savings || 0).toLocaleString()}`}
                highlight="text-sandisk-red font-bold text-2xl"
              />
            </div>
            <div className="mt-4 p-4 bg-green-50 rounded-lg border border-green-200">
              <p className="text-sm text-green-800">
                <strong>Payback Period:</strong> {roi.payback_period_months || '< 1 month'}
              </p>
            </div>
          </div>
        </div>
      </div>

      {/* Detection Stats */}
      {metrics?.detection_metrics && (
        <div className="card">
          <h2 className="text-xl font-semibold mb-4">Detection Statistics</h2>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <StatBox
              label="Total Inspections"
              value={metrics.detection_metrics.total_inspections || 0}
            />
            <StatBox
              label="Defects Detected"
              value={metrics.detection_metrics.defects_detected || 0}
            />
            <StatBox
              label="Defect Rate"
              value={`${(metrics.detection_metrics.defect_rate_percentage || 0).toFixed(1)}%`}
            />
            <StatBox
              label="Avg Confidence"
              value={`${(metrics.detection_metrics.average_confidence * 100 || 0).toFixed(1)}%`}
            />
          </div>
        </div>
      )}

      {/* Info Message */}
      {metrics?.message && (
        <div className="card bg-blue-50 border-blue-200">
          <p className="text-blue-800">{metrics.message}</p>
        </div>
      )}
    </div>
  )
}

function MetricCard({ icon: Icon, title, value, subtitle, color }) {
  return (
    <div className="card">
      <div className="flex items-center justify-between mb-2">
        <h3 className="text-sm font-medium text-gray-600">{title}</h3>
        <div className={`w-10 h-10 ${color} rounded-lg flex items-center justify-center`}>
          <Icon className="w-6 h-6 text-white" />
        </div>
      </div>
      <div className="text-3xl font-bold text-gray-900 mb-1">{value}</div>
      <div className="text-sm text-gray-500">{subtitle}</div>
    </div>
  )
}

function MetricRow({ label, value, highlight = 'text-gray-900' }) {
  return (
    <div className="flex justify-between items-center">
      <span className="text-gray-600">{label}</span>
      <span className={highlight}>{value}</span>
    </div>
  )
}

function StatBox({ label, value }) {
  return (
    <div className="text-center p-4 bg-gray-50 rounded-lg">
      <div className="text-2xl font-bold text-gray-900">{value}</div>
      <div className="text-sm text-gray-600 mt-1">{label}</div>
    </div>
  )
}

export default MetricsPage
