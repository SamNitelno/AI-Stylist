import { Link } from 'react-router-dom'
import styles from './HomePage.module.css'

export default function HeroSection() {
    return (
        <section className={styles.hero}>
            <div className={styles.heroMedia}>
                <div className={styles.heroBlurCircle}></div>
                <div className={styles.heroImageWrapper}>
                    <img className={styles.heroImage} src="https://placehold.co/465x582" alt="Модель" />
                </div>
            </div>
            <div className={styles.heroText}>
                <h1 className={styles.heroTitle}>
                    <span className={styles.heroTitleLine}>Ваш<br/>персональный<br/></span>
                    <span className={styles.heroTitleAccent}>ИИ</span>
                    <span className={styles.heroTitleLine}>-стилист</span>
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
        </section>
    )
}