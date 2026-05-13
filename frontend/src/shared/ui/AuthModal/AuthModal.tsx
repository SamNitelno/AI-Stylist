// src/shared/ui/AuthModal/AuthModal.tsx
import { useState, useEffect, useRef } from 'react'
import styles from './AuthModal.module.css'
import googleLogo from '@/assets/images/GoogleLogo.png'
import vkLogo from '@/assets/images/VKLogo.png'
import yandexLogo from '@/assets/images/YandexLogo.png'

interface AuthModalProps {
    isOpen: boolean
    onClose: () => void
}

export default function AuthModal({ isOpen, onClose }: AuthModalProps) {
    const [mode, setMode] = useState<'login' | 'register'>('login')
    const modalRef = useRef<HTMLDivElement>(null)

    // Закрытие по клику вне модального окна
    useEffect(() => {
        if (!isOpen) return
        const handleClickOutside = (e: MouseEvent) => {
            if (modalRef.current && !modalRef.current.contains(e.target as Node)) {
                onClose()
                setMode('login') // сбросить режим
            }
        }
        document.addEventListener('mousedown', handleClickOutside)
        return () => document.removeEventListener('mousedown', handleClickOutside)
    }, [isOpen, onClose])

    if (!isOpen) return null

    return (
        <div className={styles.overlay}>
            <div ref={modalRef} className={styles.modal}>
                {mode === 'login' ? (
                    <>
                        <h2 className={styles.title}>Введите ваш логин и пароль</h2>
                        <div className={styles.field}>
                            <label className={styles.label}>Почта</label>
                            <input type="email" className={styles.input} required />
                        </div>
                        <div className={styles.field}>
                            <label className={styles.label}>Пароль</label>
                            <input type="password" className={styles.input} required />
                            <a href="#" className={styles.forgotLink}>Забыли пароль?</a>
                        </div>
                        <button className={styles.submitBtn}>Войти</button>
                        <button
                            className={styles.switchLink}
                            onClick={() => setMode('register')}
                        >
                            Ещё не зарегистрированы?
                        </button>
                    </>
                ) : (
                    <>
                        <h2 className={styles.title}>Регистрация</h2>
                        <div className={styles.field}>
                            <label className={styles.label}>Введите почту</label>
                            <input type="email" className={styles.input} required />
                        </div>
                        <div className={styles.field}>
                            <label className={styles.label}>Придумайте пароль</label>
                            <input type="password" className={styles.input} required />
                        </div>
                        <div className={styles.field}>
                            <label className={styles.label}>Повторите пароль</label>
                            <input type="password" className={styles.input} required />
                        </div>
                        <button className={styles.submitBtn}>Зарегистрироваться</button>
                        <div className={styles.socialBlock}>
                            <button className={styles.socialBtn}>
                                <img src={googleLogo} alt="Google" />
                                Продолжить с Google
                            </button>
                            <button className={styles.socialBtn}>
                                <img src={vkLogo} alt="VK" />
                                Продолжить с VK
                            </button>
                            <button className={styles.socialBtn}>
                                <img src={yandexLogo} alt="Яндекс" />
                                Продолжить с Яндекс
                            </button>
                        </div>
                        <button
                            className={styles.switchLink}
                            onClick={() => setMode('login')}
                        >
                            Уже есть аккаунт? Войти
                        </button>
                    </>
                )}
            </div>
        </div>
    )
}