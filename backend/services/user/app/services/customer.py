from app.models.models import Customer, User
from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession


async def save_info(user: User, info: dict, db: AsyncSession) -> None:
    customer = await get_customer(user, db)

    for attr, value in info.items():
        setattr(customer, attr, value)

    await db.commit()


async def get_customer(user: User, db: AsyncSession) -> Customer:
    customer = await user.awaitable_attrs.customer_profile

    if customer is None:
        raise HTTPException(status_code=500, detail="CUSTOMER_DO_NOT_EXISTS")

    return customer


async def get_customer_completed(user: User, db: AsyncSession) -> Customer:

    customer = await get_customer(user, db)

    if not customer.is_completed:
        raise HTTPException(
            status_code=422,
            detail="CUSTOMER_INFO_NOT_COMPLETED",
        )

    return customer
