import { useEffect, useState } from 'react'
import { useSearchParams, Link } from 'react-router-dom'
import { verify } from '@/shared/api/auth'

type VerifyState = 'loading' | 'success' | 'error'

export default function ConfirmPage() {
    const [searchParams] = useSearchParams()
    const token = searchParams.get('token')
    const [state, setState] = useState<VerifyState>('loading')
    const [errorMsg, setErrorMsg] = useState('')

    useEffect(() => {
        if (!token) return

        let cancelled = false

        verify(token)
            .then(() => {
                if (!cancelled) setState('success')
            })
            .catch(err => {
                if (!cancelled) {
                    setState('error')
                    setErrorMsg(err instanceof Error ? err.message : 'Ошибка подтверждения')
                }
            })

        return () => { cancelled = true }
    }, [token])

    if (!token) {
        return (
            <div style={{ padding: '60px 20px', textAlign: 'center', fontFamily: 'Manrope, sans-serif' }}>
                <h2 style={{ fontSize: 24, marginBottom: 12 }}>Ошибка подтверждения</h2>
                <p style={{ marginBottom: 20 }}>Токен подтверждения отсутствует в ссылке</p>
                <Link to="/" style={{ color: '#5F2DFB' }}>На главную</Link>
            </div>
        )
    }

    return (
        <div style={{ padding: '60px 20px', textAlign: 'center', fontFamily: 'Manrope, sans-serif' }}>
            {state === 'loading' && <p>Подтверждение email...</p>}
            {state === 'success' && (
                <>
                    <h2 style={{ fontSize: 24, marginBottom: 12 }}>Email подтверждён</h2>
                    <p style={{ marginBottom: 20 }}>Теперь вы можете войти в аккаунт.</p>
                    <Link to="/" style={{ color: '#5F2DFB' }}>На главную</Link>
                </>
            )}
            {state === 'error' && (
                <>
                    <h2 style={{ fontSize: 24, marginBottom: 12 }}>Ошибка подтверждения</h2>
                    <p style={{ marginBottom: 20 }}>{errorMsg}</p>
                    <Link to="/" style={{ color: '#5F2DFB' }}>На главную</Link>
                </>
            )}
        </div>
    )
}
