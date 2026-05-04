import styles from './FavoritesPage.module.css'
import BackButton from './BackButton'
import SectionHeader from './SectionHeader'
import ClothingCard from './ClothingCard'
import OutfitCard from './OutfitCard'
import FittingCard from './FittingCard'
import AddCardButton from './AddCardButton'

export default function FavoritesPage() {
    const clothingItems = Array.from({ length: 7 }, () => ({
        image: 'https://placehold.co/240x320',
        tag: 'Верхняя одежда',
    }))
    const outfitItems = Array.from({ length: 7 }, () => ({
        image: 'https://placehold.co/240x320',
        tag: 'Комплект',
    }))
    const fittingItems = Array.from({ length: 7 }, () => ({
        image: 'https://placehold.co/300x400',
        name: 'Джинсовая куртка',
        date: '8 марта',
    }))

    return (
        <div className={styles.pageContainer}>
            <BackButton />
            <SectionHeader />

            <section className={styles.section}>
                <h2 className={styles.sectionTitle}>Избранная одежда</h2>
                <ul className={styles.grid}>
                    {clothingItems.map((item, idx) => (
                        <ClothingCard key={idx} image={item.image} tag={item.tag} />
                    ))}
                    <AddCardButton text="Добавить фото" />
                </ul>
            </section>

            <section className={styles.section}>
                <h2 className={styles.sectionTitle}>Избранные комплекты</h2>
                <ul className={styles.grid}>
                    {outfitItems.map((item, idx) => (
                        <OutfitCard key={idx} image={item.image} tag={item.tag} />
                    ))}
                    <AddCardButton text="Создать комплект" />
                </ul>
            </section>

            <section className={styles.section}>
                <h2 className={styles.sectionTitle}>Избранные примерки</h2>
                <ul className={styles.grid}>
                    {fittingItems.map((item, idx) => (
                        <FittingCard key={idx} image={item.image} name={item.name} date={item.date} />
                    ))}
                </ul>
            </section>
        </div>
    )
}