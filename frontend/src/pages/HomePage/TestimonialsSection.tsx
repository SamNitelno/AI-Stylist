import { motion } from 'framer-motion'
import styles from './HomePage.module.css'
import elenaM from '@/assets/images/ElenaM.png'
import julianV from '@/assets/images/JulianV.png'
import sashaK from '@/assets/images/SahaK.png'

interface Testimonial {
    avatar: string
    name: string
    role: string
    text: string
}

const testimonials: Testimonial[] = [
    {
        avatar: elenaM,
        name: 'ЕЛЕНА МОРЕТТИ',
        role: 'КРЕАТИВНЫЙ ДИРЕКТОР, МИЛАН',
        text: '«Нейронная примерка предложила такие сочетания, которые я бы никогда не решилась попробовать сама, но они ощущались более моим стилем, чем что-либо еще».',
    },
    {
        avatar: julianV,
        name: 'ДЖУЛИАН ВЭНС',
        role: 'АРХИТЕКТОР, НЬЮ-ЙОРК',
        text: '«Наконец-то цифровой гардероб, который не похож на таблицу. Это похоже на галерею моих собственных возможностей».',
    },
    {
        avatar: sashaK,
        name: 'САША К.',
        role: 'СТИЛИСТ, ЛОНДОН',
        text: '«Это полностью изменило мой подход к покупкам. Теперь я покупаю только то, что вписывается в созданный ИИ мудборд».',
    },
]

const containerVariants = {
    hidden: {},
    visible: {
        transition: {
            staggerChildren: 0.15,
        },
    },
}

const cardVariants = {
    hidden: { opacity: 0, y: 40 },
    visible: {
        opacity: 1,
        y: 0,
        transition: { duration: 0.6, ease: 'easeOut' as const },
    },
}

export default function TestimonialsSection() {
    return (
        <motion.section
            className={styles.testimonials}
            initial="hidden"
            whileInView="visible"
            viewport={{ once: true, amount: 0.8 }}
        >
            <motion.div
                className={styles.testimonialsHeader}
                variants={{
                    hidden: { opacity: 0, y: 30 },
                    visible: { opacity: 1, y: 0, transition: { duration: 0.6, ease: 'easeOut' as const } },
                }}
            >
                <h2 className={styles.testimonialsTitle}>Отзывы сообщества</h2>
                <p className={styles.testimonialsSubtitle}>Мнения наших первых пользователей.</p>
            </motion.div>

            <motion.div className={styles.testimonialsList} variants={containerVariants}>
                {testimonials.map((t, i) => (
                    <motion.div className={styles.testimonialCard} key={i} variants={cardVariants}>
                        <div className={styles.testimonialAvatar}>
                            <img src={t.avatar} alt={t.name} />
                        </div>
                        <blockquote className={styles.testimonialText}>{t.text}</blockquote>
                        <div className={styles.testimonialAuthor}>
                            <span className={styles.testimonialName}>{t.name}</span>
                            <span className={styles.testimonialRole}>{t.role}</span>
                        </div>
                    </motion.div>
                ))}
            </motion.div>
        </motion.section>
    )
}