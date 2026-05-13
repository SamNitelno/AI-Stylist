import styles from './DashboardPage.module.css'
import settingsIcon from '@/assets/icons/ProfileSettingsIcon.svg'

export default function ProfileSection() {
    return (
        <section className={styles.profile}>
            <div className={styles.profileAvatarContainer}>
                <img className={styles.profileAvatarImg} src="https://placehold.co/116x139" alt="Аватар" />
            </div>
            <div className={styles.profileInfo}>
                <div className={styles.profileName}>Елена Иванова</div>
                <div className={styles.profileEmail}>elena.ivanova@example.com</div>
                <div className={styles.profileStats}>
                    <span className={styles.profileStat}>Фото загружено: 99</span>
                    <span className={styles.profileStat}>Примерок: 99</span>
                </div>
            </div>
            <div className={styles.profileSettings}>
                <img className={styles.profileSettingsIcon} src={settingsIcon} alt="Настройки" />
            </div>
        </section>
    )
}