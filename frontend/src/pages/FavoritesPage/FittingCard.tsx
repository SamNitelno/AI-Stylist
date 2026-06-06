import styles from './FavoritesPage.module.css'
import heartIconSmall from "@/assets/icons/FavoritesIconSmall.svg";
import ProductActions from '../../shared/components/ProductActions/ProductActions'

interface FittingCardProps {
    image: string
    name: string
    date: string
}

export default function FittingCard({ image, name, date }: FittingCardProps) {
    return (
        <li className={styles.fittingCard}>
            <div className={styles.fittingCardImage} style={{ backgroundImage: `url(${image})` }}>
                <button className={styles.favoriteBtn} aria-label="Удалить из избранного">
                    <img src={heartIconSmall} alt="Like" className={styles.favoriteBtnIcon} />
                </button>
            </div>
            <div className={styles.fittingCardInfo}>
                <span className={styles.fittingCardName}>{name}</span>
                <time className={styles.fittingCardDate} dateTime="2026-03-08">{date}</time>
            </div>
            <ProductActions variant="fitting" />
        </li>
    )
}