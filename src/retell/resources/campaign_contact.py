# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

import httpx

from ..types import campaign_contact_list_params
from .._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from .._utils import path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.campaign_contact_get_response import CampaignContactGetResponse
from ..types.campaign_contact_list_response import CampaignContactListResponse
from ..types.campaign_contact_stop_response import CampaignContactStopResponse

__all__ = ["CampaignContactResource", "AsyncCampaignContactResource"]


class CampaignContactResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> CampaignContactResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#accessing-raw-response-data-eg-headers
        """
        return CampaignContactResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> CampaignContactResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#with_streaming_response
        """
        return CampaignContactResourceWithStreamingResponse(self)

    def list(
        self,
        campaign_id: str,
        *,
        filter_criteria: campaign_contact_list_params.FilterCriteria | Omit = omit,
        limit: int | Omit = omit,
        pagination_key: str | Omit = omit,
        sort_order: Literal["asc", "desc"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignContactListResponse:
        """
        List a campaign's enrolled contacts and where each is in its sequence, with
        filters and pagination. Use get-campaign-contact for one contact.

        Args:
          filter_criteria: Filter criteria for campaign contacts. All conditions are implicitly connected
              with AND.

          pagination_key: Cursor returned by a previous list response.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        return self._post(
            path_template("/list-campaign-contacts/{campaign_id}", campaign_id=campaign_id),
            body=maybe_transform(
                {
                    "filter_criteria": filter_criteria,
                    "limit": limit,
                    "pagination_key": pagination_key,
                    "sort_order": sort_order,
                },
                campaign_contact_list_params.CampaignContactListParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignContactListResponse,
        )

    def get(
        self,
        campaign_contact_id: str,
        *,
        campaign_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignContactGetResponse:
        """
        Retrieve one contact's state within a campaign.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        if not campaign_contact_id:
            raise ValueError(
                f"Expected a non-empty value for `campaign_contact_id` but received {campaign_contact_id!r}"
            )
        return self._get(
            path_template(
                "/get-campaign-contact/{campaign_id}/{campaign_contact_id}",
                campaign_id=campaign_id,
                campaign_contact_id=campaign_contact_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignContactGetResponse,
        )

    def stop(
        self,
        campaign_contact_id: str,
        *,
        campaign_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignContactStopResponse:
        """Stop one contact's run through a campaign.

        Terminal for the contact - no further
        attempt is scheduled, and a call or chat already in flight finishes without
        advancing it. Applies to a contact pending validation, enrolled, or in progress;
        a contact on any other terminal stage returns 409.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        if not campaign_contact_id:
            raise ValueError(
                f"Expected a non-empty value for `campaign_contact_id` but received {campaign_contact_id!r}"
            )
        return self._post(
            path_template(
                "/stop-campaign-contact/{campaign_id}/{campaign_contact_id}",
                campaign_id=campaign_id,
                campaign_contact_id=campaign_contact_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignContactStopResponse,
        )


class AsyncCampaignContactResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncCampaignContactResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncCampaignContactResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncCampaignContactResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#with_streaming_response
        """
        return AsyncCampaignContactResourceWithStreamingResponse(self)

    async def list(
        self,
        campaign_id: str,
        *,
        filter_criteria: campaign_contact_list_params.FilterCriteria | Omit = omit,
        limit: int | Omit = omit,
        pagination_key: str | Omit = omit,
        sort_order: Literal["asc", "desc"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignContactListResponse:
        """
        List a campaign's enrolled contacts and where each is in its sequence, with
        filters and pagination. Use get-campaign-contact for one contact.

        Args:
          filter_criteria: Filter criteria for campaign contacts. All conditions are implicitly connected
              with AND.

          pagination_key: Cursor returned by a previous list response.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        return await self._post(
            path_template("/list-campaign-contacts/{campaign_id}", campaign_id=campaign_id),
            body=await async_maybe_transform(
                {
                    "filter_criteria": filter_criteria,
                    "limit": limit,
                    "pagination_key": pagination_key,
                    "sort_order": sort_order,
                },
                campaign_contact_list_params.CampaignContactListParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignContactListResponse,
        )

    async def get(
        self,
        campaign_contact_id: str,
        *,
        campaign_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignContactGetResponse:
        """
        Retrieve one contact's state within a campaign.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        if not campaign_contact_id:
            raise ValueError(
                f"Expected a non-empty value for `campaign_contact_id` but received {campaign_contact_id!r}"
            )
        return await self._get(
            path_template(
                "/get-campaign-contact/{campaign_id}/{campaign_contact_id}",
                campaign_id=campaign_id,
                campaign_contact_id=campaign_contact_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignContactGetResponse,
        )

    async def stop(
        self,
        campaign_contact_id: str,
        *,
        campaign_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignContactStopResponse:
        """Stop one contact's run through a campaign.

        Terminal for the contact - no further
        attempt is scheduled, and a call or chat already in flight finishes without
        advancing it. Applies to a contact pending validation, enrolled, or in progress;
        a contact on any other terminal stage returns 409.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        if not campaign_contact_id:
            raise ValueError(
                f"Expected a non-empty value for `campaign_contact_id` but received {campaign_contact_id!r}"
            )
        return await self._post(
            path_template(
                "/stop-campaign-contact/{campaign_id}/{campaign_contact_id}",
                campaign_id=campaign_id,
                campaign_contact_id=campaign_contact_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignContactStopResponse,
        )


class CampaignContactResourceWithRawResponse:
    def __init__(self, campaign_contact: CampaignContactResource) -> None:
        self._campaign_contact = campaign_contact

        self.list = to_raw_response_wrapper(
            campaign_contact.list,
        )
        self.get = to_raw_response_wrapper(
            campaign_contact.get,
        )
        self.stop = to_raw_response_wrapper(
            campaign_contact.stop,
        )


class AsyncCampaignContactResourceWithRawResponse:
    def __init__(self, campaign_contact: AsyncCampaignContactResource) -> None:
        self._campaign_contact = campaign_contact

        self.list = async_to_raw_response_wrapper(
            campaign_contact.list,
        )
        self.get = async_to_raw_response_wrapper(
            campaign_contact.get,
        )
        self.stop = async_to_raw_response_wrapper(
            campaign_contact.stop,
        )


class CampaignContactResourceWithStreamingResponse:
    def __init__(self, campaign_contact: CampaignContactResource) -> None:
        self._campaign_contact = campaign_contact

        self.list = to_streamed_response_wrapper(
            campaign_contact.list,
        )
        self.get = to_streamed_response_wrapper(
            campaign_contact.get,
        )
        self.stop = to_streamed_response_wrapper(
            campaign_contact.stop,
        )


class AsyncCampaignContactResourceWithStreamingResponse:
    def __init__(self, campaign_contact: AsyncCampaignContactResource) -> None:
        self._campaign_contact = campaign_contact

        self.list = async_to_streamed_response_wrapper(
            campaign_contact.list,
        )
        self.get = async_to_streamed_response_wrapper(
            campaign_contact.get,
        )
        self.stop = async_to_streamed_response_wrapper(
            campaign_contact.stop,
        )
