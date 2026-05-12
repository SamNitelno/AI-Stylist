import { Link } from 'react-router-dom'
import styles from './DashboardPage.module.css'
import photosIcon from '@/assets/icons/DashboardPhotosIcon.svg'
import outfitsIcon from '@/assets/icons/DashboardOutfitsIcon.svg'
import favoritesIcon from '@/assets/icons/DashboardFavoritesIcon.svg'
import tokensIcon from '@/assets/icons/DashboardTokensIcon.svg'

interface StatData {
    iconClass: string
    iconInner: React.ReactNode
    number: string
    label: string
    sub: string
    linkTo: string
}

const stats: StatData[] = [
    {
        iconClass: styles.statCardIconPhotos,
        iconInner: <img src={photosIcon} alt="Photos" className={styles.statCardIconImg} />,
        number: '12',
        label: 'Всего фотографии',
        sub: '+12 за неделю',
        linkTo: '/my-photos',
    },
    {
        iconClass: styles.statCardIconOutfits,
        iconInner: <img src={outfitsIcon} alt="Outfits" className={styles.statCardIconImg} />,
        number: '48',
        label: 'Всего комплектов',
        sub: '+15 за неделю',
        linkTo: '/my-outfits',
    },
    {
        iconClass: styles.statCardIconFavorites,
        iconInner: <img src={favoritesIcon} alt="Favorites" className={styles.statCardIconImg} />,
        number: '23',
        label: 'Избранное',
        sub: '+7 за неделю',
        linkTo: '/favorites',
    },
    {
        iconClass: styles.statCardIconTokens,
        iconInner: <img src={tokensIcon} alt="Tokens" className={styles.statCardIconImg} />,
        number: '23',
        label: 'Токенов',
        sub: '+7 за неделю',
        linkTo: '/tokens',
    },
]

export default function StatsGridSection() {
    return (
        <div className={styles.statsGrid}>
            {stats.map((s, idx) => (
                <Link key={idx} to={s.linkTo} className={styles.statCard}>
                    <div className={`${styles.statCardIcon} ${s.iconClass}`}>
                        {s.iconInner}
                    </div>
                    <div className={styles.statCardNumber}>{s.number}</div>
                    <div className={styles.statCardLabel}>{s.label}</div>
                    <div className={styles.statCardSub}>{s.sub}</div>
                </Link>
            ))}
        </div>
    )
}