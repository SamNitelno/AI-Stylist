import styles from './CreateOutfitPage.module.css'

interface OutfitSlotProps {
    label: string
    className?: string
    onClick?: () => void
}

export default function OutfitSlot({ label, className, onClick }: OutfitSlotProps) {
    return (
        <button
            className={`${styles.outfitSlot} ${className ?? ''}`}
            aria-label={`Выбрать ${label}`}
            onClick={onClick}
        >
            <span className={styles.slotIcon} />
            <span className={styles.slotLabel}>{label}</span>
        </button>
    )
}