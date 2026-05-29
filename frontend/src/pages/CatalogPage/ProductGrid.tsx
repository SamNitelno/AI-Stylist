import styles from './CatalogPage.module.css'
import ProductCard from './ProductCard'
import modesIcon from '@/assets/icons/ModesIcon.svg'

const products = Array.from({ length: 8 }, () => ({
    image: 'https://placehold.co/187x261',
    name: 'Camel Coat',
    price: '$1,450',
    category: 'Верхняя одежда',
    rating: 4.9,
}))

export default function ProductGrid() {
    return (
        <section className={styles.catalog}>
            <div className={styles.catalogControls}>
                <div className={styles.search}>
                    <img src={modesIcon} alt="Поиск" className={styles.searchIcon} />
                    <input type="search" placeholder="Поиск по коллекции..." className={styles.searchInput} />
                </div>
                <div className={styles.sorting}>
                    <span className={styles.sortingLabel}>СОРТИРОВКА</span>
                    <div className={`${styles.selectWrapper} ${styles.selectWrapperSort}`}>
                        <select className={styles.select}>
                            <option>Новинки редакции</option>
                            <option>По цене (возрастание)</option>
                            <option>По цене (убывание)</option>
                        </select>
                    </div>
                </div>
            </div>

            <ul className={styles.catalogGrid}>
                {products.map((product, idx) => (
                    <ProductCard key={idx} {...product} />
                ))}
            </ul>

            <div className={styles.catalogLoadMore}>
                <button className={styles.btnLoadMore}>ЗАГРУЗИТЬ ЕЩЁ</button>
            </div>
        </section>
    )
}