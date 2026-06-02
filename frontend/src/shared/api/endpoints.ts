const API_BASE = import.meta.env.VITE_API_BASE ?? ''

export const ENDPOINTS = {
    auth: {
        login: `${API_BASE}/api/v1/auth/jwt/login`,
        register: `${API_BASE}/api/v1/auth/register`,
        logout: `${API_BASE}/api/v1/auth/jwt/logout`,
        forgotPassword: `${API_BASE}/api/v1/auth/forgot-password`,
        resetPassword: `${API_BASE}/api/v1/auth/reset-password`,
        requestVerify: `${API_BASE}/api/v1/auth/request-verify-token`,
        verify: `${API_BASE}/api/v1/auth/verify`,
    },
    users: {
        me: `${API_BASE}/api/v1/users/me`,
    },
    customers: {
        me: `${API_BASE}/api/v1/customers/me`,
    },
}
