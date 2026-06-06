import styles from './MyTryonsPage.module.css'
import ProductActions from '../../shared/components/ProductActions/ProductActions'

interface TryOnCardProps {
    image: string
    name: string
    date: string
}

export default function TryOnCard({ image, name, date }: TryOnCardProps) {
    return (
        <li className={styles.tryOnCard}>
            <img src={image} alt={name} className={styles.tryOnImage} />
            <div className={styles.tryOnInfo}>
                <span className={styles.tryOnName}>{name}</span>
                <time className={styles.tryOnDate} dateTime="2026-03-08">{date}</time>
            </div>
            <ProductActions variant="fitting" />
        </li>
    )
}