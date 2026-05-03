import { useRef } from 'react'
import styles from './CreateOutfitPage.module.css'
import HistoryCard from './HistoryCard'

const historyItems = Array.from({ length: 5 }, () => ({
    image: 'https://placehold.co/240x320',
    tag: 'Комплект',
}))

export default function HistorySection() {
    const listRef = useRef<HTMLDivElement>(null)

    const scroll = (direction: 'left' | 'right') => {
        if (listRef.current) {
            const scrollAmount = 250
            listRef.current.scrollBy({
                left: direction === 'left' ? -scrollAmount : scrollAmount,
                behavior: 'smooth',
            })
        }
    }

    return (
        <section className={styles.historySection}>
            <h2 className={styles.historyTitle}>История комплектов</h2>
            <div className={styles.historyCarousel}>
                <div className={styles.historyList} ref={listRef}>
                    {historyItems.map((item, idx) => (
                        <HistoryCard key={idx} image={item.image} tag={item.tag} />
                    ))}
                </div>
                <button
                    className={`${styles.historyArrow} ${styles.arrowLeft}`}
                    onClick={() => scroll('left')}
                    aria-label="Прокрутить влево"
                />
                <button
                    className={`${styles.historyArrow} ${styles.arrowRight}`}
                    onClick={() => scroll('right')}
                    aria-label="Прокрутить вправо"
                />
            </div>
        </section>
    )
}