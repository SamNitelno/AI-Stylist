import styles from './MyPhotosPage.module.css'

export default function AddPhotoButton() {
    return (
        <li className={`${styles.photoGridItem} ${styles.addPhotoItem}`}>
            <button className={styles.addPhotoButton} aria-label="Добавить новое фото">
                <span className={styles.addPhotoIcon} />
                <span>Добавить фото</span>
            </button>
        </li>
    )
}