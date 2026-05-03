import { Link } from 'react-router-dom'
import styles from './CatalogPage.module.css'

export default function CatalogHeader() {
    return (
        <header className={styles.header}>
            <div className={styles.headerContainer}>
                <Link to="/" className={styles.logo}>ИИ Стилист</Link>
                <nav>
                    <ul className={styles.navList}>
                        <li className={styles.navItem}>
                            <Link to="/catalog" className={`${styles.navLink} ${styles.navLinkActive}`}>КАТАЛОГ</Link>
                        </li>
                        <li className={styles.navItem}>
                            <Link to="/my-photos" className={styles.navLink}>МОИ ФОТО</Link>
                        </li>
                        <li className={styles.navItem}>
                            <Link to="/my-wardrobe" className={styles.navLink}>МОЯ ОДЕЖДА</Link>
                        </li>
                        <li className={styles.navItem}>
                            <Link to="/my-tryons" className={styles.navLink}>МОИ ПРИМЕРКИ</Link>
                        </li>
                        <li className={styles.navItem}>
                            <Link to="/my-outfits" className={styles.navLink}>МОИ КОМПЛЕКТЫ</Link>
                        </li>
                    </ul>
                </nav>
                <div className={styles.headerActions}>
                    <Link to="/my-outfits" className={styles.btnOutline}>МОИ КОМПЛЕКТЫ</Link>
                    <button className={styles.iconBtn} aria-label="Уведомления">
                        <span className={`${styles.icon} ${styles.iconNotifications}`}></span>
                    </button>
                    <Link to="/dashboard" className={styles.iconBtn} aria-label="Профиль">
                        <span className={`${styles.icon} ${styles.iconProfile}`}></span>
                    </Link>
                </div>
            </div>
        </header>
    )
}