import styles from './DashboardPage.module.css'
import ProductActions from '../../shared/components/ProductActions/ProductActions'

const outfits = [
    'https://placehold.co/240x320',
    'https://placehold.co/240x320',
    'https://placehold.co/240x320',
    'https://placehold.co/240x320',
    'https://placehold.co/240x320',
]

export default function OutfitsSection() {
    return (
        <section className={styles.section}>
            <div className={styles.sectionHeader}>
                <h2 className={styles.sectionTitle}>Мои комплекты</h2>
                <button className={styles.sectionAllBtn}>Все комплекты</button>
            </div>
            <div className={styles.outfitsGallery}>
                <div className={styles.gallery}>
                    {outfits.map((src, idx) => (
                        <div className={styles.outfitsItem} key={idx}>
                            <img className={styles.outfitsItemImg} src={src} alt={`Комплект ${idx + 1}`} />
                            <div className={styles.outfitsItemLabel}>Комплект</div>
                            <ProductActions />
                        </div>
                    ))}
                    <div className={`${styles.outfitsArrow} ${styles.outfitsArrowRight}`}>
                        <div className={styles.outfitsArrowLine1}></div>
                        <div className={styles.outfitsArrowLine2}></div>
                    </div>
                    <div className={`${styles.outfitsArrow} ${styles.outfitsArrowLeft}`}>
                        <div className={styles.outfitsArrowLine1}></div>
                        <div className={styles.outfitsArrowLine2}></div>
                    </div>
                </div>
            </div>
        </section>
    )
}