import styles from './MyTryonsPage.module.css'
import BackButton from './BackButton'
import TryOnCard from './TryOnCard'
import AddTryOnCard from './AddTryOnCard'

const tryOns = Array.from({ length: 6 }, () => ({
    image: 'https://placehold.co/300x400',
    name: 'Джинсовая куртка',
    date: '8 марта',
}))

export default function MyTryonsPage() {
    return (
        <div className={styles.pageContainer}>
            <BackButton />
            <h1 className={styles.pageTitle}>Мои примерки</h1>
            <ul className={styles.tryOnGrid}>
                {tryOns.map((item, idx) => (
                    <TryOnCard key={idx} image={item.image} name={item.name} date={item.date} />
                ))}
                <AddTryOnCard />
            </ul>
        </div>
    )
}