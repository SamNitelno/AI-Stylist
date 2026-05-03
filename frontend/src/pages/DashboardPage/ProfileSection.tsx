import styles from './DashboardPage.module.css'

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
            <button className={styles.profileAction}>
                <span className={styles.profileActionIcon}></span>
                <span>Примерить</span>
            </button>
            <div className={styles.profileSettings}>
                <img className={styles.profileSettingsIcon} src="https://placehold.co/27x27" alt="Настройки" />
            </div>
            <div className={styles.profileLogout}>
                <div className={styles.profileLogoutIcon}></div>
            </div>
        </section>
    )
}