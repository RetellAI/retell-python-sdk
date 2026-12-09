# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Mapping, Optional, cast
from typing_extensions import Literal, overload

import httpx

from ..types import (
    campaign_list_params,
    campaign_create_params,
    campaign_launch_params,
    campaign_update_params,
    campaign_duplicate_params,
    campaign_purchase_numbers_params,
    campaign_upload_and_launch_params,
)
from .._files import deepcopy_with_paths
from .._types import Body, Omit, Query, Headers, NoneType, NotGiven, FileTypes, omit, not_given
from .._utils import extract_files, path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.campaign_get_response import CampaignGetResponse
from ..types.campaign_list_response import CampaignListResponse
from ..types.campaign_stop_response import CampaignStopResponse
from ..types.campaign_pause_response import CampaignPauseResponse
from ..types.campaign_create_response import CampaignCreateResponse
from ..types.campaign_launch_response import CampaignLaunchResponse
from ..types.campaign_resume_response import CampaignResumeResponse
from ..types.campaign_update_response import CampaignUpdateResponse
from ..types.campaign_validate_response import CampaignValidateResponse
from ..types.campaign_duplicate_response import CampaignDuplicateResponse
from ..types.campaign_purchase_numbers_response import CampaignPurchaseNumbersResponse
from ..types.campaign_upload_and_launch_response import CampaignUploadAndLaunchResponse

__all__ = ["CampaignResource", "AsyncCampaignResource"]


class CampaignResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> CampaignResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#accessing-raw-response-data-eg-headers
        """
        return CampaignResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> CampaignResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#with_streaming_response
        """
        return CampaignResourceWithStreamingResponse(self)

    @overload
    def create(
        self,
        *,
        campaign_contact_validation_config: Optional[campaign_create_params.Variant0CampaignContactValidationConfig]
        | Omit = omit,
        campaign_type: Literal["one_time", "always_on"] | Omit = omit,
        contact_source: campaign_create_params.Variant0ContactSource | Omit = omit,
        draft_step: Literal["contacts", "validation", "setup", "sequence", "review"] | Omit = omit,
        name: str | Omit = omit,
        number_config: campaign_create_params.Variant0NumberConfig | Omit = omit,
        schedule_timestamp: float | Omit = omit,
        schedule_type: Literal["now", "scheduled"] | Omit = omit,
        sequence: campaign_create_params.Variant0Sequence | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignCreateResponse:
        """
        Create an outbound campaign that calls or texts contacts through a sequence of
        steps. Without schedule_type it is only a draft and places no calls until
        launch-campaign launches it. For a one-off list of calls use create-batch-call.
        The campaign uses the sequence the request carries, or the default sequence when
        it carries none. With schedule_type it is created launching, as launch-campaign
        would leave it, and becomes running or scheduled once its contacts have enrolled
        asynchronously; the request then needs everything a launch needs, such as
        contact_source, a sequence whose every node has an outbound_agent (the default
        sequence has none), and number_config's number_pool and number_rotation_mode,
        and fails with 422 when the campaign is not ready to launch.

        Args:
          campaign_type: one_time dials a fixed enrolled list and completes. always_on stays running and
              enrolls contacts as they are created or updated.

          contact_source: Which contacts the campaign enrolls.

          draft_step: Creation-wizard page the draft is parked on. A bookmark only - the server does
              not enforce step ordering.

          name: Name of the campaign. Only used for your own reference.

          number_config: The numbers the campaign dials from, how it picks one, and how fast it dials. On
              update an omitted field is kept and null clears it.

          schedule_timestamp: Unix timestamp in milliseconds. Required when schedule_type is scheduled; must
              be in the future.

          schedule_type: Launch the campaign in this request, now or at schedule_timestamp. Omit to
              create a draft, which places no calls until launch-campaign launches it.

          sequence: Sequence fields, all optional. Omitted fields stay unchanged, null clears an
              optional field.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def create(
        self,
        *,
        schedule_type: Literal["now"],
        campaign_contact_validation_config: Optional[campaign_create_params.Variant1CampaignContactValidationConfig]
        | Omit = omit,
        campaign_type: Literal["one_time", "always_on"] | Omit = omit,
        contact_source: campaign_create_params.Variant1ContactSource | Omit = omit,
        draft_step: Literal["contacts", "validation", "setup", "sequence", "review"] | Omit = omit,
        name: str | Omit = omit,
        number_config: campaign_create_params.Variant1NumberConfig | Omit = omit,
        schedule_timestamp: float | Omit = omit,
        sequence: campaign_create_params.Variant1Sequence | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignCreateResponse:
        """
        Create an outbound campaign that calls or texts contacts through a sequence of
        steps. Without schedule_type it is only a draft and places no calls until
        launch-campaign launches it. For a one-off list of calls use create-batch-call.
        The campaign uses the sequence the request carries, or the default sequence when
        it carries none. With schedule_type it is created launching, as launch-campaign
        would leave it, and becomes running or scheduled once its contacts have enrolled
        asynchronously; the request then needs everything a launch needs, such as
        contact_source, a sequence whose every node has an outbound_agent (the default
        sequence has none), and number_config's number_pool and number_rotation_mode,
        and fails with 422 when the campaign is not ready to launch.

        Args:
          campaign_type: one_time dials a fixed enrolled list and completes. always_on stays running and
              enrolls contacts as they are created or updated.

          contact_source: Which contacts the campaign enrolls.

          draft_step: Creation-wizard page the draft is parked on. A bookmark only - the server does
              not enforce step ordering.

          name: Name of the campaign. Only used for your own reference.

          number_config: The numbers the campaign dials from, how it picks one, and how fast it dials. On
              update an omitted field is kept and null clears it.

          schedule_timestamp: Unix timestamp in milliseconds. Required when schedule_type is scheduled; must
              be in the future.

          sequence: Sequence fields, all optional. Omitted fields stay unchanged, null clears an
              optional field.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def create(
        self,
        *,
        schedule_timestamp: float,
        schedule_type: Literal["scheduled"],
        campaign_contact_validation_config: Optional[campaign_create_params.Variant2CampaignContactValidationConfig]
        | Omit = omit,
        campaign_type: Literal["one_time", "always_on"] | Omit = omit,
        contact_source: campaign_create_params.Variant2ContactSource | Omit = omit,
        draft_step: Literal["contacts", "validation", "setup", "sequence", "review"] | Omit = omit,
        name: str | Omit = omit,
        number_config: campaign_create_params.Variant2NumberConfig | Omit = omit,
        sequence: campaign_create_params.Variant2Sequence | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignCreateResponse:
        """
        Create an outbound campaign that calls or texts contacts through a sequence of
        steps. Without schedule_type it is only a draft and places no calls until
        launch-campaign launches it. For a one-off list of calls use create-batch-call.
        The campaign uses the sequence the request carries, or the default sequence when
        it carries none. With schedule_type it is created launching, as launch-campaign
        would leave it, and becomes running or scheduled once its contacts have enrolled
        asynchronously; the request then needs everything a launch needs, such as
        contact_source, a sequence whose every node has an outbound_agent (the default
        sequence has none), and number_config's number_pool and number_rotation_mode,
        and fails with 422 when the campaign is not ready to launch.

        Args:
          schedule_timestamp: Unix timestamp in milliseconds. Required when schedule_type is scheduled; must
              be in the future.

          campaign_type: one_time dials a fixed enrolled list and completes. always_on stays running and
              enrolls contacts as they are created or updated.

          contact_source: Which contacts the campaign enrolls.

          draft_step: Creation-wizard page the draft is parked on. A bookmark only - the server does
              not enforce step ordering.

          name: Name of the campaign. Only used for your own reference.

          number_config: The numbers the campaign dials from, how it picks one, and how fast it dials. On
              update an omitted field is kept and null clears it.

          sequence: Sequence fields, all optional. Omitted fields stay unchanged, null clears an
              optional field.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    def create(
        self,
        *,
        campaign_contact_validation_config: Optional[campaign_create_params.Variant0CampaignContactValidationConfig]
        | Optional[campaign_create_params.Variant1CampaignContactValidationConfig]
        | Optional[campaign_create_params.Variant2CampaignContactValidationConfig]
        | Omit = omit,
        campaign_type: Literal["one_time", "always_on"] | Omit = omit,
        contact_source: campaign_create_params.Variant0ContactSource
        | campaign_create_params.Variant1ContactSource
        | campaign_create_params.Variant2ContactSource
        | Omit = omit,
        draft_step: Literal["contacts", "validation", "setup", "sequence", "review"] | Omit = omit,
        name: str | Omit = omit,
        number_config: campaign_create_params.Variant0NumberConfig
        | campaign_create_params.Variant1NumberConfig
        | campaign_create_params.Variant2NumberConfig
        | Omit = omit,
        schedule_timestamp: float | Omit = omit,
        schedule_type: Literal["now", "scheduled"] | Literal["now"] | Literal["scheduled"] | Omit = omit,
        sequence: campaign_create_params.Variant0Sequence
        | campaign_create_params.Variant1Sequence
        | campaign_create_params.Variant2Sequence
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignCreateResponse:
        return self._post(
            "/create-campaign",
            body=maybe_transform(
                {
                    "campaign_contact_validation_config": campaign_contact_validation_config,
                    "campaign_type": campaign_type,
                    "contact_source": contact_source,
                    "draft_step": draft_step,
                    "name": name,
                    "number_config": number_config,
                    "schedule_timestamp": schedule_timestamp,
                    "schedule_type": schedule_type,
                    "sequence": sequence,
                },
                campaign_create_params.CampaignCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignCreateResponse,
        )

    def update(
        self,
        campaign_id: str,
        *,
        campaign_contact_validation_config: Optional[campaign_update_params.CampaignContactValidationConfig]
        | Omit = omit,
        contact_source: campaign_update_params.ContactSource | Omit = omit,
        draft_step: Literal["contacts", "validation", "setup", "sequence", "review"] | Omit = omit,
        name: str | Omit = omit,
        number_config: campaign_update_params.NumberConfig | Omit = omit,
        sequence: campaign_update_params.Sequence | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignUpdateResponse:
        """Edit a campaign's configuration.

        Never changes status - use launch-campaign,
        pause-campaign, resume-campaign or stop-campaign for that. A draft is fully
        editable; a launching campaign returns 409 until its launch finishes; once
        launched only name and number_config's number_pool, number_auto_fill_config,
        max_concurrency and max_cps_by_provider remain editable; a stopped or completed
        campaign accepts only name.

        Args:
          contact_source: Which contacts the campaign enrolls.

          draft_step: Creation-wizard page the draft is parked on. A bookmark only - the server does
              not enforce step ordering.

          number_config: The numbers the campaign dials from, how it picks one, and how fast it dials. On
              update an omitted field is kept and null clears it.

          sequence: Sequence fields, all optional. Omitted fields stay unchanged, null clears an
              optional field.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        return self._patch(
            path_template("/update-campaign/{campaign_id}", campaign_id=campaign_id),
            body=maybe_transform(
                {
                    "campaign_contact_validation_config": campaign_contact_validation_config,
                    "contact_source": contact_source,
                    "draft_step": draft_step,
                    "name": name,
                    "number_config": number_config,
                    "sequence": sequence,
                },
                campaign_update_params.CampaignUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignUpdateResponse,
        )

    def list(
        self,
        *,
        filter_criteria: campaign_list_params.FilterCriteria | Omit = omit,
        limit: int | Omit = omit,
        pagination_key: str | Omit = omit,
        search_query: str | Omit = omit,
        sort_order: Literal["ascending", "descending"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignListResponse:
        """
        List campaigns in the organization, most recently modified first.

        Args:
          filter_criteria: Filter criteria for campaigns. All conditions are implicitly connected with AND.

          pagination_key: Cursor from a previous page's pagination_key. Omit for the first page.

          search_query: Matches a substring of the campaign ID or name. Case-sensitive.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/list-campaign",
            body=maybe_transform(
                {
                    "filter_criteria": filter_criteria,
                    "limit": limit,
                    "pagination_key": pagination_key,
                    "search_query": search_query,
                    "sort_order": sort_order,
                },
                campaign_list_params.CampaignListParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignListResponse,
        )

    def delete(
        self,
        campaign_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> None:
        """Delete a campaign.

        A campaign that is currently launching, scheduled, running or
        paused must be stopped first; deleting it directly returns 409.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/delete-campaign/{campaign_id}", campaign_id=campaign_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=NoneType,
        )

    def duplicate(
        self,
        campaign_id: str,
        *,
        mode: Literal["settings_only", "settings_and_contacts", "settings_and_uncontacted_contacts"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignDuplicateResponse:
        """
        Copy a campaign's settings into a new draft named "Duplicated from
        <source name>". Everything runtime - status, schedule, stats and enrolled
        contacts - starts over, which is what makes duplicating the way to re-run a
        stopped or completed campaign. The copy of a campaign launched from a CSV
        enrolls the same contacts without the CSV's per-row variables and metadata,
        which are not stored on the contact.

        Args:
          mode: What the copy takes besides settings. `settings_only` starts the contacts step
              empty. `settings_and_contacts` also keeps the contact selection.
              `settings_and_uncontacted_contacts` excludes numbers has been called or texted
              in the previous campaign.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        return self._post(
            path_template("/duplicate-campaign/{campaign_id}", campaign_id=campaign_id),
            body=maybe_transform({"mode": mode}, campaign_duplicate_params.CampaignDuplicateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignDuplicateResponse,
        )

    def get(
        self,
        campaign_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignGetResponse:
        """
        Retrieve details of a campaign

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        return self._get(
            path_template("/get-campaign/{campaign_id}", campaign_id=campaign_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignGetResponse,
        )

    @overload
    def launch(
        self,
        campaign_id: str,
        *,
        schedule_timestamp: float | Omit = omit,
        schedule_type: Literal["now"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignLaunchResponse:
        """Launch a campaign, either immediately or at a future time.

        This is the only way
        out of draft. Returns 422 if the draft is not ready. The campaign becomes
        launching while enrollment runs asynchronously, then running or scheduled. While
        launching it can be stopped, which ends enrollment, but not edited, paused or
        deleted. Poll get-campaign until the status moves on.

        Args:
          schedule_timestamp: Unix timestamp in milliseconds. Required when schedule_type is scheduled; must
              be in the future.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def launch(
        self,
        campaign_id: str,
        *,
        schedule_timestamp: float,
        schedule_type: Literal["scheduled"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignLaunchResponse:
        """Launch a campaign, either immediately or at a future time.

        This is the only way
        out of draft. Returns 422 if the draft is not ready. The campaign becomes
        launching while enrollment runs asynchronously, then running or scheduled. While
        launching it can be stopped, which ends enrollment, but not edited, paused or
        deleted. Poll get-campaign until the status moves on.

        Args:
          schedule_timestamp: Unix timestamp in milliseconds. Required when schedule_type is scheduled; must
              be in the future.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    def launch(
        self,
        campaign_id: str,
        *,
        schedule_timestamp: float | Omit = omit,
        schedule_type: Literal["now"] | Literal["scheduled"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignLaunchResponse:
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        return self._post(
            path_template("/launch-campaign/{campaign_id}", campaign_id=campaign_id),
            body=maybe_transform(
                {
                    "schedule_timestamp": schedule_timestamp,
                    "schedule_type": schedule_type,
                },
                campaign_launch_params.CampaignLaunchParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignLaunchResponse,
        )

    def pause(
        self,
        campaign_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignPauseResponse:
        """Pause a campaign.

        No new dials are placed and in-flight calls finish naturally.
        Pausing a scheduled campaign freezes its armed launch until it is resumed. A
        launching campaign cannot be paused; stop it, or wait for its launch to end.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        return self._post(
            path_template("/pause-campaign/{campaign_id}", campaign_id=campaign_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignPauseResponse,
        )

    def purchase_numbers(
        self,
        campaign_id: str,
        *,
        number_provider: Literal["twilio", "telnyx"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignPurchaseNumbersResponse:
        """
        Buys the numbers in number_auto_fill_config from number_provider and adds them
        to number_pool. Best effort, with no fallback to another provider. An entry the
        provider does not sell is skipped; Telnyx sells only US numbers and no toll-free
        numbers.

        Args:
          number_provider: The provider to buy every number from.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        return self._post(
            path_template("/purchase-campaign-numbers/{campaign_id}", campaign_id=campaign_id),
            body=maybe_transform(
                {"number_provider": number_provider}, campaign_purchase_numbers_params.CampaignPurchaseNumbersParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignPurchaseNumbersResponse,
        )

    def resume(
        self,
        campaign_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignResumeResponse:
        """Resume a paused campaign.

        The target is derived from the schedule it already
        carries - still in the future means it goes back to waiting, already past means
        the overdue launch fires now.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        return self._post(
            path_template("/resume-campaign/{campaign_id}", campaign_id=campaign_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignResumeResponse,
        )

    def stop(
        self,
        campaign_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignStopResponse:
        """
        Stop a campaign, including one still launching, whose enrollment then ends.
        Terminal - no new dials, in-flight calls finish naturally, and re-running means
        duplicating the campaign.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        return self._post(
            path_template("/stop-campaign/{campaign_id}", campaign_id=campaign_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignStopResponse,
        )

    def upload_and_launch(
        self,
        *,
        campaign: campaign_upload_and_launch_params.Campaign,
        file: FileTypes,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignUploadAndLaunchResponse:
        """
        Create a one_time campaign from a CSV and launch it in one request, the way a
        batch call takes a CSV. Returns the campaign launching. The launch job then
        imports the CSV, creating or updating contacts, enrolls them, and moves the
        campaign to running or scheduled. A row whose phone number is not a valid number
        fails; set default_country for numbers without a country code. Use get-campaign
        to check the campaign's status. Mapped columns update the contact. A `metadata`
        column holds a JSON object set as metadata on the contact's calls and chats.
        Every other unmapped column becomes a dynamic variable on them, taking
        precedence over contact fields. Rows with the same phone number become one
        campaign contact, the last row winning. Files over 50,000 rows or 50 MB are
        rejected, as are the batch call columns custom_sip_headers, override_agent_id,
        override_agent_version and ignore_e164_validation.

        Args:
          campaign: The campaign, as JSON. The create-campaign body without campaign_type and
              contact_source, plus the column mapping and the launch schedule. number_config
              needs number_pool and number_rotation_mode.

          file: The CSV, with a header row.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        body = deepcopy_with_paths(
            {
                "campaign": campaign,
                "file": file,
            },
            [["file"]],
        )
        files = extract_files(cast(Mapping[str, object], body), paths=[["file"]])
        # It should be noted that the actual Content-Type header that will be
        # sent to the server will contain a `boundary` parameter, e.g.
        # multipart/form-data; boundary=---abc--
        extra_headers = {"Content-Type": "multipart/form-data", **(extra_headers or {})}
        return self._post(
            "/upload-and-launch-campaign",
            body=maybe_transform(body, campaign_upload_and_launch_params.CampaignUploadAndLaunchParams),
            files=files,
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignUploadAndLaunchResponse,
        )

    def validate(
        self,
        campaign_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignValidateResponse:
        """Check whether a draft campaign is ready to launch, without launching it.

        Runs
        the same checks as launch-campaign and returns every problem it would reject
        with. The campaign is not changed.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        return self._post(
            path_template("/validate-campaign/{campaign_id}", campaign_id=campaign_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignValidateResponse,
        )


class AsyncCampaignResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncCampaignResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncCampaignResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncCampaignResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#with_streaming_response
        """
        return AsyncCampaignResourceWithStreamingResponse(self)

    @overload
    async def create(
        self,
        *,
        campaign_contact_validation_config: Optional[campaign_create_params.Variant0CampaignContactValidationConfig]
        | Omit = omit,
        campaign_type: Literal["one_time", "always_on"] | Omit = omit,
        contact_source: campaign_create_params.Variant0ContactSource | Omit = omit,
        draft_step: Literal["contacts", "validation", "setup", "sequence", "review"] | Omit = omit,
        name: str | Omit = omit,
        number_config: campaign_create_params.Variant0NumberConfig | Omit = omit,
        schedule_timestamp: float | Omit = omit,
        schedule_type: Literal["now", "scheduled"] | Omit = omit,
        sequence: campaign_create_params.Variant0Sequence | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignCreateResponse:
        """
        Create an outbound campaign that calls or texts contacts through a sequence of
        steps. Without schedule_type it is only a draft and places no calls until
        launch-campaign launches it. For a one-off list of calls use create-batch-call.
        The campaign uses the sequence the request carries, or the default sequence when
        it carries none. With schedule_type it is created launching, as launch-campaign
        would leave it, and becomes running or scheduled once its contacts have enrolled
        asynchronously; the request then needs everything a launch needs, such as
        contact_source, a sequence whose every node has an outbound_agent (the default
        sequence has none), and number_config's number_pool and number_rotation_mode,
        and fails with 422 when the campaign is not ready to launch.

        Args:
          campaign_type: one_time dials a fixed enrolled list and completes. always_on stays running and
              enrolls contacts as they are created or updated.

          contact_source: Which contacts the campaign enrolls.

          draft_step: Creation-wizard page the draft is parked on. A bookmark only - the server does
              not enforce step ordering.

          name: Name of the campaign. Only used for your own reference.

          number_config: The numbers the campaign dials from, how it picks one, and how fast it dials. On
              update an omitted field is kept and null clears it.

          schedule_timestamp: Unix timestamp in milliseconds. Required when schedule_type is scheduled; must
              be in the future.

          schedule_type: Launch the campaign in this request, now or at schedule_timestamp. Omit to
              create a draft, which places no calls until launch-campaign launches it.

          sequence: Sequence fields, all optional. Omitted fields stay unchanged, null clears an
              optional field.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def create(
        self,
        *,
        schedule_type: Literal["now"],
        campaign_contact_validation_config: Optional[campaign_create_params.Variant1CampaignContactValidationConfig]
        | Omit = omit,
        campaign_type: Literal["one_time", "always_on"] | Omit = omit,
        contact_source: campaign_create_params.Variant1ContactSource | Omit = omit,
        draft_step: Literal["contacts", "validation", "setup", "sequence", "review"] | Omit = omit,
        name: str | Omit = omit,
        number_config: campaign_create_params.Variant1NumberConfig | Omit = omit,
        schedule_timestamp: float | Omit = omit,
        sequence: campaign_create_params.Variant1Sequence | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignCreateResponse:
        """
        Create an outbound campaign that calls or texts contacts through a sequence of
        steps. Without schedule_type it is only a draft and places no calls until
        launch-campaign launches it. For a one-off list of calls use create-batch-call.
        The campaign uses the sequence the request carries, or the default sequence when
        it carries none. With schedule_type it is created launching, as launch-campaign
        would leave it, and becomes running or scheduled once its contacts have enrolled
        asynchronously; the request then needs everything a launch needs, such as
        contact_source, a sequence whose every node has an outbound_agent (the default
        sequence has none), and number_config's number_pool and number_rotation_mode,
        and fails with 422 when the campaign is not ready to launch.

        Args:
          campaign_type: one_time dials a fixed enrolled list and completes. always_on stays running and
              enrolls contacts as they are created or updated.

          contact_source: Which contacts the campaign enrolls.

          draft_step: Creation-wizard page the draft is parked on. A bookmark only - the server does
              not enforce step ordering.

          name: Name of the campaign. Only used for your own reference.

          number_config: The numbers the campaign dials from, how it picks one, and how fast it dials. On
              update an omitted field is kept and null clears it.

          schedule_timestamp: Unix timestamp in milliseconds. Required when schedule_type is scheduled; must
              be in the future.

          sequence: Sequence fields, all optional. Omitted fields stay unchanged, null clears an
              optional field.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def create(
        self,
        *,
        schedule_timestamp: float,
        schedule_type: Literal["scheduled"],
        campaign_contact_validation_config: Optional[campaign_create_params.Variant2CampaignContactValidationConfig]
        | Omit = omit,
        campaign_type: Literal["one_time", "always_on"] | Omit = omit,
        contact_source: campaign_create_params.Variant2ContactSource | Omit = omit,
        draft_step: Literal["contacts", "validation", "setup", "sequence", "review"] | Omit = omit,
        name: str | Omit = omit,
        number_config: campaign_create_params.Variant2NumberConfig | Omit = omit,
        sequence: campaign_create_params.Variant2Sequence | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignCreateResponse:
        """
        Create an outbound campaign that calls or texts contacts through a sequence of
        steps. Without schedule_type it is only a draft and places no calls until
        launch-campaign launches it. For a one-off list of calls use create-batch-call.
        The campaign uses the sequence the request carries, or the default sequence when
        it carries none. With schedule_type it is created launching, as launch-campaign
        would leave it, and becomes running or scheduled once its contacts have enrolled
        asynchronously; the request then needs everything a launch needs, such as
        contact_source, a sequence whose every node has an outbound_agent (the default
        sequence has none), and number_config's number_pool and number_rotation_mode,
        and fails with 422 when the campaign is not ready to launch.

        Args:
          schedule_timestamp: Unix timestamp in milliseconds. Required when schedule_type is scheduled; must
              be in the future.

          campaign_type: one_time dials a fixed enrolled list and completes. always_on stays running and
              enrolls contacts as they are created or updated.

          contact_source: Which contacts the campaign enrolls.

          draft_step: Creation-wizard page the draft is parked on. A bookmark only - the server does
              not enforce step ordering.

          name: Name of the campaign. Only used for your own reference.

          number_config: The numbers the campaign dials from, how it picks one, and how fast it dials. On
              update an omitted field is kept and null clears it.

          sequence: Sequence fields, all optional. Omitted fields stay unchanged, null clears an
              optional field.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    async def create(
        self,
        *,
        campaign_contact_validation_config: Optional[campaign_create_params.Variant0CampaignContactValidationConfig]
        | Optional[campaign_create_params.Variant1CampaignContactValidationConfig]
        | Optional[campaign_create_params.Variant2CampaignContactValidationConfig]
        | Omit = omit,
        campaign_type: Literal["one_time", "always_on"] | Omit = omit,
        contact_source: campaign_create_params.Variant0ContactSource
        | campaign_create_params.Variant1ContactSource
        | campaign_create_params.Variant2ContactSource
        | Omit = omit,
        draft_step: Literal["contacts", "validation", "setup", "sequence", "review"] | Omit = omit,
        name: str | Omit = omit,
        number_config: campaign_create_params.Variant0NumberConfig
        | campaign_create_params.Variant1NumberConfig
        | campaign_create_params.Variant2NumberConfig
        | Omit = omit,
        schedule_timestamp: float | Omit = omit,
        schedule_type: Literal["now", "scheduled"] | Literal["now"] | Literal["scheduled"] | Omit = omit,
        sequence: campaign_create_params.Variant0Sequence
        | campaign_create_params.Variant1Sequence
        | campaign_create_params.Variant2Sequence
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignCreateResponse:
        return await self._post(
            "/create-campaign",
            body=await async_maybe_transform(
                {
                    "campaign_contact_validation_config": campaign_contact_validation_config,
                    "campaign_type": campaign_type,
                    "contact_source": contact_source,
                    "draft_step": draft_step,
                    "name": name,
                    "number_config": number_config,
                    "schedule_timestamp": schedule_timestamp,
                    "schedule_type": schedule_type,
                    "sequence": sequence,
                },
                campaign_create_params.CampaignCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignCreateResponse,
        )

    async def update(
        self,
        campaign_id: str,
        *,
        campaign_contact_validation_config: Optional[campaign_update_params.CampaignContactValidationConfig]
        | Omit = omit,
        contact_source: campaign_update_params.ContactSource | Omit = omit,
        draft_step: Literal["contacts", "validation", "setup", "sequence", "review"] | Omit = omit,
        name: str | Omit = omit,
        number_config: campaign_update_params.NumberConfig | Omit = omit,
        sequence: campaign_update_params.Sequence | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignUpdateResponse:
        """Edit a campaign's configuration.

        Never changes status - use launch-campaign,
        pause-campaign, resume-campaign or stop-campaign for that. A draft is fully
        editable; a launching campaign returns 409 until its launch finishes; once
        launched only name and number_config's number_pool, number_auto_fill_config,
        max_concurrency and max_cps_by_provider remain editable; a stopped or completed
        campaign accepts only name.

        Args:
          contact_source: Which contacts the campaign enrolls.

          draft_step: Creation-wizard page the draft is parked on. A bookmark only - the server does
              not enforce step ordering.

          number_config: The numbers the campaign dials from, how it picks one, and how fast it dials. On
              update an omitted field is kept and null clears it.

          sequence: Sequence fields, all optional. Omitted fields stay unchanged, null clears an
              optional field.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        return await self._patch(
            path_template("/update-campaign/{campaign_id}", campaign_id=campaign_id),
            body=await async_maybe_transform(
                {
                    "campaign_contact_validation_config": campaign_contact_validation_config,
                    "contact_source": contact_source,
                    "draft_step": draft_step,
                    "name": name,
                    "number_config": number_config,
                    "sequence": sequence,
                },
                campaign_update_params.CampaignUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignUpdateResponse,
        )

    async def list(
        self,
        *,
        filter_criteria: campaign_list_params.FilterCriteria | Omit = omit,
        limit: int | Omit = omit,
        pagination_key: str | Omit = omit,
        search_query: str | Omit = omit,
        sort_order: Literal["ascending", "descending"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignListResponse:
        """
        List campaigns in the organization, most recently modified first.

        Args:
          filter_criteria: Filter criteria for campaigns. All conditions are implicitly connected with AND.

          pagination_key: Cursor from a previous page's pagination_key. Omit for the first page.

          search_query: Matches a substring of the campaign ID or name. Case-sensitive.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/list-campaign",
            body=await async_maybe_transform(
                {
                    "filter_criteria": filter_criteria,
                    "limit": limit,
                    "pagination_key": pagination_key,
                    "search_query": search_query,
                    "sort_order": sort_order,
                },
                campaign_list_params.CampaignListParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignListResponse,
        )

    async def delete(
        self,
        campaign_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> None:
        """Delete a campaign.

        A campaign that is currently launching, scheduled, running or
        paused must be stopped first; deleting it directly returns 409.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/delete-campaign/{campaign_id}", campaign_id=campaign_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=NoneType,
        )

    async def duplicate(
        self,
        campaign_id: str,
        *,
        mode: Literal["settings_only", "settings_and_contacts", "settings_and_uncontacted_contacts"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignDuplicateResponse:
        """
        Copy a campaign's settings into a new draft named "Duplicated from
        <source name>". Everything runtime - status, schedule, stats and enrolled
        contacts - starts over, which is what makes duplicating the way to re-run a
        stopped or completed campaign. The copy of a campaign launched from a CSV
        enrolls the same contacts without the CSV's per-row variables and metadata,
        which are not stored on the contact.

        Args:
          mode: What the copy takes besides settings. `settings_only` starts the contacts step
              empty. `settings_and_contacts` also keeps the contact selection.
              `settings_and_uncontacted_contacts` excludes numbers has been called or texted
              in the previous campaign.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        return await self._post(
            path_template("/duplicate-campaign/{campaign_id}", campaign_id=campaign_id),
            body=await async_maybe_transform({"mode": mode}, campaign_duplicate_params.CampaignDuplicateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignDuplicateResponse,
        )

    async def get(
        self,
        campaign_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignGetResponse:
        """
        Retrieve details of a campaign

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        return await self._get(
            path_template("/get-campaign/{campaign_id}", campaign_id=campaign_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignGetResponse,
        )

    @overload
    async def launch(
        self,
        campaign_id: str,
        *,
        schedule_timestamp: float | Omit = omit,
        schedule_type: Literal["now"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignLaunchResponse:
        """Launch a campaign, either immediately or at a future time.

        This is the only way
        out of draft. Returns 422 if the draft is not ready. The campaign becomes
        launching while enrollment runs asynchronously, then running or scheduled. While
        launching it can be stopped, which ends enrollment, but not edited, paused or
        deleted. Poll get-campaign until the status moves on.

        Args:
          schedule_timestamp: Unix timestamp in milliseconds. Required when schedule_type is scheduled; must
              be in the future.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def launch(
        self,
        campaign_id: str,
        *,
        schedule_timestamp: float,
        schedule_type: Literal["scheduled"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignLaunchResponse:
        """Launch a campaign, either immediately or at a future time.

        This is the only way
        out of draft. Returns 422 if the draft is not ready. The campaign becomes
        launching while enrollment runs asynchronously, then running or scheduled. While
        launching it can be stopped, which ends enrollment, but not edited, paused or
        deleted. Poll get-campaign until the status moves on.

        Args:
          schedule_timestamp: Unix timestamp in milliseconds. Required when schedule_type is scheduled; must
              be in the future.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    async def launch(
        self,
        campaign_id: str,
        *,
        schedule_timestamp: float | Omit = omit,
        schedule_type: Literal["now"] | Literal["scheduled"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignLaunchResponse:
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        return await self._post(
            path_template("/launch-campaign/{campaign_id}", campaign_id=campaign_id),
            body=await async_maybe_transform(
                {
                    "schedule_timestamp": schedule_timestamp,
                    "schedule_type": schedule_type,
                },
                campaign_launch_params.CampaignLaunchParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignLaunchResponse,
        )

    async def pause(
        self,
        campaign_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignPauseResponse:
        """Pause a campaign.

        No new dials are placed and in-flight calls finish naturally.
        Pausing a scheduled campaign freezes its armed launch until it is resumed. A
        launching campaign cannot be paused; stop it, or wait for its launch to end.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        return await self._post(
            path_template("/pause-campaign/{campaign_id}", campaign_id=campaign_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignPauseResponse,
        )

    async def purchase_numbers(
        self,
        campaign_id: str,
        *,
        number_provider: Literal["twilio", "telnyx"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignPurchaseNumbersResponse:
        """
        Buys the numbers in number_auto_fill_config from number_provider and adds them
        to number_pool. Best effort, with no fallback to another provider. An entry the
        provider does not sell is skipped; Telnyx sells only US numbers and no toll-free
        numbers.

        Args:
          number_provider: The provider to buy every number from.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        return await self._post(
            path_template("/purchase-campaign-numbers/{campaign_id}", campaign_id=campaign_id),
            body=await async_maybe_transform(
                {"number_provider": number_provider}, campaign_purchase_numbers_params.CampaignPurchaseNumbersParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignPurchaseNumbersResponse,
        )

    async def resume(
        self,
        campaign_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignResumeResponse:
        """Resume a paused campaign.

        The target is derived from the schedule it already
        carries - still in the future means it goes back to waiting, already past means
        the overdue launch fires now.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        return await self._post(
            path_template("/resume-campaign/{campaign_id}", campaign_id=campaign_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignResumeResponse,
        )

    async def stop(
        self,
        campaign_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignStopResponse:
        """
        Stop a campaign, including one still launching, whose enrollment then ends.
        Terminal - no new dials, in-flight calls finish naturally, and re-running means
        duplicating the campaign.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        return await self._post(
            path_template("/stop-campaign/{campaign_id}", campaign_id=campaign_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignStopResponse,
        )

    async def upload_and_launch(
        self,
        *,
        campaign: campaign_upload_and_launch_params.Campaign,
        file: FileTypes,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignUploadAndLaunchResponse:
        """
        Create a one_time campaign from a CSV and launch it in one request, the way a
        batch call takes a CSV. Returns the campaign launching. The launch job then
        imports the CSV, creating or updating contacts, enrolls them, and moves the
        campaign to running or scheduled. A row whose phone number is not a valid number
        fails; set default_country for numbers without a country code. Use get-campaign
        to check the campaign's status. Mapped columns update the contact. A `metadata`
        column holds a JSON object set as metadata on the contact's calls and chats.
        Every other unmapped column becomes a dynamic variable on them, taking
        precedence over contact fields. Rows with the same phone number become one
        campaign contact, the last row winning. Files over 50,000 rows or 50 MB are
        rejected, as are the batch call columns custom_sip_headers, override_agent_id,
        override_agent_version and ignore_e164_validation.

        Args:
          campaign: The campaign, as JSON. The create-campaign body without campaign_type and
              contact_source, plus the column mapping and the launch schedule. number_config
              needs number_pool and number_rotation_mode.

          file: The CSV, with a header row.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        body = deepcopy_with_paths(
            {
                "campaign": campaign,
                "file": file,
            },
            [["file"]],
        )
        files = extract_files(cast(Mapping[str, object], body), paths=[["file"]])
        # It should be noted that the actual Content-Type header that will be
        # sent to the server will contain a `boundary` parameter, e.g.
        # multipart/form-data; boundary=---abc--
        extra_headers = {"Content-Type": "multipart/form-data", **(extra_headers or {})}
        return await self._post(
            "/upload-and-launch-campaign",
            body=await async_maybe_transform(body, campaign_upload_and_launch_params.CampaignUploadAndLaunchParams),
            files=files,
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignUploadAndLaunchResponse,
        )

    async def validate(
        self,
        campaign_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CampaignValidateResponse:
        """Check whether a draft campaign is ready to launch, without launching it.

        Runs
        the same checks as launch-campaign and returns every problem it would reject
        with. The campaign is not changed.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not campaign_id:
            raise ValueError(f"Expected a non-empty value for `campaign_id` but received {campaign_id!r}")
        return await self._post(
            path_template("/validate-campaign/{campaign_id}", campaign_id=campaign_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CampaignValidateResponse,
        )


class CampaignResourceWithRawResponse:
    def __init__(self, campaign: CampaignResource) -> None:
        self._campaign = campaign

        self.create = to_raw_response_wrapper(
            campaign.create,
        )
        self.update = to_raw_response_wrapper(
            campaign.update,
        )
        self.list = to_raw_response_wrapper(
            campaign.list,
        )
        self.delete = to_raw_response_wrapper(
            campaign.delete,
        )
        self.duplicate = to_raw_response_wrapper(
            campaign.duplicate,
        )
        self.get = to_raw_response_wrapper(
            campaign.get,
        )
        self.launch = to_raw_response_wrapper(
            campaign.launch,
        )
        self.pause = to_raw_response_wrapper(
            campaign.pause,
        )
        self.purchase_numbers = to_raw_response_wrapper(
            campaign.purchase_numbers,
        )
        self.resume = to_raw_response_wrapper(
            campaign.resume,
        )
        self.stop = to_raw_response_wrapper(
            campaign.stop,
        )
        self.upload_and_launch = to_raw_response_wrapper(
            campaign.upload_and_launch,
        )
        self.validate = to_raw_response_wrapper(
            campaign.validate,
        )


class AsyncCampaignResourceWithRawResponse:
    def __init__(self, campaign: AsyncCampaignResource) -> None:
        self._campaign = campaign

        self.create = async_to_raw_response_wrapper(
            campaign.create,
        )
        self.update = async_to_raw_response_wrapper(
            campaign.update,
        )
        self.list = async_to_raw_response_wrapper(
            campaign.list,
        )
        self.delete = async_to_raw_response_wrapper(
            campaign.delete,
        )
        self.duplicate = async_to_raw_response_wrapper(
            campaign.duplicate,
        )
        self.get = async_to_raw_response_wrapper(
            campaign.get,
        )
        self.launch = async_to_raw_response_wrapper(
            campaign.launch,
        )
        self.pause = async_to_raw_response_wrapper(
            campaign.pause,
        )
        self.purchase_numbers = async_to_raw_response_wrapper(
            campaign.purchase_numbers,
        )
        self.resume = async_to_raw_response_wrapper(
            campaign.resume,
        )
        self.stop = async_to_raw_response_wrapper(
            campaign.stop,
        )
        self.upload_and_launch = async_to_raw_response_wrapper(
            campaign.upload_and_launch,
        )
        self.validate = async_to_raw_response_wrapper(
            campaign.validate,
        )


class CampaignResourceWithStreamingResponse:
    def __init__(self, campaign: CampaignResource) -> None:
        self._campaign = campaign

        self.create = to_streamed_response_wrapper(
            campaign.create,
        )
        self.update = to_streamed_response_wrapper(
            campaign.update,
        )
        self.list = to_streamed_response_wrapper(
            campaign.list,
        )
        self.delete = to_streamed_response_wrapper(
            campaign.delete,
        )
        self.duplicate = to_streamed_response_wrapper(
            campaign.duplicate,
        )
        self.get = to_streamed_response_wrapper(
            campaign.get,
        )
        self.launch = to_streamed_response_wrapper(
            campaign.launch,
        )
        self.pause = to_streamed_response_wrapper(
            campaign.pause,
        )
        self.purchase_numbers = to_streamed_response_wrapper(
            campaign.purchase_numbers,
        )
        self.resume = to_streamed_response_wrapper(
            campaign.resume,
        )
        self.stop = to_streamed_response_wrapper(
            campaign.stop,
        )
        self.upload_and_launch = to_streamed_response_wrapper(
            campaign.upload_and_launch,
        )
        self.validate = to_streamed_response_wrapper(
            campaign.validate,
        )


class AsyncCampaignResourceWithStreamingResponse:
    def __init__(self, campaign: AsyncCampaignResource) -> None:
        self._campaign = campaign

        self.create = async_to_streamed_response_wrapper(
            campaign.create,
        )
        self.update = async_to_streamed_response_wrapper(
            campaign.update,
        )
        self.list = async_to_streamed_response_wrapper(
            campaign.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            campaign.delete,
        )
        self.duplicate = async_to_streamed_response_wrapper(
            campaign.duplicate,
        )
        self.get = async_to_streamed_response_wrapper(
            campaign.get,
        )
        self.launch = async_to_streamed_response_wrapper(
            campaign.launch,
        )
        self.pause = async_to_streamed_response_wrapper(
            campaign.pause,
        )
        self.purchase_numbers = async_to_streamed_response_wrapper(
            campaign.purchase_numbers,
        )
        self.resume = async_to_streamed_response_wrapper(
            campaign.resume,
        )
        self.stop = async_to_streamed_response_wrapper(
            campaign.stop,
        )
        self.upload_and_launch = async_to_streamed_response_wrapper(
            campaign.upload_and_launch,
        )
        self.validate = async_to_streamed_response_wrapper(
            campaign.validate,
        )
