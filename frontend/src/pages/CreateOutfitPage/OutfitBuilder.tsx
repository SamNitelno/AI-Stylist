import styles from './CreateOutfitPage.module.css'
import OutfitSlot from './OutfitSlot'

export default function OutfitBuilder() {
    return (
        <div
            className={styles.outfitBuilder}
            style={{ backgroundImage: "url('https://placehold.co/732x868')" }}
        >
            {/* Головной убор */}
            <OutfitSlot label="Головной убор" />

            {/* Ряд: Аксессуар 1, Верх, Верх, Аксессуар 2 */}
            <div className={styles.slotRow}>
                <OutfitSlot label="Аксессуар 1" />
                <OutfitSlot label="Верх" />
                <OutfitSlot label="Верх" />
                <OutfitSlot label="Аксессуар 2" />
            </div>

            {/* Низ (два элемента) */}
            <div className={`${styles.slotRow} ${styles.slotRowBottoms}`}>
                <OutfitSlot label="Низ" />
                <OutfitSlot label="Низ" />
            </div>

            {/* Обувь */}
            <OutfitSlot label="Обувь" />

            {/* Кнопка создания */}
            <button className={styles.createButton}>Создать комплект</button>
        </div>
    )
}