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

const EMAIL_RE = /.+@.+\..+/
const PASSWORD_RE = /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$/

function validateEmail(email: string): string | null {
    if (!email) return 'Введите email'
    if (!EMAIL_RE.test(email)) return 'Введите корректный email'
    return null
}

function validatePassword(password: string): string | null {
    if (!password) return 'Введите пароль'
    if (!PASSWORD_RE.test(password))
        return 'Пароль должен содержать минимум 8 символов, заглавные и строчные латинские буквы и хотя бы одну цифру'
    return null
}

function validateConfirmPassword(password: string, confirm: string): string | null {
    if (!confirm) return 'Повторите пароль'
    if (password !== confirm) return 'Пароли не совпадают'
    return null
}

export default function AuthModal({ isOpen, onClose }: AuthModalProps) {
    const { login, register, isAuthenticated } = useAuth()
    const [mode, setMode] = useState<'login' | 'register'>('login')
    const [email, setEmail] = useState('')
    const [password, setPassword] = useState('')
    const [confirmPassword, setConfirmPassword] = useState('')
    const [error, setError] = useState('')
    const [fieldErrors, setFieldErrors] = useState<{ email?: string; password?: string; confirmPassword?: string }>({})
    const [isSubmitting, setIsSubmitting] = useState(false)
    const [showConfirmDialog, setShowConfirmDialog] = useState(false)
    const modalRef = useRef<HTMLDivElement>(null)
    const prevOpenRef = useRef(isOpen)

    if (isOpen && !prevOpenRef.current) {
        prevOpenRef.current = true
        setEmail('')
        setPassword('')
        setConfirmPassword('')
        setError('')
        setFieldErrors({})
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

    function validateField(field: 'email' | 'password' | 'confirmPassword'): string | null {
        if (field === 'email') return validateEmail(email)
        if (field === 'password') return validatePassword(password)
        if (mode === 'register') return validateConfirmPassword(password, confirmPassword)
        return null
    }

    function handleBlur(field: 'email' | 'password' | 'confirmPassword') {
        setFieldErrors(p => ({ ...p, [field]: validateField(field) ?? undefined }))
    }

    function handleFieldChange(
        field: 'email' | 'password' | 'confirmPassword',
        value: string,
        setter: (v: string) => void,
    ) {
        setter(value)
        setFieldErrors(p => ({ ...p, [field]: undefined }))
    }

    const canSubmit = mode === 'login'
        ? !!email && EMAIL_RE.test(email) && password.length > 0
        : !!email && EMAIL_RE.test(email) && PASSWORD_RE.test(password) && !!confirmPassword && password === confirmPassword

    async function handleSubmit(e: React.FormEvent) {
        e.preventDefault()
        setError('')

        const errEmail = validateEmail(email)
        const errPassword = validatePassword(password)
        const errors: typeof fieldErrors = {}
        if (errEmail) errors.email = errEmail
        if (errPassword) errors.password = errPassword
        if (mode === 'register') {
            const errConfirm = validateConfirmPassword(password, confirmPassword)
            if (errConfirm) errors.confirmPassword = errConfirm
        }

        setFieldErrors(errors)
        if (Object.keys(errors).length > 0) return

        setIsSubmitting(true)

        try {
            if (mode === 'login') {
                await login({ email, password })
            } else {
                await register({ email, password })
                setShowConfirmDialog(true)
            }
        } catch (err) {
            setError(err instanceof Error ? err.message : 'Произошла ошибка')
        } finally {
            setIsSubmitting(false)
        }
    }

    function handleConfirmClose() {
        setShowConfirmDialog(false)
        setMode('login')
    }

    if (!isOpen) return null

    return (
        <div className={styles.overlay}>
            <div ref={modalRef} className={styles.modal}>
                {showConfirmDialog ? (
                    <div className={styles.confirmContent}>
                        <h2 className={styles.title}>Подтверждение регистрации</h2>
                        <p className={styles.confirmText}>
                            На вашу почту отправлено письмо для подтверждения регистрации.
                            Пожалуйста, проверьте почтовый ящик.
                        </p>
                        <button
                            type="button"
                            className={styles.submitBtn}
                            onClick={handleConfirmClose}
                        >
                            Хорошо
                        </button>
                    </div>
                ) : mode === 'login' ? (
                    <form onSubmit={handleSubmit} className={styles.form}>
                        <h2 className={styles.title}>Введите ваш логин и пароль</h2>
                        <div className={styles.field}>
                            <label className={styles.label}>Почта</label>
                            <input
                                type="email"
                                className={`${styles.input} ${fieldErrors.email ? styles.inputError : ''}`}
                                value={email}
                                onChange={e => handleFieldChange('email', e.target.value, setEmail)}
                                onBlur={() => handleBlur('email')}
                            />
                            {fieldErrors.email && <p className={styles.fieldError}>{fieldErrors.email}</p>}
                        </div>
                        <div className={styles.field}>
                            <label className={styles.label}>Пароль</label>
                            <input
                                type="password"
                                className={`${styles.input} ${fieldErrors.password ? styles.inputError : ''}`}
                                value={password}
                                onChange={e => handleFieldChange('password', e.target.value, setPassword)}
                                onBlur={() => handleBlur('password')}
                            />
                            {fieldErrors.password && <p className={styles.fieldError}>{fieldErrors.password}</p>}
                            <a href="#" className={styles.forgotLink}>Забыли пароль?</a>
                        </div>
                        {error && <p className={styles.error}>{error}</p>}
                        <button type="submit" className={styles.submitBtn} disabled={!canSubmit || isSubmitting}>
                            {isSubmitting ? <span className={styles.spinner} /> : 'Войти'}
                        </button>
                        <button
                            type="button"
                            className={styles.switchLink}
                            onClick={() => { setMode('register'); setError(''); setFieldErrors({}) }}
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
                                className={`${styles.input} ${fieldErrors.email ? styles.inputError : ''}`}
                                value={email}
                                onChange={e => handleFieldChange('email', e.target.value, setEmail)}
                                onBlur={() => handleBlur('email')}
                            />
                            {fieldErrors.email && <p className={styles.fieldError}>{fieldErrors.email}</p>}
                        </div>
                        <div className={styles.field}>
                            <label className={styles.label}>Придумайте пароль</label>
                            <input
                                type="password"
                                className={`${styles.input} ${fieldErrors.password ? styles.inputError : ''}`}
                                value={password}
                                onChange={e => handleFieldChange('password', e.target.value, setPassword)}
                                onBlur={() => handleBlur('password')}
                            />
                            {fieldErrors.password && <p className={styles.fieldError}>{fieldErrors.password}</p>}
                        </div>
                        <div className={styles.field}>
                            <label className={styles.label}>Повторите пароль</label>
                            <input
                                type="password"
                                className={`${styles.input} ${fieldErrors.confirmPassword ? styles.inputError : ''}`}
                                value={confirmPassword}
                                onChange={e => handleFieldChange('confirmPassword', e.target.value, setConfirmPassword)}
                                onBlur={() => handleBlur('confirmPassword')}
                            />
                            {fieldErrors.confirmPassword && <p className={styles.fieldError}>{fieldErrors.confirmPassword}</p>}
                        </div>
                        {error && <p className={styles.error}>{error}</p>}
                        <button type="submit" className={styles.submitBtn} disabled={!canSubmit || isSubmitting}>
                            {isSubmitting ? <span className={styles.spinner} /> : 'Зарегистрироваться'}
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
                            onClick={() => { setMode('login'); setError(''); setFieldErrors({}) }}
                        >
                            Уже есть аккаунт? Войти
                        </button>
                    </form>
                )}
            </div>
        </div>
    )
}
