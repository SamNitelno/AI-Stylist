const STORAGE_KEY = 'ai_stylist_token'

export function getToken(): string | null {
    return localStorage.getItem(STORAGE_KEY)
}

export function setToken(token: string | null): void {
    if (token) {
        localStorage.setItem(STORAGE_KEY, token)
    } else {
        localStorage.removeItem(STORAGE_KEY)
    }
}

export async function apiRequest<T>(
    url: string,
    options: RequestInit = {},
): Promise<T> {
    const token = getToken()

    const headers: Record<string, string> = {
        ...(options.headers as Record<string, string>),
    }

    if (token) {
        headers['Authorization'] = `Bearer ${token}`
    }

    if (!(options.body instanceof FormData)) {
        headers['Content-Type'] ??= 'application/json'
    }

    const response = await fetch(url, { ...options, headers })

    if (!response.ok) {
        const errorBody = await response.text()
        let errorMessage: string
        try {
            const parsed = JSON.parse(errorBody)
            errorMessage = parsed.detail ?? parsed.message ?? response.statusText
        } catch {
            errorMessage = errorBody || response.statusText
        }
        throw new Error(errorMessage)
    }

    const contentType = response.headers.get('content-type')
    if (contentType && contentType.includes('application/json')) {
        return response.json()
    }

    return response.text() as unknown as T
}
