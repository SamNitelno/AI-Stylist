import { createContext, useContext, useState, useEffect, useCallback, type ReactNode } from 'react'
import type { User, LoginRequest, RegisterRequest } from '@/shared/types/user'
import { getToken, setToken as saveToken } from '@/shared/api/client'
import * as authApi from '@/shared/api/auth'

interface AuthContextValue {
    user: User | null
    isLoading: boolean
    isAuthenticated: boolean
    login: (data: LoginRequest) => Promise<void>
    register: (data: RegisterRequest) => Promise<void>
    logout: () => Promise<void>
}

const AuthContext = createContext<AuthContextValue | null>(null)

export function AuthProvider({ children }: { children: ReactNode }) {
    const [user, setUser] = useState<User | null>(null)
    const [isLoading, setIsLoading] = useState(true)

    const fetchUser = useCallback(async () => {
        const token = getToken()
        if (!token) {
            setUser(null)
            setIsLoading(false)
            return
        }

        try {
            const currentUser = await authApi.getMe()
            setUser(currentUser)
        } catch {
            saveToken(null)
            setUser(null)
        } finally {
            setIsLoading(false)
        }
    }, [])

    useEffect(() => {
        fetchUser()
    }, [fetchUser])

    const login = useCallback(async (data: LoginRequest) => {
        await authApi.login(data)
        const currentUser = await authApi.getMe()
        setUser(currentUser)
    }, [])

    const register = useCallback(async (data: RegisterRequest) => {
        await authApi.register(data)
    }, [])

    const logout = useCallback(async () => {
        await authApi.logout()
        setUser(null)
    }, [])

    return (
        <AuthContext.Provider
            value={{
                user,
                isLoading,
                isAuthenticated: !!user,
                login,
                register,
                logout,
            }}
        >
            {children}
        </AuthContext.Provider>
    )
}

export function useAuth(): AuthContextValue {
    const context = useContext(AuthContext)
    if (!context) {
        throw new Error('useAuth must be used within an AuthProvider')
    }
    return context
}
