import styles from './DashboardPage.module.css'

export default function DashboardFooter() {
    return (
        <footer className={styles.footer}>
            <div className={styles.footerBrand}>
                <div className={styles.footerLogo}>ИИ Стилист</div>
                <div className={styles.footerCopyright}>© 2026 AI Stylist. Все права защищены.</div>
            </div>
            <nav className={styles.footerLinks}>
                <a href="#" className={styles.footerLink}>Условия</a>
                <a href="#" className={styles.footerLink}>Конфиденциальность</a>
                <a href="#" className={styles.footerLink}>Карьера</a>
                <a href="#" className={styles.footerLink}>Пресса</a>
                <a href="#" className={styles.footerLink}>Контакты</a>
            </nav>
        </footer>
    )
}