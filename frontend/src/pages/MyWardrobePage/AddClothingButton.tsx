import styles from './MyWardrobePage.module.css'

export default function AddClothingButton() {
    return (
        <li className={`${styles.clothingCard} ${styles.addClothingItem}`}>
            <button className={styles.addClothingButton} aria-label="Добавить новую вещь">
                <span className={styles.addClothingIcon} />
                <span>Добавить фото</span>
            </button>
        </li>
    )
}