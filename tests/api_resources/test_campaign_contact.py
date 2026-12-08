# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from retell import Retell, AsyncRetell
from tests.utils import assert_matches_type
from retell.types import (
    CampaignContactGetResponse,
    CampaignContactListResponse,
    CampaignContactStopResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestCampaignContact:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Retell) -> None:
        campaign_contact = client.campaign_contact.list(
            campaign_id="campaign_id",
        )
        assert_matches_type(CampaignContactListResponse, campaign_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Retell) -> None:
        campaign_contact = client.campaign_contact.list(
            campaign_id="campaign_id",
            filter_criteria={
                "campaign_contact_id": {
                    "op": "eq",
                    "type": "string",
                    "value": "value",
                },
                "connected": {
                    "op": "eq",
                    "type": "boolean",
                    "value": True,
                },
                "contact_id": {
                    "op": "eq",
                    "type": "string",
                    "value": "value",
                },
                "contacted": {
                    "op": "eq",
                    "type": "boolean",
                    "value": True,
                },
                "created_timestamp": {
                    "op": "eq",
                    "type": "number",
                    "value": 0,
                },
                "current_node_id": {
                    "op": "eq",
                    "type": "string",
                    "value": "value",
                },
                "failed_reason": {
                    "op": "in",
                    "type": "enum",
                    "value": ["duplicated"],
                },
                "phone_number": {
                    "op": "eq",
                    "type": "string",
                    "value": "value",
                },
                "stage": {
                    "op": "in",
                    "type": "enum",
                    "value": ["pending_validation"],
                },
            },
            limit=1,
            pagination_key="pagination_key",
            sort_order="asc",
        )
        assert_matches_type(CampaignContactListResponse, campaign_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Retell) -> None:
        response = client.campaign_contact.with_raw_response.list(
            campaign_id="campaign_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign_contact = response.parse()
        assert_matches_type(CampaignContactListResponse, campaign_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Retell) -> None:
        with client.campaign_contact.with_streaming_response.list(
            campaign_id="campaign_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign_contact = response.parse()
            assert_matches_type(CampaignContactListResponse, campaign_contact, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            client.campaign_contact.with_raw_response.list(
                campaign_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get(self, client: Retell) -> None:
        campaign_contact = client.campaign_contact.get(
            campaign_contact_id="campaign_contact_id",
            campaign_id="campaign_id",
        )
        assert_matches_type(CampaignContactGetResponse, campaign_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_get(self, client: Retell) -> None:
        response = client.campaign_contact.with_raw_response.get(
            campaign_contact_id="campaign_contact_id",
            campaign_id="campaign_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign_contact = response.parse()
        assert_matches_type(CampaignContactGetResponse, campaign_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_get(self, client: Retell) -> None:
        with client.campaign_contact.with_streaming_response.get(
            campaign_contact_id="campaign_contact_id",
            campaign_id="campaign_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign_contact = response.parse()
            assert_matches_type(CampaignContactGetResponse, campaign_contact, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_get(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            client.campaign_contact.with_raw_response.get(
                campaign_contact_id="campaign_contact_id",
                campaign_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_contact_id` but received ''"):
            client.campaign_contact.with_raw_response.get(
                campaign_contact_id="",
                campaign_id="campaign_id",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_stop(self, client: Retell) -> None:
        campaign_contact = client.campaign_contact.stop(
            campaign_contact_id="campaign_contact_id",
            campaign_id="campaign_id",
        )
        assert_matches_type(CampaignContactStopResponse, campaign_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_stop(self, client: Retell) -> None:
        response = client.campaign_contact.with_raw_response.stop(
            campaign_contact_id="campaign_contact_id",
            campaign_id="campaign_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign_contact = response.parse()
        assert_matches_type(CampaignContactStopResponse, campaign_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_stop(self, client: Retell) -> None:
        with client.campaign_contact.with_streaming_response.stop(
            campaign_contact_id="campaign_contact_id",
            campaign_id="campaign_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign_contact = response.parse()
            assert_matches_type(CampaignContactStopResponse, campaign_contact, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_stop(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            client.campaign_contact.with_raw_response.stop(
                campaign_contact_id="campaign_contact_id",
                campaign_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_contact_id` but received ''"):
            client.campaign_contact.with_raw_response.stop(
                campaign_contact_id="",
                campaign_id="campaign_id",
            )


class TestAsyncCampaignContact:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncRetell) -> None:
        campaign_contact = await async_client.campaign_contact.list(
            campaign_id="campaign_id",
        )
        assert_matches_type(CampaignContactListResponse, campaign_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncRetell) -> None:
        campaign_contact = await async_client.campaign_contact.list(
            campaign_id="campaign_id",
            filter_criteria={
                "campaign_contact_id": {
                    "op": "eq",
                    "type": "string",
                    "value": "value",
                },
                "connected": {
                    "op": "eq",
                    "type": "boolean",
                    "value": True,
                },
                "contact_id": {
                    "op": "eq",
                    "type": "string",
                    "value": "value",
                },
                "contacted": {
                    "op": "eq",
                    "type": "boolean",
                    "value": True,
                },
                "created_timestamp": {
                    "op": "eq",
                    "type": "number",
                    "value": 0,
                },
                "current_node_id": {
                    "op": "eq",
                    "type": "string",
                    "value": "value",
                },
                "failed_reason": {
                    "op": "in",
                    "type": "enum",
                    "value": ["duplicated"],
                },
                "phone_number": {
                    "op": "eq",
                    "type": "string",
                    "value": "value",
                },
                "stage": {
                    "op": "in",
                    "type": "enum",
                    "value": ["pending_validation"],
                },
            },
            limit=1,
            pagination_key="pagination_key",
            sort_order="asc",
        )
        assert_matches_type(CampaignContactListResponse, campaign_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncRetell) -> None:
        response = await async_client.campaign_contact.with_raw_response.list(
            campaign_id="campaign_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign_contact = await response.parse()
        assert_matches_type(CampaignContactListResponse, campaign_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncRetell) -> None:
        async with async_client.campaign_contact.with_streaming_response.list(
            campaign_id="campaign_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign_contact = await response.parse()
            assert_matches_type(CampaignContactListResponse, campaign_contact, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            await async_client.campaign_contact.with_raw_response.list(
                campaign_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get(self, async_client: AsyncRetell) -> None:
        campaign_contact = await async_client.campaign_contact.get(
            campaign_contact_id="campaign_contact_id",
            campaign_id="campaign_id",
        )
        assert_matches_type(CampaignContactGetResponse, campaign_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_get(self, async_client: AsyncRetell) -> None:
        response = await async_client.campaign_contact.with_raw_response.get(
            campaign_contact_id="campaign_contact_id",
            campaign_id="campaign_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign_contact = await response.parse()
        assert_matches_type(CampaignContactGetResponse, campaign_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_get(self, async_client: AsyncRetell) -> None:
        async with async_client.campaign_contact.with_streaming_response.get(
            campaign_contact_id="campaign_contact_id",
            campaign_id="campaign_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign_contact = await response.parse()
            assert_matches_type(CampaignContactGetResponse, campaign_contact, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_get(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            await async_client.campaign_contact.with_raw_response.get(
                campaign_contact_id="campaign_contact_id",
                campaign_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_contact_id` but received ''"):
            await async_client.campaign_contact.with_raw_response.get(
                campaign_contact_id="",
                campaign_id="campaign_id",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_stop(self, async_client: AsyncRetell) -> None:
        campaign_contact = await async_client.campaign_contact.stop(
            campaign_contact_id="campaign_contact_id",
            campaign_id="campaign_id",
        )
        assert_matches_type(CampaignContactStopResponse, campaign_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_stop(self, async_client: AsyncRetell) -> None:
        response = await async_client.campaign_contact.with_raw_response.stop(
            campaign_contact_id="campaign_contact_id",
            campaign_id="campaign_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign_contact = await response.parse()
        assert_matches_type(CampaignContactStopResponse, campaign_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_stop(self, async_client: AsyncRetell) -> None:
        async with async_client.campaign_contact.with_streaming_response.stop(
            campaign_contact_id="campaign_contact_id",
            campaign_id="campaign_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign_contact = await response.parse()
            assert_matches_type(CampaignContactStopResponse, campaign_contact, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_stop(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            await async_client.campaign_contact.with_raw_response.stop(
                campaign_contact_id="campaign_contact_id",
                campaign_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_contact_id` but received ''"):
            await async_client.campaign_contact.with_raw_response.stop(
                campaign_contact_id="",
                campaign_id="campaign_id",
            )
