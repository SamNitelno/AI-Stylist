import styles from './MyTryonsPage.module.css'

export default function AddTryOnCard() {
    return (
        <li className={`${styles.tryOnCard} ${styles.addTryOnCard}`}>
            <div className={styles.addTryOnArea}>
                <button className={styles.addTryOnButton} aria-label="Создать новую примерку">
                    <span className={styles.addTryOnIcon} />
                    <span>Создать примерку</span>
                </button>
            </div>
            {/*<div className={`${styles.tryOnInfo} ${styles.addTryOnInfoEmpty}`} />*/}
        </li>
    )
}