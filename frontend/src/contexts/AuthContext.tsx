import { createContext, useState, useEffect, useCallback, type ReactNode } from 'react'
import type { User, LoginRequest, RegisterRequest } from '@/shared/types/user'
import { getToken, setToken as saveToken } from '@/shared/api/client'
import * as authApi from '@/shared/api/auth'

export interface AuthContextValue {
    user: User | null
    isLoading: boolean
    isAuthenticated: boolean
    login: (data: LoginRequest) => Promise<void>
    register: (data: RegisterRequest) => Promise<void>
    logout: () => Promise<void>
}

export const AuthContext = createContext<AuthContextValue | null>(null)

export function AuthProvider({ children }: { children: ReactNode }) {
    const [user, setUser] = useState<User | null>(null)
    const [isLoading, setIsLoading] = useState(true)

    useEffect(() => {
        let cancelled = false

        const init = async () => {
            const token = getToken()
            if (!token) {
                if (!cancelled) {
                    setUser(null)
                    setIsLoading(false)
                }
                return
            }

            try {
                const currentUser = await authApi.getMe()
                if (!cancelled) setUser(currentUser)
            } catch {
                if (!cancelled) {
                    saveToken(null)
                    setUser(null)
                }
            } finally {
                if (!cancelled) setIsLoading(false)
            }
        }

        init()
        return () => { cancelled = true }
    }, [])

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
