import { Link } from 'react-router-dom'
import styles from './DashboardPage.module.css'

export default function DashboardHeader() {
    return (
        <header className={styles.header}>
            <div className={styles.headerLogo}>
                <span className={styles.headerLogoText}>ИИ Стилист</span>
            </div>
            <nav className={styles.headerNav}>
                <Link to="/catalog" className={styles.headerNavItem}>Каталог</Link>
                <Link to="/my-photos" className={styles.headerNavItem}>Мои фото</Link>
                <Link to="/my-wardrobe" className={styles.headerNavItem}>Моя одежда</Link>
                <Link to="/my-tryons" className={styles.headerNavItem}>Мои примерки</Link>
                <Link to="/my-outfits" className={styles.headerNavItem}>Мои комплекты</Link>
            </nav>
            <div className={styles.headerActions}>
                <Link to="/my-outfits" className={styles.headerActionBtn}>Мои комплекты</Link>
                <div className={styles.headerIcon}>
                    <div className={styles.headerIconMenu}></div>
                </div>
                <div className={styles.headerIcon}>
                    <div className={styles.headerIconUser}></div>
                    <div className={styles.headerIconUser2}></div>
                </div>
            </div>
        </header>
    )
}