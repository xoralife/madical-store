import axios, { AxiosError, AxiosInstance } from 'axios';
import { TokenResponse, HTTPValidationError, ValidationError } from '@/types';

const API_BASE_URL = 'http://127.0.0.1:8000';

class APIClient {
  private axiosInstance: AxiosInstance;

  constructor() {
    this.axiosInstance = axios.create({
      baseURL: API_BASE_URL,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    // Request interceptor: Add auth token
    this.axiosInstance.interceptors.request.use(
      (config) => {
        const token = localStorage.getItem('access_token');
        if (token) {
          config.headers.Authorization = `Bearer ${token}`;
        }
        return config;
      },
      (error) => Promise.reject(error)
    );

    // Response interceptor: Handle errors
    this.axiosInstance.interceptors.response.use(
      (response) => response,
      (error: AxiosError) => {
        if (error.response?.status === 401) {
          // Clear token and redirect to login
          localStorage.removeItem('access_token');
          localStorage.removeItem('user');
          window.location.href = '/login';
        }
        return Promise.reject(error);
      }
    );
  }

  // Auth endpoints
  register(data: {
    username: string;
    email: string;
    password: string;
    role: string;
  }) {
    return this.axiosInstance.post('/auth/register', data);
  }

  login(data: { email: string; password: string }) {
    return this.axiosInstance.post<TokenResponse>('/auth/login', data);
  }

  // Medicine endpoints
  getMedicines() {
    return this.axiosInstance.get('/medicines/');
  }

  addMedicine(data: {
    name: string;
    description?: string | null;
    price: number;
    quantity?: number;
    expiry_date?: string | null;
  }) {
    return this.axiosInstance.post('/medicines/', data);
  }

  updateMedicine(
    id: number,
    data: {
      name?: string | null;
      description?: string | null;
      price?: number | null;
      quantity?: number | null;
      expiry_date?: string | null;
    }
  ) {
    return this.axiosInstance.put(`/medicines/${id}`, data);
  }

  // Sales endpoints
  getSales() {
    return this.axiosInstance.get('/sales/');
  }

  makeSale(data: { medicine_id: number; quantity_sold: number }) {
    return this.axiosInstance.post('/sales/', data);
  }

  // Helper to parse validation errors
  parseValidationErrors(error: unknown): Record<string, string> {
    if (error instanceof AxiosError) {
      if (error.response?.status === 422) {
        const data = error.response.data as HTTPValidationError;
        const errors: Record<string, string> = {};
        if (data.detail && Array.isArray(data.detail)) {
          data.detail.forEach((err: ValidationError) => {
            const field =
              err.loc && err.loc.length > 1 ? String(err.loc[1]) : 'general';
            errors[field] = err.msg;
          });
        }
        return errors;
      }
    }
    return { general: 'An error occurred. Please try again.' };
  }
}

export const apiClient = new APIClient();
