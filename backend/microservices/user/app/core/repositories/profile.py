from uuid import UUID

from app.models.models import CustomerProfile, User
from app.schemas.profile import ProfileInfo
from sqlalchemy import update
from sqlalchemy.ext.asyncio import AsyncSession


class NotCompletedException(Exception):
    pass


class ProfileRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def save_info(self, user: User, profile_info: ProfileInfo) -> None:
        dumped_info = profile_info.model_dump()

        await self.db.execute(
            update(CustomerProfile)
            .where(CustomerProfile.user_id == user.id)
            .values(**dumped_info)
        )

    async def update_info(self, user: User, profile_info: ProfileInfo) -> None:
        updated_info = {
            k: v for k, v in profile_info.model_dump().items() if v is not None
        }

        await self.db.execute(
            update(CustomerProfile)
            .where(CustomerProfile.user_id == user.id)
            .values(**updated_info)
        )

    async def get_customer_completed(self, user: User) -> ProfileInfo | None:

        user = await self.db.get(User, user.id)
        profile: CustomerProfile = await user.awaitable_attrs.customer_profile

        if not profile.is_completed:
            raise NotCompletedException

        return ProfileInfo(
            gender=profile.gender,
            age=profile.age,
            foot_size=profile.foot_size,
            clothing_size=profile.clothing_size,
            hair_color=profile.hair_color,
            style_preferences=profile.style_preferences,
        )
