import { useState, useRef, useEffect } from 'react'
import styles from './CreateOutfitPage.module.css'
import OutfitSlot from './OutfitSlot'
import AddItemDialog from './AddItemDialog'
import bodyImage from '@/assets/images/BodyImage.png'
import tryOnIcon from '@/assets/icons/TryOnIcon.svg'
import { requestTryOn, connectStatusWS, generateUUID, uploadImage } from '../../shared/api/tryOn'
import { useAuth } from '../../shared/hooks/useAuth'

interface SlotItem {
    id: string
    url: string
    label: string
}

const SLOTS = [
    { key: 'headwear', label: 'Головной убор' },
    { key: 'accessory1', label: 'Аксессуар 1' },
    { key: 'top1', label: 'Верх' },
    { key: 'top2', label: 'Верх' },
    { key: 'accessory2', label: 'Аксессуар 2' },
    { key: 'bottom1', label: 'Низ' },
    { key: 'bottom2', label: 'Низ' },
    { key: 'footwear', label: 'Обувь' },
]

const BODY_PART_MAP: Record<string, string> = {
    headwear: 'голова',
    accessory1: 'аксессуар',
    top1: 'верх',
    top2: 'верх',
    accessory2: 'аксессуар',
    bottom1: 'низ',
    bottom2: 'низ',
    footwear: 'обувь',
}

