// API Request/Response types

export interface MedicineCreate {
  name: string;
  description?: string | null;
  price: number;
  quantity?: number; // default 0
  expiry_date?: string | null; // "YYYY-MM-DD"
}

export interface MedicineResponse {
  id: number;
  name: string;
  description: string | null;
  price: number;
  quantity: number;
  expiry_date: string | null;
}

export interface MedicineUpdate {
  name?: string | null;
  description?: string | null;
  price?: number | null;
  quantity?: number | null;
  expiry_date?: string | null;
}

export interface SaleCreate {
  medicine_id: number;
  quantity_sold: number;
}

export interface SaleResponse {
  id: number;
  medicine_id: number;
  user_id: number;
  quantity_sold: number;
  total_price: number;
  sale_date: string; // ISO datetime
}

export interface UserCreate {
  username: string;
  email: string;
  password: string;
  role: string;
}

export interface UserLogin {
  username: string;
  password: string;
}

export interface UserResponse {
  id: number;
  username: string;
  email: string;
  role_name: string[];
}

export interface TokenResponse {
  access_token: string;
  token_type: string; // "bearer"
}

export interface ValidationError {
  msg: string;
  type: string;
  loc: Array<string | number>;
}

export interface HTTPValidationError {
  detail: ValidationError[];
}

// App state types

export interface AuthState {
  token: string | null;
  user: UserResponse | null;
  isLoading: boolean;
  error: string | null;
}

export interface Medicine extends MedicineResponse {
  // Indexed for easier lookups in cart/sales
}

export interface Sale extends SaleResponse {
  medicineName?: string;
}

export interface CartItem {
  medicine_id: number;
  quantity_sold: number;
  total_price?: number;
}
