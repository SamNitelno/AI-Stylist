import styles from './CreateOutfitPage.module.css'

interface OutfitSlotProps {
    label: string
    className?: string
}

export default function OutfitSlot({ label, className }: OutfitSlotProps) {
    return (
        <button className={`${styles.outfitSlot} ${className ?? ''}`} aria-label={`Выбрать ${label}`}>
            <span className={styles.slotIcon} />
            <span className={styles.slotLabel}>{label}</span>
        </button>
    )
}