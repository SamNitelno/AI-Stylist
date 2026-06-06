import styles from './DashboardPage.module.css'
import ProductActions from '../../shared/components/ProductActions/ProductActions'

const items = [
    { src: 'https://placehold.co/240x320', label: 'Верхняя одежда' },
    { src: 'https://placehold.co/240x320', label: 'Верхняя одежда' },
    { src: 'https://placehold.co/240x320', label: 'Верхняя одежда' },
    { src: 'https://placehold.co/240x320', label: 'Верхняя одежда' },
]

export default function WardrobeSection() {
    return (
        <section className={styles.section}>
            <div className={styles.sectionHeader}>
                <h2 className={styles.sectionTitle}>Моя одежда</h2>
                <button className={styles.sectionAllBtn}>Все фото</button>
            </div>
            <div className={`${styles.gallery} ${styles.wardrobeGallery}`}>
                {items.map((item, idx) => (
                    <div className={styles.wardrobeItem} key={idx}>
                        <img className={styles.wardrobeItemImg} src={item.src} alt={`Одежда ${idx + 1}`} />
                        <div className={styles.wardrobeItemLabel}>{item.label}</div>
                        <ProductActions />
                    </div>
                ))}
                <div className={`${styles.galleryAdd} ${styles.galleryAddWardrobe}`}>
                    <div className={styles.galleryAddIcon}>
                        <div className={styles.galleryAddIconV}></div>
                        <div className={styles.galleryAddIconH}></div>
                    </div>
                    <span className={styles.galleryAddText}>Добавить фото</span>
                </div>
            </div>
        </section>
    )
}