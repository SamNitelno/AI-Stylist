import { useState, useEffect, useRef } from 'react'
import { Link, useLocation } from 'react-router-dom'
import styles from './styles.module.css'
import accountIcon from '@/assets/icons/AccountIcon.svg'
import moonIcon from '@/assets/icons/Moon.svg'
import sunIcon from '@/assets/icons/Sun.svg'
import ProfileMenuPopup from './ProfileMenuPopup/ProfileMenupopup.tsx'
import { useAuth } from '@/shared/hooks/useAuth'
import { useTheme } from '@/contexts/ThemeContext'

const NAV_ITEMS = [
    { to: '/catalog', label: 'КАТАЛОГ' },
    { to: '/my-photos', label: 'МОИ ФОТО' },
    { to: '/my-wardrobe', label: 'МОЯ ОДЕЖДА' },
    { to: '/my-tryons', label: 'МОИ ПРИМЕРКИ' },
] as const

interface HeaderProps {
    onLoginClick: () => void
}

export default function Header({ onLoginClick }: HeaderProps) {
    const [menuOpen, setMenuOpen] = useState(false)
    const { pathname } = useLocation()
    const isHome = pathname === '/'
    const { isAuthenticated } = useAuth()
    const { theme, toggleTheme } = useTheme()
    const profileRef = useRef<HTMLDivElement>(null)

    useEffect(() => {
        if (!menuOpen) return
        const handleClickOutside = (e: MouseEvent) => {
            if (profileRef.current && !profileRef.current.contains(e.target as Node)) {
                setMenuOpen(false)
            }
        }
        document.addEventListener('mousedown', handleClickOutside)
        return () => document.removeEventListener('mousedown', handleClickOutside)
    }, [menuOpen])

    const visibleNavItems = NAV_ITEMS.filter(item =>
        item.to === '/catalog' || isAuthenticated
    )

    return (
        <header className={styles.header}>
            <Link
                to="/"
                className={`${styles.headerLogo} ${isHome ? styles.headerLogoHome : styles.headerLogoPlain}`}
            >
                <span className={`${styles.headerLogoPart} ${isHome ? styles.headerLogoPartAccent : styles.headerLogoPartDark}`}>ИИ</span>
                <span className={`${styles.headerLogoPart} ${styles.headerLogoPartDark}`}>Стилист</span>
            </Link>
            <nav className={styles.headerNav}>
                {visibleNavItems.map(({ to, label }) => (
                    <Link
                        key={to}
                        to={to}
                        className={`${styles.headerNavItem} ${pathname.startsWith(to) ? styles.headerNavItemActive : ''}`}
                    >
                        {label}
                    </Link>
                ))}
            </nav>
            <div className={styles.headerActions}>
                {isAuthenticated && (
                    <Link to="/my-outfits" className={`${styles.headerOutfitBtn} ${pathname.startsWith('/my-outfits') ? styles.headerOutfitBtnActive : ''}`}>МОИ КОМПЛЕКТЫ</Link>
                )}
                {isAuthenticated && (
                    <Link
                        to="/favorites"
                        className={`${styles.headerIcon} ${styles.headerIconFavorites} ${pathname.startsWith('/favorites') ? styles.headerIconFavoritesActive : ''}`}
                        aria-label="Избранное"
                    >
                        <svg width="28" height="25" viewBox="0 0 28 25" fill="currentColor" xmlns="http://www.w3.org/2000/svg">
                            <path d="M25.8807 2.13381C24.5221 0.778629 22.6822 0.0165431 20.7633 0.0142007C18.8443 0.0118582 17.0026 0.76945 15.6407 2.12131L14.0057 3.64006L12.3694 2.11631C11.0079 0.758569 9.16273 -0.00268871 7.2399 7.13578e-06C5.31706 0.00270299 3.47405 0.769132 2.11631 2.13069C0.758569 3.49224 -0.00268869 5.33739 7.13563e-06 7.26023C0.00270296 9.18306 0.769131 11.0261 2.13069 12.3838L13.2994 23.7163C13.3925 23.8108 13.5034 23.8858 13.6257 23.937C13.748 23.9883 13.8793 24.0146 14.0119 24.0146C14.1445 24.0146 14.2758 23.9883 14.3982 23.937C14.5205 23.8858 14.6314 23.8108 14.7244 23.7163L25.8807 12.3838C27.2394 11.0243 28.0026 9.18088 28.0026 7.25881C28.0026 5.33674 27.2394 3.49333 25.8807 2.13381ZM24.4619 10.9788L14.0057 21.5838L3.54319 10.9688C2.55857 9.98419 2.00542 8.64877 2.00542 7.25631C2.00542 5.86385 2.55857 4.52843 3.54319 3.54381C4.5278 2.5592 5.86323 2.00604 7.25569 2.00604C8.64814 2.00604 9.98357 2.5592 10.9682 3.54381L10.9932 3.56881L13.3244 5.73756C13.5095 5.90977 13.7529 6.00551 14.0057 6.00551C14.2585 6.00551 14.5019 5.90977 14.6869 5.73756L17.0182 3.56881L17.0432 3.54381C18.0285 2.55986 19.3643 2.00761 20.7567 2.00854C22.1492 2.00948 23.4842 2.56353 24.4682 3.54881C25.4521 4.53409 26.0044 5.86989 26.0035 7.26235C26.0025 8.6548 25.4485 9.98986 24.4632 10.9738L24.4619 10.9788Z" fill="currentColor"/>
                        </svg>
                    </Link>
                )}
                <button
                    className={styles.themeToggle}
                    onClick={toggleTheme}
                    aria-label={theme === 'light' ? 'Тёмная тема' : 'Светлая тема'}
                >
                    <img src={theme === 'light' ? moonIcon : sunIcon} alt="" />
                </button>
                <div ref={profileRef} className={`${styles.headerIcon} ${styles.profileIcon}`}>
                    <button
                        className={styles.profileButton}
                        onClick={() => setMenuOpen(prev => !prev)}
                        aria-label="Меню профиля"
                    >
                        <img src={accountIcon} alt="Профиль" className={styles.headerProfileIcon} />
                    </button>
                    {menuOpen && (
                        <ProfileMenuPopup
                            onLoginClick={onLoginClick}
                            onClose={() => setMenuOpen(false)}
                        />
                    )}
                </div>
            </div>
        </header>
    )
}
