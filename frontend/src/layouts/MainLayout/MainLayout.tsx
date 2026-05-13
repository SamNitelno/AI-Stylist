import { useState } from 'react'
import { Outlet } from 'react-router-dom'
import Header from './Header'
import Footer from './Footer'
import AuthModal from '@/shared/ui/AuthModal/AuthModal'
import styles from './styles.module.css'

export default function MainLayout() {
    const [isAuthModalOpen, setAuthModalOpen] = useState(false)

    return (
        <div className={styles.page}>
            <Header onLoginClick={() => setAuthModalOpen(true)} />
            <main className={styles.mainContent}>
                <Outlet />
            </main>
            <Footer />
            <AuthModal isOpen={isAuthModalOpen} onClose={() => setAuthModalOpen(false)} />
        </div>
    )
}