import styles from './MyOutfitsPage.module.css'

interface OutfitCardProps {
    image: string
    label: string
}

export default function OutfitCard({ image, label }: OutfitCardProps) {
    return (
        <li className={styles.outfitCard}>
            <img src={image} alt={label} className={styles.outfitCardImage} />
            <span className={styles.outfitCardTag}>{label}</span>
        </li>
    )
}