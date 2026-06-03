import { motion } from 'framer-motion'
import styles from './HomePage.module.css'
import uploadIcon from '@/assets/icons/UploadOutfitIcon.svg'
import digitalIcon from '@/assets/icons/DigitalWardrobeIcon.svg'
import aiTryonIcon from '@/assets/icons/AITryonIcon.svg'

const cards = [
    {
        icon: uploadIcon,
        title: 'Загрузите образ',
        text: (
            <>
                Поделитесь своими мудбордами,<br />
                вдохновляющими изображениями<br />
                или вещами из текущего гардероба.<br />
                Наш ИИ анализирует текстуру, тон<br />и силуэт.
            </>
        ),
    },
    {
        icon: digitalIcon,
        title: 'Цифровой гардероб',
        text: (
            <>
                Каждая ваша вещь<br />
                каталогизируется и помечается<br />
                стилистическими метаданными,<br />
                создавая живой инвентарь ваших<br />
                модных активов.
            </>
        ),
    },
    {
        icon: aiTryonIcon,
        title: 'Нейронная примерка',
        text: (
            <>
                Создавайте бесконечное<br />
                количество «Образов», сочетая<br />
                имеющиеся вещи с курируемыми<br />
                рекомендациями на вашем<br />
                цифровом двойнике.
            </>
        ),
    },
]

const containerVariants = {
    hidden: {},
    visible: {
        transition: {
            staggerChildren: 0.2,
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

export default function MethodologySection() {
    return (
        <motion.section
            className={styles.methodology}
            initial="hidden"
            whileInView="visible"
            viewport={{ once: true, amount: 0.8 }}
        >
            <motion.div
                className={styles.methodologyHeader}
                variants={{
                    hidden: { opacity: 0, y: 30 },
                    visible: { opacity: 1, y: 0, transition: { duration: 0.6, ease: 'easeOut' as const } },
                }}
            >
                <div className={styles.methodologyLabel}>МЕТОДОЛОГИЯ</div>
                <h2 className={styles.methodologyTitle}>Как работает Стилист</h2>
            </motion.div>

            <motion.div
                className={styles.methodologyCards}
                variants={containerVariants}
            >
                {cards.map((card, idx) => (
                    <motion.div className={styles.methodologyCard} key={idx} variants={cardVariants}>
                        <div className={styles.methodologyCardIcon}>
                            <img
                                src={card.icon}
                                alt=""
                                className={styles.methodologyCardIconImg}
                            />
                        </div>
                        <h3 className={styles.methodologyCardTitle}>{card.title}</h3>
                        <p className={styles.methodologyCardText}>{card.text}</p>
                    </motion.div>
                ))}
            </motion.div>
        </motion.section>
    )
}
