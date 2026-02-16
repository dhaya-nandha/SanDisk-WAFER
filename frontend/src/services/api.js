import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 30000, // 30 seconds
});

export const waferAPI = {
  // Health check
  healthCheck: async () => {
    const response = await api.get('/health');
    return response.data;
  },

  // Single prediction
  predictDefect: async (file) => {
    const formData = new FormData();
    formData.append('file', file);
    
    const response = await api.post('/predict', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    
    return response.data;
  },

  // Batch prediction
  predictBatch: async (files) => {
    const formData = new FormData();
    files.forEach((file) => {
      formData.append('files', file);
    });
    
    const response = await api.post('/predict-batch', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    
    return response.data;
  },

  // Get prediction history
  getHistory: async (limit = 50) => {
    const response = await api.get('/history', {
      params: { limit },
    });
    return response.data;
  },

  // Get business metrics
  getMetrics: async () => {
    const response = await api.get('/metrics');
    return response.data;
  },

  // Get statistics
  getStatistics: async () => {
    const response = await api.get('/stats');
    return response.data;
  },

  // Clear history
  clearHistory: async () => {
    const response = await api.delete('/history');
    return response.data;
  },

  // Get defect classes
  getClasses: async () => {
    const response = await api.get('/classes');
    return response.data;
  },
};

export default api;
