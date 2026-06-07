import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import styles from './CreateOutfitPage.module.css'
import catalogBlack from '@/assets/icons/CatalogBlack.svg'
import favoritesItem from '@/assets/icons/FavoritesIconSmall.svg'
import loadBlack from '@/assets/icons/LoadBlack.svg'
import PhotoRequirementsDialog from './PhotoRequirementsDialog'

interface AddItemDialogProps {
    onClose: () => void
    onItemSelect?: (url: string) => void
}

export default function AddItemDialog({ onClose, onItemSelect }: AddItemDialogProps) {
    const navigate = useNavigate()
    const [showUpload, setShowUpload] = useState(false)

    if (showUpload) {
        return (
            <PhotoRequirementsDialog
                onClose={onClose}
                onBack={() => setShowUpload(false)}
                onItemSelect={(url) => { onItemSelect?.(url); onClose() }}
            />
        )
    }

    return (
        <div className={styles.dialogOverlay} onClick={onClose}>
            <div className={styles.dialog} onClick={(e) => e.stopPropagation()}>
                <h2 className={styles.dialogTitle}>Добавить вещь</h2>
                <ul className={styles.dialogOptions}>
                    <li className={styles.dialogOption}>
                        <button className={styles.dialogOptionBtn} type="button" onClick={() => { navigate('/catalog'); onClose() }}>
                            <img className={styles.dialogOptionIcon} src={catalogBlack} alt="" />
                            <span className={styles.dialogOptionText}>
                                <span className={styles.dialogOptionLabel}>Выбрать из каталога</span>
                                <span className={styles.dialogOptionDesc}>Посмотреть <strong>доступные</strong> вещи</span>
                            </span>
                        </button>
                    </li>
                    <li className={styles.dialogOption}>
                        <button className={styles.dialogOptionBtn} type="button" onClick={() => { navigate('/favorites'); onClose() }}>
                            <img className={`${styles.dialogOptionIcon} ${styles.dialogOptionIconFav}`} src={favoritesItem} alt="" />
                            <span className={styles.dialogOptionText}>
                                <span className={styles.dialogOptionLabel}>Выбрать из избранного</span>
                                <span className={styles.dialogOptionDesc}>Выберете избранную одежду</span>
                            </span>
                        </button>
                    </li>
                    <li className={styles.dialogOption}>
                        <button className={styles.dialogOptionBtn} type="button" onClick={() => setShowUpload(true)}>
                            <img className={styles.dialogOptionIcon} src={loadBlack} alt="" />
                            <span className={styles.dialogOptionText}>
                                <span className={styles.dialogOptionLabel}>Загрузить свою вещь</span>
                                <span className={styles.dialogOptionDesc}>Загрузить фото своей одежды</span>
                            </span>
                        </button>
                    </li>
                </ul>
            </div>
        </div>
    )
}