export default function OutfitBuilder() {
    const { user } = useAuth()
    const [activeSlot, setActiveSlot] = useState<string | null>(null)
    const [userImage, setUserImage] = useState<string | null>(null)
    const [slotItems, setSlotItems] = useState<Record<string, SlotItem>>({})
    const [generationId, setGenerationId] = useState<string | null>(null)
    const [status, setStatus] = useState<string | null>(null)
    const [resultUrl, setResultUrl] = useState<string | null>(null)
    const [error, setError] = useState<string | null>(null)
    const [generating, setGenerating] = useState(false)
    const wsRef = useRef<WebSocket | null>(null)
    const hasCompletedRef = useRef(false)
    const fileInputRef = useRef<HTMLInputElement>(null)

    useEffect(() => {
        return () => {
            wsRef.current?.close()
        }
    }, [])

    function handleSlotSelect(slotKey: string) {
        setActiveSlot(slotKey)
    }

    function handleItemSelect(url: string) {
        if (!activeSlot) return
        const slot = SLOTS.find((s) => s.key === activeSlot)
        if (!slot) return
        setSlotItems((prev) => ({
            ...prev,
            [activeSlot]: { id: generateUUID(), url, label: slot.label },
        }))
    }

    function removeSlotItem(slotKey: string) {
        setSlotItems((prev) => {
            const next = { ...prev }
            delete next[slotKey]
            return next
        })
    }

    async function handleUserPhotoUpload(e: React.ChangeEvent<HTMLInputElement>) {
        const file = e.target.files?.[0]
        if (!file) return

        try {
            const result = await uploadImage(file, 'user_photo', 1)
            setUserImage(result.url)
            setError(null)
        } catch (err) {
            setError(err instanceof Error ? err.message : 'Ошибка загрузки фото')
        }
    }

    async function handleTryOn() {
        const items = Object.entries(slotItems).map(([slotKey, item]) => ({
            id: item.id,
            url: item.url,
            type: 'user' as const,
            body_part: BODY_PART_MAP[slotKey],
        }))

        if (!userImage || items.length === 0 || !user?.id) return

        setError(null)
        setResultUrl(null)
        setGenerationId(null)
        setStatus(null)
        setGenerating(true)
        hasCompletedRef.current = false

        try {
            const response = await requestTryOn({
                items,
                user_image_url: userImage,
            })

            setGenerationId(response.id)
            setStatus('ОЖИДАНИЕ')

            wsRef.current = connectStatusWS(
                user.id,
                response.id,
                (msg) => {
                    setStatus(msg.status.toUpperCase())
                    if (msg.status === 'completed') {
                        setResultUrl(msg.result_url || msg.url || null)
                        hasCompletedRef.current = true
                        setGenerating(false)
                        wsRef.current?.close()
                    }
                },
                () => {
                    if (!hasCompletedRef.current) {
                        setError('Соединение закрыто. Попробуйте ещё раз.')
                        setGenerating(false)
                        setGenerationId(null)
                        setStatus(null)
                    }
                },
                () => {
                    setError('Ошибка WebSocket. Попробуйте ещё раз.')
                    setGenerating(false)
                    setGenerationId(null)
                    setStatus(null)
                },
            )
        } catch (err) {
            const msg = err instanceof Error ? err.message : 'Ошибка запроса'
            setError(msg)
            setGenerating(false)
        }
    }

    function resetResult() {
        setResultUrl(null)
        setGenerationId(null)
        setStatus(null)
        setError(null)
        setGenerating(false)
        hasCompletedRef.current = false
    }

    const filledSlots = Object.keys(slotItems).length
    const canTryOn = !!userImage && filledSlots > 0 && !generating

    return (
        <>
            <div
                className={styles.outfitBuilder}
                style={{ backgroundImage: `url(${bodyImage})` }}
            >
                {SLOTS.slice(0, 1).map((slot) => (
                    slotItems[slot.key] ? (
                        <div
                            key={slot.key}
                            className={styles.filledSlot}
                            style={{ backgroundImage: `url("${slotItems[slot.key]!.url}")` }}
                            onClick={() => removeSlotItem(slot.key)}
                        />
                    ) : (
                        <OutfitSlot key={slot.key} label={slot.label} onClick={() => handleSlotSelect(slot.key)} />
                    )
                ))}

                {/* Ряд: Аксессуар 1, Верх, Верх, Аксессуар 2 */}
                <div className={styles.slotRow}>
                    {SLOTS.slice(1, 5).map((slot) => (
                        slotItems[slot.key] ? (
                            <div
                                key={slot.key}
                                className={styles.filledSlot}
                                style={{ backgroundImage: `url("${slotItems[slot.key]!.url}")` }}
                                onClick={() => removeSlotItem(slot.key)}
                            />
                        ) : (
                            <OutfitSlot key={slot.key} label={slot.label} onClick={() => handleSlotSelect(slot.key)} />
                        )
                    ))}
                </div>

                {/* Низ (два элемента) */}
                <div className={`${styles.slotRow} ${styles.slotRowBottoms}`}>
                    {SLOTS.slice(5, 7).map((slot) => (
                        slotItems[slot.key] ? (
                            <div
                                key={slot.key}
                                className={styles.filledSlot}
                                style={{ backgroundImage: `url("${slotItems[slot.key]!.url}")` }}
                                onClick={() => removeSlotItem(slot.key)}
                            />
                        ) : (
                            <OutfitSlot key={slot.key} label={slot.label} onClick={() => handleSlotSelect(slot.key)} />
                        )
                    ))}
                </div>

                {/* Обувь */}
                {SLOTS.slice(7).map((slot) => (
                    slotItems[slot.key] ? (
                        <div
                            key={slot.key}
                            className={styles.filledSlot}
                            style={{ backgroundImage: `url("${slotItems[slot.key]!.url}")` }}
                            onClick={() => removeSlotItem(slot.key)}
                        />
                    ) : (
                        <OutfitSlot key={slot.key} label={slot.label} onClick={() => handleSlotSelect(slot.key)} />
                    )
                ))}

                {/* Моё фото — под Аксессуар 2, на уровне Обувь */}
                <div className={styles.userPhotoSlot}>
                    {userImage ? (
                        <div
                            className={styles.filledSlot}
                            style={{ backgroundImage: `url("${userImage}")` }}
                            onClick={() => setUserImage(null)}
                        />
                    ) : (
                        <button className={styles.outfitSlot} onClick={() => fileInputRef.current?.click()}>
                            <span className={styles.slotIcon} />
                            <span className={styles.slotLabel}>Моё фото</span>
                        </button>
                    )}
                    <input
                        ref={fileInputRef}
                        type="file"
                        accept="image/jpeg,image/png,image/webp"
                        className={styles.visuallyHidden}
                        onChange={handleUserPhotoUpload}
                    />
                </div>

                {/* Кнопки действий */}
                <div className={styles.actionButtons}>
                    <button className={styles.actionBtn} disabled>Сохранить комплект</button>
                    <button
                        className={`${styles.actionBtn} ${styles.actionBtnTryon}`}
                        onClick={handleTryOn}
                        disabled={!canTryOn}
                    >
                        <img className={styles.actionBtnIcon} aria-hidden="true" src={tryOnIcon} />
                        <span className={styles.actionBtnText}>
                            <span className={styles.actionBtnTextLg}>Примерить</span>
                            <span className={styles.actionBtnTextSm}> </span>
                            <span className={styles.actionBtnTextLg}>комплект</span>
                        </span>
                    </button>
                </div>
            </div>

            {/* Прогресс генерации */}
            {generating && (
                <div className={styles.generationOverlay}>
                    <div className={styles.generationCard}>
                        <div className={styles.generationSpinner} />
                        <div className={styles.generationStatus}>{status || 'ЗАПУСК...'}</div>
                        {generationId && (
                            <div className={styles.generationId}>ID: {generationId}</div>
                        )}
                    </div>
                </div>
            )}

            {/* Результат */}
            {resultUrl && (
                <div className={styles.resultSection}>
                    <h2 className={styles.resultTitle}>Результат примерки</h2>
                    <div className={styles.resultImageWrap}>
                        <img src={resultUrl} alt="Результат примерки" className={styles.resultImage} />
                    </div>
                    <button className={styles.resultResetBtn} onClick={resetResult}>
                        Новая примерка
                    </button>
                </div>
            )}

            {/* Ошибка */}
            {error && (
                <div className={styles.generationError}>{error}</div>
            )}

            {/* Диалог добавления вещи */}
            {activeSlot && (
                <AddItemDialog
                    onClose={() => setActiveSlot(null)}
                    onItemSelect={handleItemSelect}
                />
            )}
        </>
    )
}