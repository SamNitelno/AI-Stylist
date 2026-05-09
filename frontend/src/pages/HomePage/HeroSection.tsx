import { Link } from 'react-router-dom'
import styles from './HomePage.module.css'
import fashionPhotography from '@/assets/images/EditorialFashionPhotography.png'

export default function HeroSection() {
    return (
        <section className={styles.hero}>
            <div className={styles.heroText}>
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
            </div>
            <div className={styles.heroMedia}>
                <div className={styles.heroImageWrapper}>
                    <img className={styles.heroImage} src={fashionPhotography} alt="Модель" />
                </div>
            </div>
        </section>
    )
}