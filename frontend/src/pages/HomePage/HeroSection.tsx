import { Link } from 'react-router-dom'
import { motion } from 'framer-motion'
import styles from './HomePage.module.css'
import fashionPhotography from '@/assets/images/EditorialFashionPhotography.png'

export default function HeroSection() {
    return (
        <motion.section
            className={styles.hero}
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ duration: 0.8, ease: 'easeOut' }}
        >
            <motion.div
                className={styles.heroText}
                initial={{ opacity: 0, x: -40 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ duration: 0.8, delay: 0.2, ease: 'easeOut' }}
            >
                <h1 className={styles.heroTitle}>
                    <span className={styles.heroTitleLine}>Ваш<br/>персональный<br/></span>
                    <span className={styles.heroTitleAccent}>ИИ-стилист</span>
                </h1>
                <p className={styles.heroSubtitle}>
                    Переосмысление персонального стиля через призму<br/>
                    нейронной эстетики. Курируемый цифровой<br/>
                    гардероб, созданный ИИ специально для вас.
                </p>
                <div className={styles.heroActions}>
                    <Link to="/create-outfit" className={styles.heroCta}>
                        <span className={styles.heroCtaText}>Создать комплект</span>
                    </Link>
                    <a href="#" className={styles.heroLink}>Смотреть отзывы</a>
                </div>
            </motion.div>
            <motion.div
                className={styles.heroMedia}
                initial={{ opacity: 0, x: 40 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ duration: 0.8, delay: 0.4, ease: 'easeOut' }}
            >
                <div className={styles.heroImageWrapper}>
                    <img className={styles.heroImage} src={fashionPhotography} alt="Модель" />
                </div>
            </motion.div>
        </motion.section>
    )
}