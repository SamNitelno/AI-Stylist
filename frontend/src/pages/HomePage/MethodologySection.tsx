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

export default function MethodologySection() {
    return (
        <section className={styles.methodology}>
            <div className={styles.methodologyHeader}>
                <div className={styles.methodologyLabel}>МЕТОДОЛОГИЯ</div>
                <h2 className={styles.methodologyTitle}>Как работает Куратор</h2>
            </div>

            <div className={styles.methodologyCards}>
                {cards.map((card, idx) => (
                    <div className={styles.methodologyCard} key={idx}>
                        <div className={styles.methodologyCardIcon}>
                            <img
                                src={card.icon}
                                alt=""
                                className={styles.methodologyCardIconImg}
                            />
                        </div>
                        <h3 className={styles.methodologyCardTitle}>{card.title}</h3>
                        <p className={styles.methodologyCardText}>{card.text}</p>
                    </div>
                ))}
            </div>
        </section>
    )
}
