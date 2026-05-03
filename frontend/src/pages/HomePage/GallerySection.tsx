import styles from './HomePage.module.css'

export default function GallerySection() {
    return (
        <section className={styles.gallery}>
            <div className={styles.galleryGrid}>
                {/* Ключевая (высокая) карточка */}
                <div className={`${styles.galleryItem} ${styles.galleryItemTall}`}>
                    <img
                        className={styles.galleryImage}
                        src="https://placehold.co/580x800"
                        alt="Летний выпуск"
                    />
                    <div className={styles.galleryOverlay}>
                        <h3 className={styles.galleryOverlayTitle}>Летний выпуск</h3>
                        <p className={styles.galleryOverlaySub}>Нейронный подбор для тепла.</p>
                    </div>
                </div>

                {/* Обычные карточки */}
                <div className={styles.galleryItem}>
                    <img
                        className={styles.galleryImage}
                        src="https://placehold.co/278x388"
                        alt="Галерея"
                    />
                </div>
                <div className={styles.galleryItem}>
                    <img
                        className={styles.galleryImage}
                        src="https://placehold.co/278x388"
                        alt="Галерея"
                    />
                </div>

                {/* Цитата */}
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