import { useState } from 'react'
import styles from './FavoritesPage.module.css'

export default function SectionHeader() {
    const [activeTab, setActiveTab] = useState<'clothes' | 'outfits'>('clothes')

    return (
        <div className={styles.heading}>
            <h1 className={styles.title}>Избранное</h1>
            <div className={styles.tabs}>
                <button
                    className={`${styles.tabBtn} ${activeTab === 'clothes' ? styles.tabBtnActive : ''}`}
                    onClick={() => setActiveTab('clothes')}
                >
                    Одежда
                </button>
                <button
                    className={`${styles.tabBtn} ${activeTab === 'outfits' ? styles.tabBtnActive : ''}`}
                    onClick={() => setActiveTab('outfits')}
                >
                    Образы
                </button>
            </div>
        </div>
    )
}