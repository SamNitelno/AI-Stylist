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
                        <label className={styles.checkboxItem}>
                            <input type="checkbox" name="category" value="outerwear" />
                            <span className={styles.checkboxItemText}>Верхняя одежда</span>
                        </label>
                        <label className={styles.checkboxItem}>
                            <input type="checkbox" name="category" value="bottoms" defaultChecked />
                            <span className={styles.checkboxItemText}>Низ</span>
                        </label>
                        <label className={styles.checkboxItem}>
                            <input type="checkbox" name="category" value="shoes" />
                            <span className={styles.checkboxItemText}>Обувь</span>
                        </label>
                        <label className={styles.checkboxItem}>
                            <input type="checkbox" name="category" value="accessories" />
                            <span className={styles.checkboxItemText}>Аксессуары</span>
                        </label>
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
                    <div className={styles.sizeOptions} role="radiogroup" aria-label="EU размеры">
                        <label className={styles.sizeBtn}>
                            <input type="radio" name="size" value="38" />
                            <span>EU 38</span>
                        </label>
                        <label className={`${styles.sizeBtn} ${styles.sizeBtnActive}`}>
                            <input type="radio" name="size" value="40" defaultChecked />
                            <span>EU 40</span>
                        </label>
                        <label className={styles.sizeBtn}>
                            <input type="radio" name="size" value="42" />
                            <span>EU 42</span>
                        </label>
                    </div>
                    <div className={styles.scrollIndicator}>
                        <div className={styles.scrollIndicatorThumb}></div>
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
                    <ul className={styles.colorSwatchList}>
                        <li><button className={styles.colorSwatch} style={{ backgroundColor: '#282828' }} aria-label="Чёрный"></button></li>
                        <li><button className={styles.colorSwatch} style={{ backgroundColor: '#FFFFFF' }} aria-label="Белый"></button></li>
                        <li><button className={styles.colorSwatch} style={{ backgroundColor: '#684741' }} aria-label="Коричневый"></button></li>
                        <li><button className={styles.colorSwatch} style={{ backgroundColor: '#218DC3' }} aria-label="Синий"></button></li>
                    </ul>
                    <div className={styles.scrollIndicator}>
                        <div className={styles.scrollIndicatorThumb}></div>
                    </div>
                </fieldset>

                {/* Пол */}
                <fieldset className={styles.filterGroup}>
                    <legend className={styles.filterGroupLabel}>ПОЛ</legend>
                    <div className={styles.genderOptions} role="radiogroup" aria-label="Выбор пола">
                        <label className={styles.genderBtn}>
                            <input type="radio" name="gender" value="male" />
                            <span>Мужской</span>
                        </label>
                        <label className={`${styles.genderBtn} ${styles.genderBtnActive}`}>
                            <input type="radio" name="gender" value="unisex" defaultChecked />
                            <span>Унисекс</span>
                        </label>
                        <label className={styles.genderBtn}>
                            <input type="radio" name="gender" value="female" />
                            <span>Женский</span>
                        </label>
                    </div>
                    <div className={`${styles.scrollIndicator} ${styles.scrollIndicatorSmall}`}>
                        <div className={styles.scrollIndicatorThumb}></div>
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