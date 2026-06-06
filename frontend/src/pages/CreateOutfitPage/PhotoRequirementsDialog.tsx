import { useRef } from 'react'
import styles from './CreateOutfitPage.module.css'

interface PhotoRequirementsDialogProps {
    onClose: () => void
    onBack: () => void
}

export default function PhotoRequirementsDialog({ onClose, onBack }: PhotoRequirementsDialogProps) {
    const fileInputRef = useRef<HTMLInputElement>(null)

    return (
        <div className={styles.dialogOverlay} onClick={onClose}>
            <div className={styles.photoReqDialog} onClick={(e) => e.stopPropagation()}>
                <div className={styles.photoReqHeader}>
                    <h2 className={styles.photoReqTitle}>Требования к фото</h2>
                    <p className={styles.photoReqIntro}>
                        Пожалуйста, убедитесь, что ваше фото соответствует следующим требованиям:
                    </p>
                </div>

                <ul className={styles.requirementsList}>
                    <li className={styles.requirementsListItem}>
                        <strong className={styles.requirementsListLabel}>Форматы файлов</strong>
                        <span className={styles.requirementsListValue}>JPEG, PNG, WEBP</span>
                    </li>
                    <li className={styles.requirementsListItem}>
                        <strong className={styles.requirementsListLabel}>Максимальный размер</strong>
                        <span className={styles.requirementsListValue}>До 15 МБ</span>
                    </li>
                    <li className={styles.requirementsListItem}>
                        <strong className={styles.requirementsListLabel}>Разрешение</strong>
                        <span className={styles.requirementsListValue}>
                            Минимум: 800 × 1200 пикселей<br />
                            Максимум: 4096 × 4096 пикселей
                        </span>
                        <small className={styles.requirementsListNote}>
                            * Изображения будут уменьшены до 1024 × 1536 для ускорения обработки
                        </small>
                    </li>
                </ul>

                <div className={styles.photoReqHighlight}>
                    <h3 className={styles.photoReqHighlightTitle}>Требования к фото</h3>
                    <ul className={styles.highlightList}>
                        <li className={styles.highlightListItem}>Один человек в кадре</li>
                        <li className={styles.highlightListItem}>Фото в полный рост</li>
                        <li className={styles.highlightListItem}>Вертикальное положение стоя</li>
                        <li className={styles.highlightListItem}>Фигура не перекрыта предметами</li>
                        <li className={styles.highlightListItem}>Хорошее освещение</li>
                    </ul>
                </div>

                <div className={styles.photoReqActions}>
                    <button type="button" className={styles.btnCancel} onClick={onBack}>Отмена</button>
                    <button type="button" className={styles.btnUpload} onClick={() => fileInputRef.current?.click()}>
                        Загрузить фото
                    </button>
                    <input
                        ref={fileInputRef}
                        type="file"
                        accept="image/jpeg,image/png,image/webp"
                        className={styles.visuallyHidden}
                    />
                </div>
            </div>
        </div>
    )
}
