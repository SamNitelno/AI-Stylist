import styles from './DashboardPage.module.css'
import ProductActions from '../../shared/components/ProductActions/ProductActions'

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
                    <div key={idx} className={styles.photoGalleryItem}>
                        <img className={styles.photoGalleryItemImg} src={src} alt={`Фото ${idx + 1}`} />
                        <ProductActions variant="photo" />
                    </div>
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