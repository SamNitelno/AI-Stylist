import { getToken } from './client'

export interface TryOnItem {
    id: string
    url: string
    type: 'user' | 'system'
    body_part?: string
}

export interface TryOnRequest {
    items: TryOnItem[]
    user_image_url: string
}

export interface TryOnResponse {
    id: string
}

export interface StatusMessage {
    id: string
    status: 'pending' | 'processing' | 'completed'
    result_url?: string | null
    url?: string | null
}

export interface MediaUploadResponse {
    id: number
    url: string
    mime_type: string | null
}

export async function requestTryOn(payload: TryOnRequest): Promise<TryOnResponse> {
    const token = getToken()
    const res = await fetch('/api/try-on/try-on', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            Authorization: `Bearer ${token}`,
        },
        body: JSON.stringify(payload),
    })

    if (res.status === 401) {
        throw new Error('401 Unauthorized')
    }
    if (!res.ok) {
        const detail = await res.text().catch(() => `${res.status}`)
        throw new Error(`Try On request failed: ${detail}`)
    }

    return res.json()
}

export async function uploadImage(
    file: File,
    entityType: string,
    entityId: number,
): Promise<MediaUploadResponse> {
    const token = getToken()
    const formData = new FormData()
    formData.append('file', file)

    const res = await fetch(
        `/api/media/media/${entityType}/${entityId}?is_primary=false`,
        {
            method: 'POST',
            headers: {
                Authorization: `Bearer ${token}`,
            },
            body: formData,
        },
    )

    if (res.status === 401) {
        throw new Error('401 Unauthorized')
    }
    if (!res.ok) {
        throw new Error(`Media upload failed: ${res.status}`)
    }

    return res.json()
}

export function connectStatusWS(
    userId: string,
    targetId: string,
    onMessage: (msg: StatusMessage) => void,
    onClose?: () => void,
    onError?: (err: Event) => void,
): WebSocket {
    const token = getToken()
    const ws = new WebSocket(`ws://localhost:8002/api/v1/ws/${userId}?token=${token}`)

    ws.onopen = () => {
        console.log('WS opened')
    }

    ws.onmessage = (event) => {
        const data: StatusMessage = JSON.parse(event.data)
        if (data.id && data.id !== targetId) return
        onMessage(data)
    }

    ws.onclose = () => {
        console.log('WS closed')
        onClose?.()
    }

    ws.onerror = (error) => {
        console.error('WS error:', error)
        onError?.(error)
    }

    return ws
}

export function generateUUID(): string {
    return 'xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g, (c) => {
        const r = (Math.random() * 16) | 0
        const v = c === 'x' ? r : (r & 0x3) | 0x8
        return v.toString(16)
    })
}