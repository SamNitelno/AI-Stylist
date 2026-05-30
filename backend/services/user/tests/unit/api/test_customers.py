"""API tests for customer profile endpoints (/api/v1/customers/me)."""

from unittest.mock import AsyncMock

from app.api.v1 import info as info_module
from httpx import AsyncClient

from tests.utils.generators import fake_info_payload
from tests.utils.helpers import (
    auth_headers,
    setup_customer_dependencies,
    teardown_customer_dependencies,
)


class TestPutCustomerInfo:
    """PUT /api/v1/customers/me"""

    async def test_put_info_success(
        self,
        async_client: AsyncClient,
        active_user,
        completed_customer,
        monkeypatch,
    ):
        """Full update of customer info returns SUCCESS."""
        setup_customer_dependencies(active_user, completed_customer)
        mock_save_info = AsyncMock()
        monkeypatch.setattr(info_module, "save_info", mock_save_info)

        try:
            payload = fake_info_payload()
            response = await async_client.put(
                "/api/v1/customers/me",
                json=payload,
                headers=auth_headers("fake-token"),
            )

            assert response.status_code == 200
            assert response.json() == {"detail": "SUCCESS"}
            mock_save_info.assert_awaited_once()
        finally:
            teardown_customer_dependencies()

    async def test_put_info_unauthorized(self, async_client: AsyncClient):
        """Request without auth returns 401."""
        payload = fake_info_payload()
        response = await async_client.put("/api/v1/customers/me", json=payload)
        assert response.status_code == 401

    async def test_put_info_invalid_age(
        self,
        async_client: AsyncClient,
        active_user,
    ):
        """Age < 16 returns 422 validation error."""
        setup_customer_dependencies(active_user)
        try:
            payload = fake_info_payload(age=15)
            response = await async_client.put(
                "/api/v1/customers/me",
                json=payload,
                headers=auth_headers("fake-token"),
            )
            assert response.status_code == 422
        finally:
            teardown_customer_dependencies()

    async def test_put_info_invalid_foot_size(
        self,
        async_client: AsyncClient,
        active_user,
    ):
        """Foot size out of range returns 422 validation error."""
        setup_customer_dependencies(active_user)
        try:
            payload = fake_info_payload(foot_size=100)
            response = await async_client.put(
                "/api/v1/customers/me",
                json=payload,
                headers=auth_headers("fake-token"),
            )
            assert response.status_code == 422
        finally:
            teardown_customer_dependencies()


class TestPatchCustomerInfo:
    """PATCH /api/v1/customers/me"""

    async def test_patch_info_partial(
        self,
        async_client: AsyncClient,
        active_user,
        completed_customer,
        monkeypatch,
    ):
        """Partial update (age only) returns SUCCESS.

        NOTE: the Info schema requires `gender` because it has no default.
        We include it so the request body passes Pydantic validation.
        """
        setup_customer_dependencies(active_user, completed_customer)
        mock_save_info = AsyncMock()
        monkeypatch.setattr(info_module, "save_info", mock_save_info)

        try:
            payload = {"gender": True, "age": 30}
            response = await async_client.patch(
                "/api/v1/customers/me",
                json=payload,
                headers=auth_headers("fake-token"),
            )

            assert response.status_code == 200
            assert response.json() == {"detail": "SUCCESS"}
            mock_save_info.assert_awaited_once()
        finally:
            teardown_customer_dependencies()

    async def test_patch_info_unauthorized(self, async_client: AsyncClient):
        """Request without auth returns 401.

        NOTE: a valid body (including required `gender`) must be sent,
        otherwise Pydantic validation returns 422 before auth is checked.
        """
        response = await async_client.patch(
            "/api/v1/customers/me",
            json={"gender": True, "age": 30},
        )
        assert response.status_code == 401


class TestGetCustomerInfo:
    """GET /api/v1/customers/me"""

    async def test_get_info_success(
        self,
        async_client: AsyncClient,
        active_user,
        completed_customer,
        monkeypatch,
    ):
        """Retrieve completed customer info."""
        setup_customer_dependencies(active_user, completed_customer)
        mock_get_completed = AsyncMock(return_value=completed_customer)
        monkeypatch.setattr(
            info_module, "get_customer_completed", mock_get_completed
        )

        try:
            response = await async_client.get(
                "/api/v1/customers/me",
                headers=auth_headers("fake-token"),
            )

            assert response.status_code == 200
            data = response.json()
            assert data["gender"] == completed_customer.gender
            assert data["age"] == completed_customer.age
            assert data["foot_size"] == completed_customer.foot_size
        finally:
            teardown_customer_dependencies()

    async def test_get_info_not_completed(
        self,
        async_client: AsyncClient,
        active_user,
        monkeypatch,
    ):
        """Incomplete profile returns 422 CUSTOMER_INFO_NOT_COMPLETED."""
        setup_customer_dependencies(active_user)
        from fastapi import HTTPException

        mock_get_completed = AsyncMock(
            side_effect=HTTPException(
                status_code=422, detail="CUSTOMER_INFO_NOT_COMPLETED"
            )
        )
        monkeypatch.setattr(
            info_module, "get_customer_completed", mock_get_completed
        )

        try:
            response = await async_client.get(
                "/api/v1/customers/me",
                headers=auth_headers("fake-token"),
            )

            assert response.status_code == 422
        finally:
            teardown_customer_dependencies()

    async def test_get_info_unauthorized(self, async_client: AsyncClient):
        """Request without auth returns 401."""
        response = await async_client.get("/api/v1/customers/me")
        assert response.status_code == 401
