import { apiRequest, setToken } from './client'
import { ENDPOINTS } from './endpoints'
import type { User, LoginRequest, RegisterRequest } from '@/shared/types/user'

export async function login(data: LoginRequest): Promise<string> {
    const formData = new URLSearchParams()
    formData.append('username', data.email)
    formData.append('password', data.password)

    const result = await apiRequest<{ access_token: string; token_type: string }>(
        ENDPOINTS.auth.login,
        {
            method: 'POST',
            body: formData,
            headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        },
    )

    setToken(result.access_token)
    return result.access_token
}

export async function register(data: RegisterRequest): Promise<User> {
    const user = await apiRequest<User>(ENDPOINTS.auth.register, {
        method: 'POST',
        body: JSON.stringify(data),
    })
    return user
}

export async function logout(): Promise<void> {
    try {
        await apiRequest<void>(ENDPOINTS.auth.logout, { method: 'POST' })
    } finally {
        setToken(null)
    }
}

export async function getMe(): Promise<User> {
    return apiRequest<User>(ENDPOINTS.users.me)
}

export async function verify(token: string): Promise<User> {
    return apiRequest<User>(ENDPOINTS.auth.verify, {
        method: 'POST',
        body: JSON.stringify({ token }),
    })
}
