import styles from './HomePage.module.css'

interface Testimonial {
    avatar: string
    name: string
    role: string
    text: string
}

const testimonials: Testimonial[] = [
    {
        avatar: 'https://placehold.co/64x64',
        name: 'ЕЛЕНА МОРЕТТИ',
        role: 'КРЕАТИВНЫЙ ДИРЕКТОР, МИЛАН',
        text: '«Нейронная примерка предложила такие сочетания, которые я бы никогда не решилась попробовать сама, но они ощущались более моим стилем, чем что-либо еще».',
    },
    {
        avatar: 'https://placehold.co/64x64',
        name: 'ДЖУЛИАН ВЭНС',
        role: 'АРХИТЕКТОР, НЬЮ-ЙОРК',
        text: '«Наконец-то цифровой гардероб, который не похож на таблицу. Это похоже на галерею моих собственных возможностей».',
    },
    {
        avatar: 'https://placehold.co/64x64',
        name: 'САША К.',
        role: 'СТИЛИСТ, ЛОНДОН',
        text: '«Это полностью изменило мой подход к покупкам. Теперь я покупаю только то, что вписывается в созданный ИИ мудборд».',
    },
]

export default function TestimonialsSection() {
    return (
        <section className={styles.testimonials}>
            <div className={styles.testimonialsHeader}>
                <h2 className={styles.testimonialsTitle}>Отзывы сообщества</h2>
                <p className={styles.testimonialsSubtitle}>Мнения наших первых пользователей.</p>
            </div>

            <div className={styles.testimonialsList}>
                {testimonials.map((t, i) => (
                    <div className={styles.testimonialCard} key={i}>
                        <div className={styles.testimonialAvatar}>
                            <img src={t.avatar} alt={t.name} />
                        </div>
                        <blockquote className={styles.testimonialText}>{t.text}</blockquote>
                        <div className={styles.testimonialAuthor}>
                            <span className={styles.testimonialName}>{t.name}</span>
                            <span className={styles.testimonialRole}>{t.role}</span>
                        </div>
                    </div>
                ))}
            </div>
        </section>
    )
}