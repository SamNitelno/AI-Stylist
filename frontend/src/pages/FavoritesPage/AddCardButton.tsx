import styles from './FavoritesPage.module.css'

interface AddCardButtonProps {
    text: string
    width?: number
    height?: number
}

export default function AddCardButton({ text, width = 240, height = 320 }: AddCardButtonProps) {
    return (
        <li className={styles.addCard} style={{ width: `${width}px`, height: `${height}px` }}>
            <button className={styles.addCardBtn}>
                <span className={styles.addCardIcon}></span>
                <span>{text}</span>
            </button>
        </li>
    )
}