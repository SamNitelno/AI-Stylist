import asyncio
import os
from collections.abc import AsyncGenerator
from unittest.mock import MagicMock
from uuid import uuid4

# Set test environment variables BEFORE importing app modules
os.environ.setdefault("DB_USER", "test")
os.environ.setdefault("DB_PASSWORD", "test")
os.environ.setdefault("DB_NAME", "test")
os.environ.setdefault("DB_HOST", "localhost")
os.environ.setdefault("DB_PORT", "5432")
os.environ.setdefault("EMAIL_USERNAME", "test@test.com")
os.environ.setdefault("EMAIL_PASSWORD", "test")
os.environ.setdefault("GOOGLE_CLIENT_ID", "test")
os.environ.setdefault("GOOGLE_CLIENT_SECRET", "test")
os.environ.setdefault("GOOGLE_AUTH_SECRET", "test")
os.environ.setdefault("RESET_PASSWORD_SECRET", "test")
os.environ.setdefault("VERIFICATION_SECRET", "test")

import pytest
import pytest_asyncio
from app.main import app
from app.models.models import Customer, User
from httpx import ASGITransport, AsyncClient


@pytest.fixture(scope="session")
def event_loop():
    """Create an instance of the default event loop for the test session."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest_asyncio.fixture
async def async_client() -> AsyncGenerator[AsyncClient, None]:
    """Async HTTP client for API tests."""
    transport = ASGITransport(app=app)
    async with AsyncClient(
        transport=transport, base_url="http://test"
    ) as client:
        yield client


@pytest.fixture
def mock_user() -> User:
    """Return a non-active mock User instance."""
    user = MagicMock(spec=User)
    user.id = uuid4()
    user.email = "user@example.com"
    user.is_active = False
    user.is_verified = False
    user.is_superuser = False
    user.is_customer = True
    user.role = "customer"
    return user


@pytest.fixture
def active_user() -> User:
    """Return an active mock User instance."""
    user = MagicMock(spec=User)
    user.id = uuid4()
    user.email = "active@example.com"
    user.is_active = True
    user.is_verified = True
    user.is_superuser = False
    user.is_customer = True
    user.role = "customer"
    return user


@pytest.fixture
def completed_customer(active_user: User) -> Customer:
    """Return a completed Customer linked to active_user."""
    customer = MagicMock(spec=Customer)
    customer.user_id = active_user.id
    customer.gender = True
    customer.age = 25
    customer.foot_size = 42
    customer.clothing_size = 50
    customer.hair_color = "blond"
    customer.style_preferences = ["casual", "sport"]
    customer.is_completed = True
    return customer
