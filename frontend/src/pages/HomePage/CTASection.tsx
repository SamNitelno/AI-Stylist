import { Link } from 'react-router-dom'
import styles from './HomePage.module.css'

export default function CTASection() {
    return (
        <section className={styles.cta}>
            <div className={styles.ctaInner}>
                <h2 className={styles.ctaTitle}>Готовы к примерке?</h2>
                <Link to="/create-outfit" className={styles.ctaButton}>
                    Перейти к примерке
                </Link>
            </div>
        </section>
    )
}