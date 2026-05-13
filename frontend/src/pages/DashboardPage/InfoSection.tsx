import styles from './DashboardPage.module.css'
import editIcon from '@/assets/icons/DashboardEditIcon.svg'

interface InfoField {
    label: string
    value: string
}

const fields: InfoField[] = [
    { label: 'Пол', value: 'Женский' },
    { label: 'Возраст', value: '25 лет' },
    { label: 'Размер одежды', value: 'S (44)' },
    { label: 'Размер обуви', value: '37' },
    { label: 'Цвет волос', value: 'Русый' },
    { label: 'Стиль одежды', value: 'Casual, Деловой' },
]

export default function InfoSection() {
    return (
        <section className={styles.infoSection}>
            <div className={styles.infoSectionHeader}>
                <h2 className={styles.infoSectionTitle}>Информация о вас</h2>
                <button className={styles.infoSectionEditBtn}>
                    <img className={styles.infoSectionEditIcon} src={editIcon} alt="Редактировать" />
                    <span>Редактировать</span>
                </button>
            </div>
            <div className={styles.infoSectionGrid}>
                {fields.map((f, idx) => (
                    <div className={styles.infoSectionItem} key={idx}>
                        <span className={styles.infoSectionLabel}>{f.label}</span>
                        <span className={styles.infoSectionValue}>{f.value}</span>
                    </div>
                ))}
            </div>
        </section>
    )
}