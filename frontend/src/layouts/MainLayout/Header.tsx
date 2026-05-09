import { Link } from 'react-router-dom'
import styles from './styles.module.css'
import accountIcon from '@/assets/icons/AccountIcon.svg'
import favoritesIcon from '@/assets/icons/FavoritesIcon.svg'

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
                <Link to="/favorites" className={`${styles.headerIcon} ${styles.IconShapeMenu}`}>
                    <img
                        src={favoritesIcon}
                        alt="Избранное"
                        className={styles.headerIconShapeMenu}
                    />
                </Link>
                <Link to="/dashboard" className={`${styles.headerIcon} ${styles.profileIcon}`}>
                    <img
                        src={accountIcon}
                        alt="Профиль"
                        className={styles.headerProfileIcon}
                    />
                </Link>
            </div>
        </header>
    )
}