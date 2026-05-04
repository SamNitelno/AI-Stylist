import styles from './MyOutfitsPage.module.css'
import BackButton from './BackButton'
import OutfitCard from './OutfitCard'
import AddOutfitButton from './AddOutfitButton'

const outfits = Array.from({ length: 8 }, () => ({
    image: 'https://placehold.co/240x320',
    label: 'Комплект',
}))

export default function MyOutfitsPage() {
    return (
        <div className={styles.pageContainer}>
            <BackButton />
            <h1 className={styles.pageTitle}>Мои комплекты</h1>
            <ul className={styles.outfitGrid}>
                {outfits.map((outfit, idx) => (
                    <OutfitCard key={idx} image={outfit.image} label={outfit.label} />
                ))}
                <AddOutfitButton />
            </ul>
        </div>
    )
}