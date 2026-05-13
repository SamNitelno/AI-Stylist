import { Link } from 'react-router-dom'
import styles from './ProfileMenuPopup.module.css'

interface ProfileMenuPopupProps {
    onLoginClick: () => void
    onClose: () => void
}

export default function ProfileMenuPopup({ onLoginClick, onClose }: ProfileMenuPopupProps) {
    return (
        <div className={styles.popup}>
            <Link
                to="/dashboard"
                className={`${styles.link} ${styles.linkPrimary}`}
                onClick={onClose}
            >
                Личный кабинет
            </Link>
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