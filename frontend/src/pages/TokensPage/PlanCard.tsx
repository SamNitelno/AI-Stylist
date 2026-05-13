import styles from './TokensPage.module.css'

interface PlanCardProps {
    type: 'oneTime' | 'basic' | 'pro'
    title: string
}

const typeClassMap = {
    oneTime: styles.oneTime,
    basic: styles.basic,
    pro: styles.pro,
}

export default function PlanCard({ type, title }: PlanCardProps) {
    return (
        <article className={`${styles.planCard} ${typeClassMap[type]}`}>
            <div className={styles.planContent}>
                <h2 className={styles.planTitle}>{title}</h2>
            </div>
        </article>
    )
}