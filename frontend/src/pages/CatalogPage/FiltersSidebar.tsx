import styles from './CatalogPage.module.css'

export default function FiltersSidebar() {
    return (
        <aside className={styles.filters}>
            <h2 className={styles.filtersTitle}>Фильтры</h2>
            <form className={styles.filtersForm} onSubmit={(e) => e.preventDefault()}>
                {/* Категории */}
                <fieldset className={styles.filterGroup}>
                    <legend className={styles.filterGroupLabel}>КАТЕГОРИИ</legend>
                    <div className={styles.checkboxList}>
                        {['Верхняя одежда', 'Низ', 'Обувь', 'Аксессуары'].map((cat, idx) => (
                            <label className={styles.checkboxItem} key={idx}>
                                <input type="checkbox" name="category" defaultChecked={idx === 0} />
                                <span className={styles.checkboxItemText}>{cat}</span>
                            </label>
                        ))}
                    </div>
                </fieldset>

                {/* Цена */}
                <fieldset className={styles.filterGroup}>
                    <legend className={styles.filterGroupLabel}>ЦЕНА</legend>
                    <div className={styles.priceRange}>
                        <input type="number" placeholder="Мин" className={styles.priceInput} />
                        <span className={styles.priceRangeSeparator}>—</span>
                        <input type="number" placeholder="Макс" className={styles.priceInput} />
                    </div>
                </fieldset>

                {/* Размеры */}
                <fieldset className={styles.filterGroup}>
                    <legend className={styles.filterGroupLabel}>РАЗМЕРЫ</legend>
                    <div className={styles.sizeOptions}>
                        {['38', '40', '42'].map((size, idx) => (
                            <label
                                className={`${styles.sizeBtn} ${idx === 1 ? styles.sizeBtnActive : ''}`}
                                key={size}
                            >
                                <input type="radio" name="size" value={size} defaultChecked={idx === 1} />
                                <span>EU {size}</span>
                            </label>
                        ))}
                    </div>
                </fieldset>

                {/* Страна */}
                <fieldset className={styles.filterGroup}>
                    <legend className={styles.filterGroupLabel}>СТРАНА</legend>
                    <div className={styles.selectWrapper}>
                        <select className={styles.select}>
                            <option>Россия</option>
                            <option>Италия</option>
                            <option>Франция</option>
                        </select>
                    </div>
                </fieldset>

                {/* Цветовая палитра */}
                <fieldset className={styles.filterGroup}>
                    <legend className={styles.filterGroupLabel}>ЦВЕТОВАЯ ПАЛИТРА</legend>
                    <ul className={styles.colorList}>
                        {['#0E0E0E', '#FFFFFF', '#3E2723', '#263238'].map((color, idx) => (
                            <li
                                key={idx}
                                className={styles.colorListItem}
                                style={{ backgroundColor: color }}
                            ></li>
                        ))}
                    </ul>
                </fieldset>

                {/* Пол */}
                <fieldset className={styles.filterGroup}>
                    <legend className={styles.filterGroupLabel}>ПОЛ</legend>
                    <div className={styles.genderOptions}>
                        {['Мужской', 'Унисекс', 'Женский'].map((gender, idx) => (
                            <label
                                className={`${styles.genderBtn} ${idx === 1 ? styles.genderBtnActive : ''}`}
                                key={gender}
                            >
                                <input type="radio" name="gender" defaultChecked={idx === 1} />
                                <span>{gender}</span>
                            </label>
                        ))}
                    </div>
                </fieldset>

                {/* Сезон */}
                <fieldset className={styles.filterGroup}>
                    <legend className={styles.filterGroupLabel}>СЕЗОН</legend>
                    <div className={styles.selectWrapper}>
                        <select className={styles.select}>
                            <option>Осень / Зима</option>
                            <option>Весна / Лето</option>
                        </select>
                    </div>
                </fieldset>
            </form>
        </aside>
    )
}