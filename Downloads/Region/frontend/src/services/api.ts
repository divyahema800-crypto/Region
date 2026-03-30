// API service with Axios for frontend
import axios from 'axios';

const API_BASE_URL = 'http://localhost:5000/api';

// Create axios instance
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor: Add JWT token to headers
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token');
    console.log('[API] Request:', config.method?.toUpperCase(), config.url, 'Token:', !!token);
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// Response interceptor: Handle 401 by clearing token and redirecting
api.interceptors.response.use(
  (response) => response,
  (error) => {
    console.error('[API] Response Error:', error.response?.status, error.response?.data);
    if (error.response?.status === 401) {
      localStorage.removeItem('access_token');
      localStorage.removeItem('user_id');
      localStorage.removeItem('email');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// Authentication API calls
export const login = async (email: string, password: string) => {
  const response = await api.post('/auth/login', { email, password });
  return response.data;
};

// Person API calls
export const addPerson = async (personData: {
  employee_id: string;
  display_name: string;
  region: string;
  manager_id: string;
  team: string;
}) => {
  const response = await api.post('/persons', personData);
  return response.data;
};

export const updatePerson = async (personId: number, personData: {
  employee_id: string;
  display_name: string;
  region: string;
  manager_id: string;
  team: string;
}) => {
  const response = await api.put(`/persons/${personId}`, personData);
  return response.data;
};

export const searchPersons = async (query: string) => {
  const response = await api.get('/persons/search', { params: { query } });
  return response.data;
};

export const getPersonsByRegion = async (region: string) => {
  const response = await api.get(`/persons/region/${region}`);
  return response.data;
};

export const getAllPersons = async (region?: string, page?: number, limit?: number) => {
  const params: any = {};
  if (region) params.region = region;
  if (page) params.page = page;
  if (limit) params.limit = limit;
  
  const response = await api.get('/persons', { params });
  return response.data;
};

export default api;
