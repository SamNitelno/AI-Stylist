import styles from './TokensPage.module.css'

export default function PageHeading() {
    return (
        <div className={styles.heading}>
            <h1 className={styles.title}>Выбери свой план</h1>
            <p className={styles.subtitle}>Получите токены для генерации виртуальных примерок</p>
        </div>
    )
}