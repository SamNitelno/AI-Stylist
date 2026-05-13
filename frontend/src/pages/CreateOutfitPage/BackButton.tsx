import { Link } from 'react-router-dom'
import styles from './CreateOutfitPage.module.css'

export default function BackButton({ to = '/dashboard' }: { to?: string }) {
    return (
        <Link className={styles.backButton} to={to}>
            <span className={styles.backButtonIcon} />
            Назад
        </Link>
    )
}