import { useState } from 'react'
import styles from './CreateOutfitPage.module.css'
import OutfitSlot from './OutfitSlot'
import AddItemDialog from './AddItemDialog'
import bodyImage from '@/assets/images/BodyImage.png'
import tryOnIcon from '@/assets/icons/TryOnIcon.svg'

export default function OutfitBuilder() {
    const [activeSlot, setActiveSlot] = useState<string | null>(null)

    return (
        <>
            <div
                className={styles.outfitBuilder}
                style={{ backgroundImage: `url(${bodyImage})` }}
            >
                {/* Головной убор */}
                <OutfitSlot label="Головной убор" onClick={() => setActiveSlot('Головной убор')} />

                {/* Ряд: Аксессуар 1, Верх, Верх, Аксессуар 2 */}
                <div className={styles.slotRow}>
                    <OutfitSlot label="Аксессуар 1" onClick={() => setActiveSlot('Аксессуар 1')} />
                    <OutfitSlot label="Верх" onClick={() => setActiveSlot('Верх')} />
                    <OutfitSlot label="Верх" onClick={() => setActiveSlot('Верх')} />
                    <OutfitSlot label="Аксессуар 2" onClick={() => setActiveSlot('Аксессуар 2')} />
                </div>

                {/* Низ (два элемента) */}
                <div className={`${styles.slotRow} ${styles.slotRowBottoms}`}>
                    <OutfitSlot label="Низ" onClick={() => setActiveSlot('Низ')} />
                    <OutfitSlot label="Низ" onClick={() => setActiveSlot('Низ')} />
                </div>

                {/* Обувь */}
                <OutfitSlot label="Обувь" onClick={() => setActiveSlot('Обувь')} />

                {/* Кнопки действий */}
                <div className={styles.actionButtons}>
                    <button className={styles.actionBtn} disabled>Сохранить комплект</button>
                    <button className={`${styles.actionBtn} ${styles.actionBtnTryon}`} onClick={() => setActiveSlot('tryon')}>
                        <img className={styles.actionBtnIcon} aria-hidden="true" src={tryOnIcon}/>
                        <span className={styles.actionBtnText}>
                            <span className={styles.actionBtnTextLg}>Примерить</span>
                            <span className={styles.actionBtnTextSm}> </span>
                            <span className={styles.actionBtnTextLg}>комплект</span>
                        </span>
                    </button>
                </div>
            </div>

            {activeSlot && (
                <AddItemDialog onClose={() => setActiveSlot(null)} />
            )}
        </>
    )
}