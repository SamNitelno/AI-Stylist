import styles from './HomePage.module.css'
import luxuryClothing from '@/assets/images/LuxuryClothing.png'
import fashionAccessories from '@/assets/images/FashionAccessories.png'
import texturedFabric from '@/assets/images/TexturedFabric.png'

export default function GallerySection() {
    return (
        <section className={styles.gallery}>
            <div className={styles.galleryGrid}>
                <div className={`${styles.galleryItem} ${styles.galleryItemTall} ${styles.galleryLuxuryItem}`}>
                    <img
                        className={styles.galleryImage}
                        src={luxuryClothing}
                        alt="Летний выпуск"
                    />
                    <div className={styles.galleryOverlay}>
                        <h3 className={styles.galleryOverlayTitle}>Летний выпуск</h3>
                        <p className={styles.galleryOverlaySub}>Нейронный подбор для тепла.</p>
                    </div>
                </div>

                <div className={`${styles.galleryItem} ${styles.galleryFashionItem}`}>
                    <img
                        className={styles.galleryImage}
                        src={fashionAccessories}
                        alt="Аксессуары"
                    />
                </div>
                <div className={`${styles.galleryItem} ${styles.galleryFabricItem}`}>
                    <img
                        className={styles.galleryImage}
                        src={texturedFabric}
                        alt="Ткань"
                    />
                </div>

                <div className={styles.galleryQuote}>
                    <blockquote className={styles.galleryQuoteText}>
                        «ИИ — это новый<br />портной»
                    </blockquote>
                    <cite className={styles.galleryQuoteSource}>VOGUE DIGITAL</cite>
                </div>
            </div>
        </section>
    )
}