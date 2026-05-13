import styles from './DashboardPage.module.css'

const photos = [
    'https://placehold.co/300x400',
    'https://placehold.co/300x400',
    'https://placehold.co/300x400',
]

export default function PhotosSection() {
    return (
        <section className={styles.section}>
            <div className={styles.sectionHeader}>
                <h2 className={styles.sectionTitle}>Мои фотографии</h2>
                <button className={styles.sectionAllBtn}>Все фото</button>
            </div>
            <div className={`${styles.gallery} ${styles.photoGallery}`}>
                {photos.map((src, idx) => (
                    <img key={idx} className={styles.photoGalleryItem} src={src} alt={`Фото ${idx + 1}`} />
                ))}
                <div className={styles.galleryAddPhoto}>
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