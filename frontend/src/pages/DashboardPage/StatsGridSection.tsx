import { Link } from 'react-router-dom'
import styles from './DashboardPage.module.css'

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
        iconInner: <div className={styles.statCardIconCamera}></div>,
        number: '12',
        label: 'Всего фотографии',
        sub: '+12 за неделю',
        linkTo: '/my-photos',
    },
    {
        iconClass: styles.statCardIconOutfits,
        iconInner: <div className={styles.statCardIconOutfit}></div>,
        number: '48',
        label: 'Всего комплектов',
        sub: '+15 за неделю',
        linkTo: '/my-outfits',
    },
    {
        iconClass: styles.statCardIconFavorites,
        iconInner: <div className={styles.statCardIconHeart}></div>,
        number: '23',
        label: 'Избранное',
        sub: '+7 за неделю',
        linkTo: '/favorites',
    },
    {
        iconClass: styles.statCardIconTokens,
        iconInner: <div className={styles.statCardIconCoin}></div>,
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