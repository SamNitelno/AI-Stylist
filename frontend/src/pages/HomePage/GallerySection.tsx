import { motion } from 'framer-motion'
import styles from './HomePage.module.css'
import luxuryClothing from '@/assets/images/LuxuryClothing.png'
import fashionAccessories from '@/assets/images/FashionAccessories.png'
import texturedFabric from '@/assets/images/TexturedFabric.png'

const gridVariants = {
    hidden: {},
    visible: {
        transition: {
            staggerChildren: 0.2,
        },
    },
}

const leftItemVariants = {
    hidden: { opacity: 0, x: -60 },
    visible: {
        opacity: 1,
        x: 0,
        transition: { duration: 0.6, ease: 'easeOut' as const },
    },
}

const rightItemVariants = {
    hidden: { opacity: 0, x: 60 },
    visible: {
        opacity: 1,
        x: 0,
        transition: { duration: 0.6, ease: 'easeOut' as const },
    },
}

export default function GallerySection() {
    return (
        <motion.section
            className={styles.gallery}
            initial="hidden"
            whileInView="visible"
            viewport={{ once: true, amount: 0.8 }}
        >
            <motion.div className={styles.galleryGrid} variants={gridVariants}>
                <motion.div
                    className={`${styles.galleryItem} ${styles.galleryItemTall} ${styles.galleryLuxuryItem}`}
                    variants={leftItemVariants}
                >
                    <img
                        className={styles.galleryImage}
                        src={luxuryClothing}
                        alt="Летний выпуск"
                    />
                    <div className={styles.galleryOverlay}>
                        <h3 className={styles.galleryOverlayTitle}>Летний выпуск</h3>
                        <p className={styles.galleryOverlaySub}>Нейронный подбор для тепла.</p>
                    </div>
                </motion.div>

                <motion.div
                    className={`${styles.galleryItem} ${styles.galleryFashionItem}`}
                    variants={rightItemVariants}
                >
                    <img
                        className={styles.galleryImage}
                        src={fashionAccessories}
                        alt="Аксессуары"
                    />
                </motion.div>
                <motion.div
                    className={`${styles.galleryItem} ${styles.galleryFabricItem}`}
                    variants={rightItemVariants}
                >
                    <img
                        className={styles.galleryImage}
                        src={texturedFabric}
                        alt="Ткань"
                    />
                </motion.div>

                <motion.div className={styles.galleryQuote} variants={rightItemVariants}>
                    <blockquote className={styles.galleryQuoteText}>
                        «ИИ — это новый<br />портной»
                    </blockquote>
                    <cite className={styles.galleryQuoteSource}>VOGUE DIGITAL</cite>
                </motion.div>
            </motion.div>
        </motion.section>
    )
}