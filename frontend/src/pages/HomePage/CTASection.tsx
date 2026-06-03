import { Link } from 'react-router-dom'
import { motion } from 'framer-motion'
import styles from './HomePage.module.css'

export default function CTASection() {
    return (
        <motion.section
            className={styles.cta}
            initial={{ opacity: 0, y: 40 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true, amount: 0.8 }}
            transition={{ duration: 0.8, ease: 'easeOut' }}
        >
            <div className={styles.ctaInner}>
                <h2 className={styles.ctaTitle}>Готовы к примерке?</h2>
                <Link to="/create-outfit" className={styles.ctaButton}>
                    Перейти к примерке
                </Link>
            </div>
        </motion.section>
    )
}