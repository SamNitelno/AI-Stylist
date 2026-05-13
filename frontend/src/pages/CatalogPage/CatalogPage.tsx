import FiltersSidebar from './FiltersSidebar'
import ProductGrid from './ProductGrid'
import styles from './CatalogPage.module.css'

export default function CatalogPage() {
    return (
        <div className={styles.main}>
            <div className={styles.mainContainer}>
                <FiltersSidebar />
                <ProductGrid />
            </div>
        </div>
    )
}