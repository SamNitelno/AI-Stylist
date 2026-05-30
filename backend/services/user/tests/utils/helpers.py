"""Test helpers for dependency overrides and auth headers."""

from unittest.mock import AsyncMock

from app.core.db import get_async_session
from app.main import app
from app.models.models import Customer, User
from app.services.user.user import current_active_user


def override_current_active_user(user: User):
    """Override the current_active_user dependency."""

    async def _get_user():
        return user

    return _get_user


def override_get_async_session():
    """Override get_async_session with a mock session."""

    async def _get_session():
        mock_session = AsyncMock()
        yield mock_session

    return _get_session


def setup_customer_dependencies(
    active_user: User, customer: Customer | None = None
):
    """Override dependencies for /api/v1/customers/* endpoints.

    Usage inside a test:
        setup_customer_dependencies(active_user, completed_customer)
        # ... run test ...
        teardown_customer_dependencies()
    """
    app.dependency_overrides[current_active_user] = (
        override_current_active_user(active_user)
    )
    app.dependency_overrides[get_async_session] = override_get_async_session()

    # Attach customer_profile to the user mock if provided
    if customer is not None:
        active_user.awaitable_attrs = AsyncMock()
        active_user.awaitable_attrs.customer_profile = customer


def teardown_customer_dependencies():
    """Remove all dependency overrides."""
    app.dependency_overrides.clear()


def auth_headers(token: str) -> dict[str, str]:
    """Return authorization headers for a given token."""
    return {"Authorization": f"Bearer {token}"}
