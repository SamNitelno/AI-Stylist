import tryOnIcon from '@/assets/icons/TryOnIcon.svg'
import './productActions.css'

type Variant = 'photo' | 'fitting' | 'outfit'

interface ProductActionsProps {
    variant?: Variant
}

export default function ProductActions({ variant = 'outfit' }: ProductActionsProps) {
    return (
        <div className="product-actions-overlay">
            <div className="product-actions">
                {variant !== 'fitting' && (
                    <button className="product-actions-btn product-actions-btn--tryon">
                        <img className="product-actions-icon" src={tryOnIcon} alt="" />
                        Примерить
                    </button>
                )}
                {variant !== 'photo' && (
                    <button className="product-actions-btn">
                        Подробнее
                    </button>
                )}
                <button className="product-actions-btn product-actions-btn--delete">
                    Удалить
                </button>
            </div>
        </div>
    )
}
