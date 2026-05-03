import styles from './CreateOutfitPage.module.css'
import BackButton from './BackButton'
import PageHeading from './PageHeading'
import OutfitBuilder from './OutfitBuilder'
import HistorySection from './HistorySection'

export default function CreateOutfitPage() {
    return (
        <div className={styles.pageContainer}>
            <BackButton />
            <PageHeading />
            <OutfitBuilder />
            <HistorySection />
        </div>
    )
}