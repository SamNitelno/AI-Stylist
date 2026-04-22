from uuid import UUID

from app.models.models import Customer
from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession


async def save_info(user_id: UUID, info: dict, db: AsyncSession) -> None:
    customer = await get_customer(user_id, db)
    for attr, value in info.items():
        setattr(customer, attr, value)
    await db.commit()


async def get_customer(user_id: UUID, db: AsyncSession) -> Customer:
    customer: Customer | None = (
        await db.execute(select(Customer).where(Customer.user_id == user_id))
    ).scalar_one_or_none()

    if customer is None:
        raise HTTPException(status_code=500, detail="CUSTOMER_DO_NOT_EXISTS")

    return customer


async def get_customer_completed(user_id: UUID, db: AsyncSession) -> Customer:

    customer = await get_customer(user_id, db)

    if not customer.is_completed:
        raise HTTPException(
            status_code=422,
            detail="CUSTOMER_INFO_NOT_COMPLETED",
        )

    return customer
