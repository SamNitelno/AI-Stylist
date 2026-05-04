import styles from './MyOutfitsPage.module.css'

export default function AddOutfitButton() {
    return (
        <li className={`${styles.outfitCard} ${styles.addOutfitItem}`}>
            <button className={styles.addOutfitButton} aria-label="Добавить новый комплект">
                <span className={styles.addOutfitIcon} />
                <span>Добавить</span>
            </button>
        </li>
    )
}