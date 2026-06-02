"""Data generators for user service tests."""

from uuid import uuid4

from faker import Faker

fake = Faker()


def fake_registration_payload(
    email: str | None = None,
    password: str | None = None,
) -> dict:
    """Generate a valid registration payload."""
    return {
        "email": email or fake.email(),
        "password": password or fake.password(length=12),
    }


def fake_login_payload(
    email: str | None = None,
    password: str | None = None,
) -> dict:
    """Generate a valid login payload."""
    return {
        "username": email or fake.email(),
        "password": password or fake.password(length=12),
    }


def fake_info_payload(
    *,
    gender: bool | None = True,
    age: int | None = 25,
    foot_size: int | None = 42,
    clothing_size: int | None = 50,
    hair_color: str | None = "blond",
    style_preferences: list[str] | None = None,
) -> dict:
    """Generate a valid customer info payload.

    All fields are opt-in via keyword arguments to allow partial payloads
    for PATCH tests.
    """
    payload: dict = {}
    if gender is not None:
        payload["gender"] = gender
    if age is not None:
        payload["age"] = age
    if foot_size is not None:
        payload["foot_size"] = foot_size
    if clothing_size is not None:
        payload["clothing_size"] = clothing_size
    if hair_color is not None:
        payload["hair_color"] = hair_color
    if style_preferences is not None:
        payload["style_preferences"] = style_preferences
    return payload


def fake_user_read(
    *,
    id: str | None = None,
    email: str | None = None,
    is_active: bool = True,
    is_verified: bool = True,
) -> dict:
    """Generate a UserRead-like dict."""
    return {
        "id": id or str(uuid4()),
        "email": email or fake.email(),
        "is_active": is_active,
        "is_superuser": False,
        "is_verified": is_verified,
    }


def fake_token() -> str:
    """Return a fake JWT-like string."""
    return (
        f"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.{fake.uuid4()}.{fake.uuid4()}"
    )
