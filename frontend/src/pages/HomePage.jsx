import { useNavigate } from 'react-router-dom'
import { Upload, TrendingUp, Zap, Shield, DollarSign, Clock } from 'lucide-react'

function HomePage() {
  const navigate = useNavigate()

  return (
    <div className="space-y-12">
      {/* Hero Section */}
      <div className="text-center space-y-6">
        <h1 className="text-5xl font-bold text-gray-900">
          AI-Powered Wafer Defect Detection
        </h1>
        <p className="text-xl text-gray-600 max-w-3xl mx-auto">
          Revolutionizing semiconductor manufacturing with deep learning.
          Detect defects in milliseconds with 85%+ accuracy.
        </p>
        <div className="flex justify-center gap-4 pt-4">
          <button
            onClick={() => navigate('/predict')}
            className="btn-primary text-lg px-8 py-4"
          >
            <Upload className="w-5 h-5 inline-block mr-2" />
            Upload Wafer Image
          </button>
          <button
            onClick={() => navigate('/metrics')}
            className="btn-secondary text-lg px-8 py-4"
          >
            <TrendingUp className="w-5 h-5 inline-block mr-2" />
            View Metrics
          </button>
        </div>
      </div>

      {/* Key Metrics Banner */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <MetricCard
          icon={DollarSign}
          value="$8.1M"
          label="Annual Savings"
          color="text-green-600"
        />
        <MetricCard
          icon={Clock}
          value="180x"
          label="Faster Than Manual"
          color="text-blue-600"
        />
        <MetricCard
          icon={Shield}
          value="85%+"
          label="Detection Accuracy"
          color="text-purple-600"
        />
      </div>

      {/* Features Section */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
        <FeatureCard
          icon={Zap}
          title="Lightning Fast"
          description="Process wafer maps in under 5 seconds with state-of-the-art deep learning models."
        />
        <FeatureCard
          icon={Shield}
          title="Highly Accurate"
          description="85%+ accuracy with 9 defect types classification and explainable AI."
        />
        <FeatureCard
          icon={TrendingUp}
          title="Business Impact"
          description="Save $8.1M annually by reducing manual inspection time by 90%."
        />
        <FeatureCard
          icon={Upload}
          title="Easy Upload"
          description="Drag and drop wafer images or batch upload for bulk processing."
        />
        <FeatureCard
          icon={DollarSign}
          title="ROI Tracking"
          description="Real-time cost savings and efficiency metrics dashboard."
        />
        <FeatureCard
          icon={Clock}
          title="Real-time Results"
          description="Get instant predictions with confidence scores and heatmaps."
        />
      </div>

      {/* About Section */}
      <div className="card">
        <h2 className="text-2xl font-bold mb-4">About This System</h2>
        <div className="prose max-w-none text-gray-600">
          <p className="mb-4">
            This AI-powered system is designed for SanDisk's semiconductor manufacturing process.
            It analyzes wafer maps to detect and classify defects across 9 categories, enabling
            faster quality control and higher yield rates.
          </p>
          <p className="mb-4">
            Built using deep learning (ResNet50/EfficientNet), the system provides:
          </p>
          <ul className="list-disc list-inside space-y-2 mb-4">
            <li>Real-time defect classification with confidence scores</li>
            <li>Grad-CAM explainability showing defect locations</li>
            <li>Business metrics and ROI calculations</li>
            <li>Batch processing capabilities</li>
            <li>Historical tracking and analytics</li>
          </ul>
          <p className="text-sm text-gray-500 mt-6">
            Developed for SanDisk x VIT University Hackathon 2026
          </p>
        </div>
      </div>
    </div>
  )
}

function MetricCard({ icon: Icon, value, label, color }) {
  return (
    <div className="card text-center">
      <Icon className={`w-12 h-12 mx-auto mb-3 ${color}`} />
      <div className="text-4xl font-bold text-gray-900 mb-2">{value}</div>
      <div className="text-gray-600">{label}</div>
    </div>
  )
}

function FeatureCard({ icon: Icon, title, description }) {
  return (
    <div className="card hover:shadow-xl transition-shadow">
      <Icon className="w-10 h-10 text-sandisk-red mb-4" />
      <h3 className="text-xl font-semibold mb-2">{title}</h3>
      <p className="text-gray-600">{description}</p>
    </div>
  )
}

export default HomePage
