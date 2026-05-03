import styles from './HomePage.module.css'

export default function CTASection() {
    return (
        <section className={styles.cta}>
            <div className={styles.ctaInner}>
                <h2 className={styles.ctaTitle}>Готовы к примерке?</h2>
                <button className={styles.ctaButton}>Перейти к примерке</button>
            </div>
        </section>
    )
}