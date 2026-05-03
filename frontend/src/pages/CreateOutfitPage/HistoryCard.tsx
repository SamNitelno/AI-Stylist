import styles from './CreateOutfitPage.module.css'

interface HistoryCardProps {
    image: string
    tag: string
}

export default function HistoryCard({ image, tag }: HistoryCardProps) {
    return (
        <div className={styles.historyCard}>
            <img src={image} alt={tag} className={styles.historyCardImage} />
            <span className={styles.historyCardTag}>{tag}</span>
        </div>
    )
}