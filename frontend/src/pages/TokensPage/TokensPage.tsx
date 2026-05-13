import styles from './TokensPage.module.css'
import BackButton from './BackButton'
import PageHeading from './PageHeading'
import PlanCard from './PlanCard'

export default function TokensPage() {
    return (
        <div className={styles.pageContainer}>
            <BackButton />
            <PageHeading />
            <div className={styles.plans}>
                <PlanCard type="oneTime" title="Разовая покупка\nтокены" />
                <PlanCard type="basic" title="Базовая подписка\n500р/месяц" />
                <PlanCard type="pro" title="Pro подписка\n2000р/месяц" />
            </div>
        </div>
    )
}