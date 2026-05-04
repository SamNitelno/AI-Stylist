import styles from './MyWardrobePage.module.css'
import BackButton from './BackButton'
import ClothingCard from './ClothingCard'
import AddClothingButton from './AddClothingButton'

const clothingItems = Array.from({ length: 7 }, () => ({
    image: 'https://placehold.co/240x320',
    label: 'Верхняя одежда',
}))

export default function MyWardrobePage() {
    return (
        <div className={styles.pageContainer}>
            <BackButton />
            <h1 className={styles.pageTitle}>Моя одежда</h1>
            <ul className={styles.wardrobeGrid}>
                {clothingItems.map((item, idx) => (
                    <ClothingCard key={idx} image={item.image} label={item.label} />
                ))}
                <AddClothingButton />
            </ul>
        </div>
    )
}