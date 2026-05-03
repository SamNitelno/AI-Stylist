import styles from './CreateOutfitPage.module.css'

export default function PageHeading() {
    return (
        <div className={styles.pageHeading}>
            <h1 className={styles.pageTitle}>Выберите свой комплект</h1>
            <p className={styles.pageSubtitle}>Выберете вещи для комплекта или выберете комплект</p>
        </div>
    )
}