import { Link } from 'react-router-dom'
import styles from './TokensPage.module.css'

export default function BackButton({ to = '/dashboard' }: { to?: string }) {
    return (
        <Link className={styles.backBtn} to={to}>
            <span className={styles.backBtnIcon} />
            Назад
        </Link>
    )
}