import styles from './CatalogPage.module.css'

interface ProductCardProps {
    image: string
    name: string
    price: string
    category: string
    rating: number
}

export default function ProductCard({ image, name, price, category, rating }: ProductCardProps) {
    return (
        <li className={styles.productCard}>
            <div className={styles.productCardImageWrapper}>
                <img src={image} alt={name} className={styles.productCardImage} />
                <button className={styles.productCardTryOn}>ПРИМЕРИТЬ</button>
            </div>
            <div className={styles.productCardInfo}>
                <div className={styles.productCardTitleRow}>
                    <h3 className={styles.productCardName}>{name}</h3>
                    <span className={styles.productCardPrice}>{price}</span>
                </div>
                <p className={styles.productCardCategory}>{category}</p>
                <div className={styles.productCardRating}>
                    <span className={styles.productCardStar}></span>
                    <span className={styles.productCardRatingValue}>{rating}</span>
                </div>
            </div>
        </li>
    )
}