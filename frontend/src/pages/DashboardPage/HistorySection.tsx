import styles from './DashboardPage.module.css'
import ProductActions from '../../shared/components/ProductActions/ProductActions'

const history = [
    { img: 'https://placehold.co/300x400', name: 'Джинсовая куртка', date: '8 марта' },
    { img: 'https://placehold.co/300x400', name: 'Джинсовая куртка', date: '8 марта' },
    { img: 'https://placehold.co/300x400', name: 'Джинсовая куртка', date: '8 марта' },
    { img: 'https://placehold.co/300x400', name: 'Джинсовая куртка', date: '8 марта' },
]

export default function HistorySection() {
    return (
        <section className={styles.section}>
            <div className={styles.sectionHeader}>
                <h2 className={styles.sectionTitle}>История примерок</h2>
            </div>
            <div className={styles.historyList}>
                {history.map((item, idx) => (
                    <div className={styles.historyCard} key={idx}>
                        <img className={styles.historyCardImg} src={item.img} alt={`Примерка ${idx + 1}`} />
                        <div className={styles.historyCardInfo}>
                            <div className={styles.historyCardName}>{item.name}</div>
                            <div className={styles.historyCardDate}>{item.date}</div>
                        </div>
                        <ProductActions variant="fitting" />
                    </div>
                ))}
                <div className={`${styles.historyArrow} ${styles.historyArrowLeft}`}>
                    <div className={styles.historyArrowLine1}></div>
                    <div className={styles.historyArrowLine2}></div>
                </div>
                <div className={`${styles.historyArrow} ${styles.historyArrowRight}`}>
                    <div className={styles.historyArrowLine1}></div>
                    <div className={styles.historyArrowLine2}></div>
                </div>
            </div>
        </section>
    )
}