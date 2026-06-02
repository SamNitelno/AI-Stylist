import { useState, useEffect, useRef } from 'react'
import { useAuth } from '@/shared/hooks/useAuth'
import styles from './AuthModal.module.css'
import googleLogo from '@/assets/images/GoogleLogo.png'
import vkLogo from '@/assets/images/VKLogo.png'
import yandexLogo from '@/assets/images/YandexLogo.png'

interface AuthModalProps {
    isOpen: boolean
    onClose: () => void
}

export default function AuthModal({ isOpen, onClose }: AuthModalProps) {
    const { login, register, isAuthenticated } = useAuth()
    const [mode, setMode] = useState<'login' | 'register'>('login')
    const [email, setEmail] = useState('')
    const [password, setPassword] = useState('')
    const [confirmPassword, setConfirmPassword] = useState('')
    const [error, setError] = useState('')
    const [successMessage, setSuccessMessage] = useState('')
    const [isSubmitting, setIsSubmitting] = useState(false)
    const modalRef = useRef<HTMLDivElement>(null)
    const prevOpenRef = useRef(isOpen)

    if (isOpen && !prevOpenRef.current) {
        prevOpenRef.current = true
        setEmail('')
        setPassword('')
        setConfirmPassword('')
        setError('')
        setSuccessMessage('')
        setMode('login')
    }
    if (!isOpen && prevOpenRef.current) {
        prevOpenRef.current = false
    }

    useEffect(() => {
        if (!isOpen) return
        const handleClickOutside = (e: MouseEvent) => {
            if (modalRef.current && !modalRef.current.contains(e.target as Node)) {
                onClose()
            }
        }
        document.addEventListener('mousedown', handleClickOutside)
        return () => document.removeEventListener('mousedown', handleClickOutside)
    }, [isOpen, onClose])

    useEffect(() => {
        if (isAuthenticated) {
            onClose()
        }
    }, [isAuthenticated, onClose])

    async function handleSubmit(e: React.FormEvent) {
        e.preventDefault()
        setError('')
        setSuccessMessage('')
        setIsSubmitting(true)

        try {
            if (mode === 'login') {
                await login({ email, password })
            } else {
                if (password !== confirmPassword) {
                    setError('Пароли не совпадают')
                    setIsSubmitting(false)
                    return
                }
                await register({ email, password })
                setSuccessMessage('Регистрация прошла успешно! Проверьте почту для подтверждения.')
                setMode('login')
            }
        } catch (err) {
            setError(err instanceof Error ? err.message : 'Произошла ошибка')
        } finally {
            setIsSubmitting(false)
        }
    }

    if (!isOpen) return null

    return (
        <div className={styles.overlay}>
            <div ref={modalRef} className={styles.modal}>
                {mode === 'login' ? (
                    <form onSubmit={handleSubmit} className={styles.form}>
                        <h2 className={styles.title}>Введите ваш логин и пароль</h2>
                        <div className={styles.field}>
                            <label className={styles.label}>Почта</label>
                            <input
                                type="email"
                                className={styles.input}
                                required
                                value={email}
                                onChange={e => setEmail(e.target.value)}
                            />
                        </div>
                        <div className={styles.field}>
                            <label className={styles.label}>Пароль</label>
                            <input
                                type="password"
                                className={styles.input}
                                required
                                value={password}
                                onChange={e => setPassword(e.target.value)}
                            />
                            <a href="#" className={styles.forgotLink}>Забыли пароль?</a>
                        </div>
                        {error && <p className={styles.error}>{error}</p>}
                        <button type="submit" className={styles.submitBtn} disabled={isSubmitting}>
                            {isSubmitting ? 'Вход...' : 'Войти'}
                        </button>
                        <button
                            type="button"
                            className={styles.switchLink}
                            onClick={() => { setMode('register'); setError(''); setSuccessMessage('') }}
                        >
                            Ещё не зарегистрированы?
                        </button>
                    </form>
                ) : (
                    <form onSubmit={handleSubmit} className={styles.form}>
                        <h2 className={styles.title}>Регистрация</h2>
                        <div className={styles.field}>
                            <label className={styles.label}>Введите почту</label>
                            <input
                                type="email"
                                className={styles.input}
                                required
                                value={email}
                                onChange={e => setEmail(e.target.value)}
                            />
                        </div>
                        <div className={styles.field}>
                            <label className={styles.label}>Придумайте пароль</label>
                            <input
                                type="password"
                                className={styles.input}
                                required
                                value={password}
                                onChange={e => setPassword(e.target.value)}
                            />
                        </div>
                        <div className={styles.field}>
                            <label className={styles.label}>Повторите пароль</label>
                            <input
                                type="password"
                                className={styles.input}
                                required
                                value={confirmPassword}
                                onChange={e => setConfirmPassword(e.target.value)}
                            />
                        </div>
                        {error && <p className={styles.error}>{error}</p>}
                        {successMessage && <p className={styles.success}>{successMessage}</p>}
                        <button type="submit" className={styles.submitBtn} disabled={isSubmitting}>
                            {isSubmitting ? 'Регистрация...' : 'Зарегистрироваться'}
                        </button>
                        <div className={styles.socialBlock}>
                            <button type="button" className={styles.socialBtn}>
                                <img src={googleLogo} alt="Google" />
                                Продолжить с Google
                            </button>
                            <button type="button" className={styles.socialBtn}>
                                <img src={vkLogo} alt="VK" />
                                Продолжить с VK
                            </button>
                            <button type="button" className={styles.socialBtn}>
                                <img src={yandexLogo} alt="Яндекс" />
                                Продолжить с Яндекс
                            </button>
                        </div>
                        <button
                            type="button"
                            className={styles.switchLink}
                            onClick={() => { setMode('login'); setError(''); setSuccessMessage('') }}
                        >
                            Уже есть аккаунт? Войти
                        </button>
                    </form>
                )}
            </div>
        </div>
    )
}
