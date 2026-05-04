import styles from './MyWardrobePage.module.css'

interface ClothingCardProps {
    image: string
    label: string
}

export default function ClothingCard({ image, label }: ClothingCardProps) {
    return (
        <li className={styles.clothingCard}>
            <img src={image} alt={label} className={styles.clothingCardImage} />
            <span className={styles.clothingCardTag}>{label}</span>
        </li>
    )
}