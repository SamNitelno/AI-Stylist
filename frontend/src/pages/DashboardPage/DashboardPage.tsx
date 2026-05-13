import ProfileSection from './ProfileSection'
import StatsGridSection from './StatsGridSection'
import InfoSection from './InfoSection'
import PhotosSection from './PhotosSection'
import WardrobeSection from './WardrobeSection'
import OutfitsSection from './OutfitsSection'
import HistorySection from './HistorySection'
import styles from './DashboardPage.module.css'

export default function DashboardPage() {
    return (
        <div className={styles.mainContent}>
            <ProfileSection />
            <StatsGridSection />
            <InfoSection />
            <PhotosSection />
            <WardrobeSection />
            <OutfitsSection />
            <HistorySection />
        </div>
    )
}