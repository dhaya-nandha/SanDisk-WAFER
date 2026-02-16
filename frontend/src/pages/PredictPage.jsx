import { useState } from 'react'
import { Upload, Loader2, AlertCircle, CheckCircle2, Image as ImageIcon } from 'lucide-react'
import { waferAPI } from '../services/api'

function PredictPage() {
  const [file, setFile] = useState(null)
  const [preview, setPreview] = useState(null)
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState(null)

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0]
    if (selectedFile) {
      setFile(selectedFile)
      setResult(null)
      setError(null)
      
      // Create preview
      const reader = new FileReader()
      reader.onloadend = () => {
        setPreview(reader.result)
      }
      reader.readAsDataURL(selectedFile)
    }
  }

  const handleDrop = (e) => {
    e.preventDefault()
    const droppedFile = e.dataTransfer.files[0]
    if (droppedFile && droppedFile.type.startsWith('image/')) {
      setFile(droppedFile)
      setResult(null)
      setError(null)
      
      const reader = new FileReader()
      reader.onloadend = () => {
        setPreview(reader.result)
      }
      reader.readAsDataURL(droppedFile)
    }
  }

  const handleDragOver = (e) => {
    e.preventDefault()
  }

  const handlePredict = async () => {
    if (!file) {
      setError('Please select a file first')
      return
    }

    setLoading(true)
    setError(null)

    try {
      const response = await waferAPI.predictDefect(file)
      setResult(response)
    } catch (err) {
      setError(err.response?.data?.detail || 'Prediction failed. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  const getSeverityColor = (severity) => {
    const colors = {
      'None': 'text-green-600 bg-green-50 border-green-200',
      'Low': 'text-blue-600 bg-blue-50 border-blue-200',
      'Medium': 'text-yellow-600 bg-yellow-50 border-yellow-200',
      'High': 'text-orange-600 bg-orange-50 border-orange-200',
      'Critical': 'text-red-600 bg-red-50 border-red-200'
    }
    return colors[severity] || colors['Low']
  }

  return (
    <div className="max-w-6xl mx-auto space-y-8">
      <div className="text-center">
        <h1 className="text-4xl font-bold text-gray-900 mb-2">Defect Detection</h1>
        <p className="text-gray-600">Upload a wafer map image for AI-powered defect analysis</p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        {/* Upload Section */}
        <div className="space-y-6">
          <div className="card">
            <h2 className="text-xl font-semibold mb-4">Upload Wafer Image</h2>
            
            {/* Drop Zone */}
            <div
              onDrop={handleDrop}
              onDragOver={handleDragOver}
              className="border-2 border-dashed border-gray-300 rounded-lg p-8 text-center hover:border-sandisk-blue transition-colors cursor-pointer"
            >
              <input
                type="file"
                accept="image/*"
                onChange={handleFileChange}
                className="hidden"
                id="file-upload"
              />
              <label htmlFor="file-upload" className="cursor-pointer">
                <Upload className="w-12 h-12 mx-auto text-gray-400 mb-4" />
                <p className="text-gray-600 mb-2">
                  Drop wafer image here or click to browse
                </p>
                <p className="text-sm text-gray-400">
                  Supports: PNG, JPG, JPEG (max 10MB)
                </p>
              </label>
            </div>

            {/* Preview */}
            {preview && (
              <div className="mt-6">
                <h3 className="text-sm font-medium text-gray-700 mb-2">Preview</h3>
                <div className="border border-gray-200 rounded-lg p-4 bg-gray-50">
                  <img
                    src={preview}
                    alt="Wafer preview"
                    className="max-w-full h-auto mx-auto"
                    style={{ maxHeight: '300px' }}
                  />
                  <p className="text-sm text-gray-500 mt-2 text-center">
                    {file?.name}
                  </p>
                </div>
              </div>
            )}

            {/* Predict Button */}
            <button
              onClick={handlePredict}
              disabled={!file || loading}
              className="w-full btn-primary mt-6 flex items-center justify-center"
            >
              {loading ? (
                <>
                  <Loader2 className="w-5 h-5 mr-2 animate-spin" />
                  Analyzing...
                </>
              ) : (
                <>
                  <ImageIcon className="w-5 h-5 mr-2" />
                  Analyze Defects
                </>
              )}
            </button>

            {/* Error Message */}
            {error && (
              <div className="mt-4 p-4 bg-red-50 border border-red-200 rounded-lg flex items-start">
                <AlertCircle className="w-5 h-5 text-red-600 mt-0.5 mr-3 flex-shrink-0" />
                <p className="text-red-800 text-sm">{error}</p>
              </div>
            )}
          </div>
        </div>

        {/* Results Section */}
        <div className="space-y-6">
          {result ? (
            <>
              {/* Main Result */}
              <div className="card">
                <div className="flex items-start justify-between mb-4">
                  <h2 className="text-xl font-semibold">Detection Result</h2>
                  <CheckCircle2 className="w-6 h-6 text-green-600" />
                </div>

                <div className="space-y-4">
                  {/* Predicted Class */}
                  <div>
                    <label className="text-sm text-gray-500">Defect Type</label>
                    <div className="text-3xl font-bold text-gray-900 mt-1">
                      {result.predicted_class}
                    </div>
                  </div>

                  {/* Confidence */}
                  <div>
                    <label className="text-sm text-gray-500">Confidence</label>
                    <div className="flex items-center mt-1">
                      <div className="flex-1 bg-gray-200 rounded-full h-3">
                        <div
                          className="bg-sandisk-blue h-3 rounded-full transition-all"
                          style={{ width: `${result.confidence * 100}%` }}
                        />
                      </div>
                      <span className="ml-3 text-lg font-semibold text-gray-900">
                        {(result.confidence * 100).toFixed(1)}%
                      </span>
                    </div>
                  </div>

                  {/* Severity */}
                  <div>
                    <label className="text-sm text-gray-500">Severity Level</label>
                    <div className={`inline-block px-4 py-2 rounded-lg border mt-1 font-semibold ${getSeverityColor(result.severity)}`}>
                      {result.severity}
                    </div>
                  </div>

                  {/* Inference Time */}
                  <div>
                    <label className="text-sm text-gray-500">Processing Time</label>
                    <div className="text-lg font-medium text-gray-900 mt-1">
                      {result.inference_time_ms.toFixed(0)} ms
                    </div>
                  </div>

                  {/* Status */}
                  <div>
                    <label className="text-sm text-gray-500">Status</label>
                    <div className="text-lg font-medium mt-1">
                      {result.is_defective ? (
                        <span className="text-red-600">⚠️ Defective</span>
                      ) : (
                        <span className="text-green-600">✓ Normal</span>
                      )}
                    </div>
                  </div>
                </div>
              </div>

              {/* Grad-CAM Heatmap */}
              {result.gradcam_image && (
                <div className="card">
                  <h3 className="text-lg font-semibold mb-3">Defect Localization (Grad-CAM)</h3>
                  <div className="border border-gray-200 rounded-lg p-4 bg-gray-50">
                    <img
                      src={result.gradcam_image}
                      alt="Grad-CAM heatmap"
                      className="max-w-full h-auto mx-auto"
                      style={{ maxHeight: '300px' }}
                    />
                  </div>
                  <p className="text-sm text-gray-500 mt-2">
                    Red areas indicate regions contributing most to the prediction
                  </p>
                </div>
              )}

              {/* Class Probabilities */}
              <div className="card">
                <h3 className="text-lg font-semibold mb-3">All Class Probabilities</h3>
                <div className="space-y-2">
                  {Object.entries(result.class_probabilities || {})
                    .sort((a, b) => b[1] - a[1])
                    .slice(0, 5)
                    .map(([className, prob]) => (
                      <div key={className} className="flex items-center">
                        <div className="w-24 text-sm text-gray-600">{className}</div>
                        <div className="flex-1 bg-gray-200 rounded-full h-2 mx-3">
                          <div
                            className="bg-sandisk-blue h-2 rounded-full"
                            style={{ width: `${prob * 100}%` }}
                          />
                        </div>
                        <div className="w-16 text-sm text-gray-900 text-right">
                          {(prob * 100).toFixed(1)}%
                        </div>
                      </div>
                    ))}
                </div>
              </div>
            </>
          ) : (
            <div className="card text-center text-gray-400 py-12">
              <ImageIcon className="w-16 h-16 mx-auto mb-4 opacity-50" />
              <p>Upload an image to see results</p>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

export default PredictPage
