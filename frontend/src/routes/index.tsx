// frontend/src/routes/index.tsx
import { lazy, Suspense } from 'react'
import { Routes, Route } from 'react-router-dom'
import MainLayout from '@/layouts/MainLayout/MainLayout'

const HomePage = lazy(() => import('@/pages/HomePage/HomePage'))

const CatalogPage = lazy(() => import('@/pages/CatalogPage/CatalogPage'))
const DashboardPage = lazy(() => import('@/pages/DashboardPage/DashboardPage'))
const CreateOutfitPage = lazy(() => import('@/pages/CreateOutfitPage/CreateOutfitPage'))
const MyPhotosPage = lazy(() => import('@/pages/MyPhotosPage/MyPhotosPage'))
const MyWardrobePage = lazy(() => import('@/pages/MyWardrobePage/MyWardrobePage'))
const MyTryonsPage = lazy(() => import('@/pages/MyTryonsPage/MyTryonsPage'))
const MyOutfitsPage = lazy(() => import('@/pages/MyOutfitsPage/MyOutfitsPage'))
const FavoritesPage = lazy(() => import('@/pages/FavoritesPage/FavoritesPage'))
const TokensPage = lazy(() => import('@/pages/TokensPage/TokensPage'))
const ConfirmPage = lazy(() => import('@/pages/ConfirmPage/ConfirmPage'))

export default function AppRoutes() {
    return (
        <Suspense fallback={<div>Загрузка...</div>}>
            <Routes>
                <Route element={<MainLayout />}>
                    <Route path="/" element={<HomePage />} />
                    <Route path="/catalog" element={<CatalogPage />} />
                    <Route path="/dashboard" element={<DashboardPage />} />
                    <Route path="/my-photos" element={<MyPhotosPage />} />
                    <Route path="/my-wardrobe" element={<MyWardrobePage />} />
                    <Route path="/my-tryons" element={<MyTryonsPage />} />
                    <Route path="/my-outfits" element={<MyOutfitsPage />} />
                    <Route path="/favorites" element={<FavoritesPage />} />
                    <Route path="/tokens" element={<TokensPage />} />
                    <Route path="/create-outfit" element={<CreateOutfitPage />} />
                </Route>
                <Route path="/confirm" element={<ConfirmPage />} />
            </Routes>
        </Suspense>
    )
}