import { useCallback } from 'react';
import * as api from '../services/api';

interface AuthState {
  isAuthenticated: boolean;
  userId: number | null;
  email: string | null;
  loading: boolean;
  error: string | null;
}

export const useAuth = () => {
  // Get auth state from localStorage
  const getAuthState = useCallback((): AuthState => {
    const token = localStorage.getItem('access_token');
    const userId = localStorage.getItem('user_id');
    const email = localStorage.getItem('email');
    
    return {
      isAuthenticated: !!token,
      userId: userId ? parseInt(userId, 10) : null,
      email: email,
      loading: false,
      error: null,
    };
  }, []);

  // Login function
  const login = useCallback(async (email: string, password: string) => {
    try {
      const response = await api.login(email, password);
      localStorage.setItem('access_token', response.access_token);
      localStorage.setItem('user_id', response.user_id.toString());
      localStorage.setItem('email', response.email);
      return { success: true, data: response };
    } catch (error: any) {
      const errorMessage = error.response?.data?.error || 'Login failed';
      return { success: false, error: errorMessage };
    }
  }, []);

  // Logout function
  const logout = useCallback(() => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('user_id');
    localStorage.removeItem('email');
  }, []);

  // Get token
  const getToken = useCallback((): string | null => {
    return localStorage.getItem('access_token');
  }, []);

  return {
    ...getAuthState(),
    login,
    logout,
    getToken,
  };
};
