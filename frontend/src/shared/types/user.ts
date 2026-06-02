export interface User {
    id: string
    email: string
    is_active: boolean
    is_superuser: boolean
    is_verified: boolean
    role: string
}

export interface LoginRequest {
    email: string
    password: string
}

export interface RegisterRequest {
    email: string
    password: string
}

export interface AuthResponse {
    access_token: string
    token_type: string
}
