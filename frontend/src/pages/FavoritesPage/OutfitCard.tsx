import styles from './FavoritesPage.module.css'
import heartIconSmall from "@/assets/icons/FavoritesIconSmall.svg";
import ProductActions from '../../shared/components/ProductActions/ProductActions'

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
                    <img src={heartIconSmall} alt="Like" className={styles.favoriteBtnIcon} />
                </button>
            </div>
            <ProductActions />
        </li>
    )
}