import { Link } from 'react-router-dom'
import { useAuth } from '@/shared/hooks/useAuth'
import styles from './ProfileMenuPopup.module.css'

interface ProfileMenuPopupProps {
    onLoginClick: () => void
    onClose: () => void
}

export default function ProfileMenuPopup({ onLoginClick, onClose }: ProfileMenuPopupProps) {
    const { user, isAuthenticated, logout } = useAuth()

    async function handleLogout() {
        await logout()
        onClose()
    }

    if (isAuthenticated && user) {
        return (
            <div className={styles.popup}>
                <div className={styles.userEmail}>{user.email}</div>
                <Link
                    to="/dashboard"
                    className={`${styles.link} ${styles.linkPrimary}`}
                    onClick={onClose}
                >
                    Личный кабинет
                </Link>
                <button
                    className={`${styles.link} ${styles.linkSecondary}`}
                    onClick={handleLogout}
                >
                    Выйти
                </button>
            </div>
        )
    }

    return (
        <div className={styles.popup}>
            <button
                className={`${styles.link} ${styles.linkPrimary}`}
                onClick={() => {
                    onClose()
                    onLoginClick()
                }}
            >
                Личный кабинет
            </button>
            <button
                className={`${styles.link} ${styles.linkSecondary}`}
                onClick={() => {
                    onClose()
                    onLoginClick()
                }}
            >
                Войти / регистрация
            </button>
        </div>
    )
}
