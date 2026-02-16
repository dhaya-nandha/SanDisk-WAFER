import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom'
import { Activity, Home, BarChart3, History } from 'lucide-react'
import HomePage from './pages/HomePage'
import PredictPage from './pages/PredictPage'
import MetricsPage from './pages/MetricsPage'
import HistoryPage from './pages/HistoryPage'

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gray-50">
        {/* Navigation Bar */}
        <nav className="bg-white shadow-md border-b border-gray-200">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="flex justify-between items-center h-16">
              {/* Logo */}
              <div className="flex items-center space-x-3">
                <div className="w-10 h-10 bg-sandisk-red rounded-lg flex items-center justify-center">
                  <Activity className="w-6 h-6 text-white" />
                </div>
                <div>
                  <h1 className="text-xl font-bold text-gray-900">
                    SanDisk Wafer Intelligence
                  </h1>
                  <p className="text-xs text-gray-500">AI-Powered Defect Detection</p>
                </div>
              </div>

              {/* Navigation Links */}
              <div className="flex space-x-1">
                <NavLink to="/" icon={Home}>Home</NavLink>
                <NavLink to="/predict" icon={Activity}>Predict</NavLink>
                <NavLink to="/metrics" icon={BarChart3}>Metrics</NavLink>
                <NavLink to="/history" icon={History}>History</NavLink>
              </div>
            </div>
          </div>
        </nav>

        {/* Main Content */}
        <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <Routes>
            <Route path="/" element={<HomePage />} />
            <Route path="/predict" element={<PredictPage />} />
            <Route path="/metrics" element={<MetricsPage />} />
            <Route path="/history" element={<HistoryPage />} />
          </Routes>
        </main>

        {/* Footer */}
        <footer className="bg-white border-t border-gray-200 mt-12">
          <div className="max-w-7xl mx-auto px-4 py-6 text-center text-sm text-gray-500">
            <p>SanDisk Hackathon 2026 | Team Project | VIT University</p>
            <p className="mt-1">AI-Powered Wafer Defect Detection System</p>
          </div>
        </footer>
      </div>
    </Router>
  )
}

function NavLink({ to, icon: Icon, children }) {
  return (
    <Link
      to={to}
      className="flex items-center space-x-2 px-4 py-2 rounded-lg text-gray-700 hover:bg-gray-100 transition-colors"
    >
      <Icon className="w-4 h-4" />
      <span className="font-medium">{children}</span>
    </Link>
  )
}

export default App
