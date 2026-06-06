import styles from './MyPhotosPage.module.css'
import ProductActions from '../../shared/components/ProductActions/ProductActions'

interface PhotoCardProps {
    image: string
    alt: string
}

export default function PhotoCard({ image, alt }: PhotoCardProps) {
    return (
        <li className={styles.photoGridItem}>
            <img src={image} alt={alt} className={styles.photoGridImage} />
            <ProductActions variant="photo" />
        </li>
    )
}