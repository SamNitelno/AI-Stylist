import { Link } from 'react-router-dom'
import styles from './styles.module.css'

export default function Header() {
    return (
        <header className={styles.header}>
            <Link to="/" className={styles.headerLogo}>
                <span className={`${styles.headerLogoPart} ${styles.headerLogoPartAccent}`}>ИИ</span>
                <span className={`${styles.headerLogoPart} ${styles.headerLogoPartDark}`}>Стилист</span>
            </Link>
            <nav className={styles.headerNav}>
                <Link to="/catalog" className={styles.headerNavItem}>КАТАЛОГ</Link>
                <Link to="/my-photos" className={styles.headerNavItem}>МОИ ФОТО</Link>
                <Link to="/my-wardrobe" className={styles.headerNavItem}>МОЯ ОДЕЖДА</Link>
                <Link to="/my-tryons" className={styles.headerNavItem}>МОИ ПРИМЕРКИ</Link>
                <Link to="/my-outfits" className={styles.headerNavItem}>МОИ КОМПЛЕКТЫ</Link>
            </nav>
            <div className={styles.headerActions}>
                <Link to="/my-outfits" className={styles.headerOutfitBtn}>МОИ КОМПЛЕКТЫ</Link>
                <div className={styles.headerIcon}>
                    <div className={styles.headerIconShapeMenu}></div>
                </div>
                <Link to="/dashboard" className={`${styles.headerIcon} ${styles.profileIcon}`}>
                    <div className={styles.headerIconShapeProfile}></div>
                </Link>
            </div>
        </header>
    )
}