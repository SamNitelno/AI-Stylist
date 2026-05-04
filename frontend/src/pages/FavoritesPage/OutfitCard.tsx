import styles from './FavoritesPage.module.css'

interface OutfitCardProps {
    image: string
    tag: string
}

export default function OutfitCard({ image, tag }: OutfitCardProps) {
    return (
        <li className={styles.outfitCard}>
            <div className={styles.outfitCardBg} style={{ backgroundImage: `url(${image})` }} />
            <div className={styles.outfitCardContent}>
                <span className={styles.outfitCardTag}>{tag}</span>
                <button className={styles.favoriteBtn} aria-label="Удалить из избранного">
                    <span className={styles.favoriteBtnIcon}></span>
                </button>
            </div>
        </li>
    )
}