import styles from './MyPhotosPage.module.css'

interface PhotoCardProps {
    image: string
    alt: string
}

export default function PhotoCard({ image, alt }: PhotoCardProps) {
    return (
        <li className={styles.photoGridItem}>
            <img src={image} alt={alt} className={styles.photoGridImage} />
        </li>
    )
}