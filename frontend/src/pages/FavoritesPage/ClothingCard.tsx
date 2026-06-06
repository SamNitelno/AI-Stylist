import styles from './FavoritesPage.module.css'
import heartIconSmall from '@/assets/icons/FavoritesIconSmall.svg'
import ProductActions from '../../shared/components/ProductActions/ProductActions'

interface ClothingCardProps {
    image: string
    tag: string
}

export default function ClothingCard({ image, tag }: ClothingCardProps) {
    return (
        <li className={styles.clothingCard}>
            <img className={styles.clothingCardImage} src={image} alt={tag} />
            <div className={styles.clothingCardOverlay}>
                <span className={styles.clothingCardTag}>{tag}</span>
                <button className={styles.favoriteBtn} aria-label="Удалить из избранного">
                    {/*<span className={styles.favoriteBtnIcon}></span>*/}
                    <img src={heartIconSmall} alt="Like" className={styles.favoriteBtnIcon} />
                </button>
            </div>
            <ProductActions />
        </li>
    )
}