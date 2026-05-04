import styles from './MyPhotosPage.module.css'
import BackButton from './BackButton'
import PhotoCard from './PhotoCard'
import AddPhotoButton from './AddPhotoButton'

const photos = Array.from({ length: 5 }, (_, i) => ({
    image: 'https://placehold.co/300x400',
    alt: `Фотография ${i + 1}`,
}))

export default function MyPhotosPage() {
    return (
        <div className={styles.pageContainer}>
            <BackButton />
            <h1 className={styles.pageTitle}>Мои фотографии</h1>
            <ul className={styles.photoGrid}>
                {photos.map((photo, idx) => (
                    <PhotoCard key={idx} image={photo.image} alt={photo.alt} />
                ))}
                <AddPhotoButton />
            </ul>
        </div>
    )
}