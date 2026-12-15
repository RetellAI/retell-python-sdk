# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Literal

import httpx

from ..types import (
    phone_number_list_params,
    phone_number_create_params,
    phone_number_import_params,
    phone_number_search_params,
    phone_number_update_params,
)
from .._types import Body, Omit, Query, Headers, NoneType, NotGiven, SequenceNotStr, omit, not_given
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
from ..types.phone_number_response import PhoneNumberResponse
from ..types.phone_number_list_response import PhoneNumberListResponse
from ..types.phone_number_search_response import PhoneNumberSearchResponse

__all__ = ["PhoneNumberResource", "AsyncPhoneNumberResource"]


class PhoneNumberResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> PhoneNumberResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#accessing-raw-response-data-eg-headers
        """
        return PhoneNumberResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> PhoneNumberResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#with_streaming_response
        """
        return PhoneNumberResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        allowed_inbound_country_list: Optional[SequenceNotStr[str]] | Omit = omit,
        allowed_outbound_country_list: Optional[SequenceNotStr[str]] | Omit = omit,
        area_code: int | Omit = omit,
        country_code: Literal["US", "CA"] | Omit = omit,
        fallback_number: Optional[str] | Omit = omit,
        inbound_agents: Optional[Iterable[phone_number_create_params.InboundAgent]] | Omit = omit,
        inbound_webhook_url: Optional[str] | Omit = omit,
        nickname: str | Omit = omit,
        number_provider: Literal["twilio", "telnyx", "bandwidth"] | Omit = omit,
        outbound_agents: Optional[Iterable[phone_number_create_params.OutboundAgent]] | Omit = omit,
        phone_number: str | Omit = omit,
        toll_free: bool | Omit = omit,
        transport: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> PhoneNumberResponse:
        """Buy a new phone number from Retell and bind agents to it.

        To use a number from
        your own carrier or SIP trunk, use import-phone-number instead.

        Args:
          allowed_inbound_country_list: List of ISO 3166-1 alpha-2 country codes from which inbound calls are allowed.
              If not set or empty, calls from all countries are allowed.

          allowed_outbound_country_list: List of ISO 3166-1 alpha-2 country codes to which outbound calls are allowed. If
              not set or empty, calls to all countries are allowed.

          area_code: Area code of the number to obtain. Format is a 3 digit integer. Currently only
              supports US area code.

          country_code: The ISO 3166-1 alpha-2 country code of the number you are trying to purchase. If
              left empty, will default to "US".

          fallback_number: When inbound call concurrency is reached and a slot does not free up after
              extended ringing, the call will fall back to this number. Can be either a Retell
              phone number or an external number. Cannot be the same as this phone number, and
              cannot be a number that already has its own fallback configured (prevents nested
              forwarding).

          inbound_agents: Inbound agents to bind to the number with weights. If set and non-empty, one
              agent will be picked randomly for each inbound call, with probability
              proportional to the weight. Total weights must add up to 1.

          inbound_webhook_url: If set, Retell will send a webhook for inbound calls, where you can override the
              agent ID, set dynamic variables, reject the call, and configure other fields
              specific to that call. Includes call_inbound.call_id for deduplication across
              HTTP retries. Early setup failures may not create a call history record.

          nickname: Nickname of the number. This is for your reference only.

          number_provider: The provider to purchase the phone number from. Default to twilio. Bandwidth
              numbers only support UDP transport.

          outbound_agents: Outbound agents to bind to the number with weights. If set and non-empty, one
              agent will be picked randomly for each outbound call, with probability
              proportional to the weight. Total weights must add up to 1.

          phone_number: The number you are trying to purchase in E.164 format of the number (+country
              code then number with no space and no special characters).

          toll_free: Whether to purchase a toll-free number. Toll-free numbers incur higher costs.

          transport: Outbound transport protocol to use for the phone number. Valid values are "TLS",
              "TCP" and "UDP". Default is "TCP". For managed Twilio numbers, "TLS" enables TLS
              signaling and SRTP media in both directions. Telnyx numbers support "TCP" and
              "UDP". Bandwidth numbers only support "UDP".

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/create-phone-number",
            body=maybe_transform(
                {
                    "allowed_inbound_country_list": allowed_inbound_country_list,
                    "allowed_outbound_country_list": allowed_outbound_country_list,
                    "area_code": area_code,
                    "country_code": country_code,
                    "fallback_number": fallback_number,
                    "inbound_agents": inbound_agents,
                    "inbound_webhook_url": inbound_webhook_url,
                    "nickname": nickname,
                    "number_provider": number_provider,
                    "outbound_agents": outbound_agents,
                    "phone_number": phone_number,
                    "toll_free": toll_free,
                    "transport": transport,
                },
                phone_number_create_params.PhoneNumberCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=PhoneNumberResponse,
        )

    def retrieve(
        self,
        phone_number: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> PhoneNumberResponse:
        """
        Retrieve details of a specific phone number

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not phone_number:
            raise ValueError(f"Expected a non-empty value for `phone_number` but received {phone_number!r}")
        return self._get(
            path_template("/get-phone-number/{phone_number}", phone_number=phone_number),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=PhoneNumberResponse,
        )

    def update(
        self,
        phone_number: str,
        *,
        allowed_inbound_country_list: Optional[SequenceNotStr[str]] | Omit = omit,
        allowed_outbound_country_list: Optional[SequenceNotStr[str]] | Omit = omit,
        auth_password: str | Omit = omit,
        auth_username: str | Omit = omit,
        codecs: SequenceNotStr[str] | Omit = omit,
        fallback_number: Optional[str] | Omit = omit,
        inbound_agents: Optional[Iterable[phone_number_update_params.InboundAgent]] | Omit = omit,
        inbound_fallback_enabled: bool | Omit = omit,
        inbound_sms_agents: Optional[Iterable[phone_number_update_params.InboundSMSAgent]] | Omit = omit,
        inbound_sms_webhook_url: Optional[str] | Omit = omit,
        inbound_webhook_url: Optional[str] | Omit = omit,
        nickname: Optional[str] | Omit = omit,
        outbound_agents: Optional[Iterable[phone_number_update_params.OutboundAgent]] | Omit = omit,
        outbound_sms_agents: Optional[Iterable[phone_number_update_params.OutboundSMSAgent]] | Omit = omit,
        termination_uri: str | Omit = omit,
        transport: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> PhoneNumberResponse:
        """
        Update settings for a phone number, such as the agents bound to it for inbound
        and outbound calls and SMS. SIP codec preferences apply only to custom phone
        numbers.

        Args:
          allowed_inbound_country_list: List of ISO 3166-1 alpha-2 country codes from which inbound calls are allowed.
              If not set or empty, calls from all countries are allowed.

          allowed_outbound_country_list: List of ISO 3166-1 alpha-2 country codes to which outbound calls are allowed. If
              not set or empty, calls to all countries are allowed.

          auth_password: The password used for authentication for the SIP trunk to update for the phone
              number.

          auth_username: The username used for authentication for the SIP trunk to update for the phone
              number.

          codecs: SIP codec preferences for custom phone numbers and enterprise Bandwidth phone
              numbers, used for inbound and outbound gateway calls. Include AMR-WB first to
              prefer HD Voice, with standard codecs after it for fallback. Retell-managed
              Twilio and Telnyx phone numbers do not support this setting. An empty list uses
              the gateway's default codecs. Codec names are extensible and are not limited to
              the examples.

          fallback_number: When inbound call concurrency is reached and a slot does not free up after
              extended ringing, the call will fall back to this number. Can be either a Retell
              phone number or an external number. Set to null to remove. Cannot be the same as
              this phone number, and cannot be a number that already has its own fallback
              configured (prevents nested forwarding).

          inbound_agents: Inbound agents to bind to the number with weights. If set and non-empty, one
              agent will be picked randomly for each inbound call, with probability
              proportional to the weight. Total weights must add up to 1.

          inbound_fallback_enabled: Whether to enable inbound fallback for this phone number. When enabled, inbound
              calls are transferred to the fallback number. Requires fallback_number to be
              set.

          inbound_sms_agents: Inbound SMS agents to bind to the number with weights. If set and non-empty, one
              agent will be picked randomly for each inbound SMS, with probability
              proportional to the weight. Total weights must add up to 1.

          inbound_sms_webhook_url: If set, Retell will send a webhook for inbound SMS, where you can override the
              agent ID, set dynamic variables, reject the SMS, and configure other fields
              specific to that chat. Includes chat_inbound.chat_id for deduplication across
              HTTP retries. Early setup failures may not create a chat history record.

          inbound_webhook_url: If set, Retell will send a webhook for inbound calls, where you can override the
              agent ID, set dynamic variables, reject the call, and configure other fields
              specific to that call. Includes call_inbound.call_id for deduplication across
              HTTP retries. Early setup failures may not create a call history record.

          nickname: Nickname of the number. This is for your reference only.

          outbound_agents: Outbound agents to bind to the number with weights. If set and non-empty, one
              agent will be picked randomly for each outbound call, with probability
              proportional to the weight. Total weights must add up to 1.

          outbound_sms_agents: Outbound SMS agents to bind to the number with weights. If set and non-empty,
              one agent will be picked randomly for each outbound SMS, with probability
              proportional to the weight. Total weights must add up to 1.

          termination_uri: The termination uri to update for the phone number. This is used for outbound
              calls.

          transport: Outbound transport protocol to update for the phone number. Valid values are
              "TLS", "TCP" and "UDP". Default is "TCP". For managed Twilio numbers, selecting
              "TLS" moves this number to a secure trunk for inbound and outbound calls.
              Selecting "TCP" or "UDP" moves it back to the default trunk.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not phone_number:
            raise ValueError(f"Expected a non-empty value for `phone_number` but received {phone_number!r}")
        return self._patch(
            path_template("/update-phone-number/{phone_number}", phone_number=phone_number),
            body=maybe_transform(
                {
                    "allowed_inbound_country_list": allowed_inbound_country_list,
                    "allowed_outbound_country_list": allowed_outbound_country_list,
                    "auth_password": auth_password,
                    "auth_username": auth_username,
                    "codecs": codecs,
                    "fallback_number": fallback_number,
                    "inbound_agents": inbound_agents,
                    "inbound_fallback_enabled": inbound_fallback_enabled,
                    "inbound_sms_agents": inbound_sms_agents,
                    "inbound_sms_webhook_url": inbound_sms_webhook_url,
                    "inbound_webhook_url": inbound_webhook_url,
                    "nickname": nickname,
                    "outbound_agents": outbound_agents,
                    "outbound_sms_agents": outbound_sms_agents,
                    "termination_uri": termination_uri,
                    "transport": transport,
                },
                phone_number_update_params.PhoneNumberUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=PhoneNumberResponse,
        )

    def list(
        self,
        *,
        limit: int | Omit = omit,
        pagination_key: str | Omit = omit,
        sort_order: Literal["ascending", "descending"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> PhoneNumberListResponse:
        """
        List phone numbers with pagination

        Args:
          limit: Maximum number of items to return.

          pagination_key: Pagination key for fetching the next page.

          sort_order: Sort order for results.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v2/list-phone-numbers",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "pagination_key": pagination_key,
                        "sort_order": sort_order,
                    },
                    phone_number_list_params.PhoneNumberListParams,
                ),
            ),
            cast_to=PhoneNumberListResponse,
        )

    def delete(
        self,
        phone_number: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> None:
        """Delete an existing phone number.

        A number bought from Retell is released back to
        its carrier, and you may not be able to buy it again.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not phone_number:
            raise ValueError(f"Expected a non-empty value for `phone_number` but received {phone_number!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/delete-phone-number/{phone_number}", phone_number=phone_number),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=NoneType,
        )

    def import_(
        self,
        *,
        phone_number: str,
        termination_uri: str,
        allowed_inbound_country_list: Optional[SequenceNotStr[str]] | Omit = omit,
        allowed_outbound_country_list: Optional[SequenceNotStr[str]] | Omit = omit,
        codecs: SequenceNotStr[str] | Omit = omit,
        ignore_e164_validation: bool | Omit = omit,
        inbound_agents: Optional[Iterable[phone_number_import_params.InboundAgent]] | Omit = omit,
        inbound_webhook_url: Optional[str] | Omit = omit,
        nickname: str | Omit = omit,
        outbound_agents: Optional[Iterable[phone_number_import_params.OutboundAgent]] | Omit = omit,
        sip_trunk_auth_password: str | Omit = omit,
        sip_trunk_auth_username: str | Omit = omit,
        transport: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> PhoneNumberResponse:
        """
        Import a phone number you own from custom telephony (SIP trunk) and bind agents
        to it. To buy a number from Retell, use create-phone-number instead.

        Args:
          phone_number: The number you are trying to import in E.164 format of the number (+country
              code, then number with no space, no special characters), used as the unique
              identifier for phone number APIs.

          termination_uri: The termination uri to uniquely identify your elastic SIP trunk. This is used
              for outbound calls. For Twilio elastic SIP trunks it always end with
              ".pstn.twilio.com".

          allowed_inbound_country_list: List of ISO 3166-1 alpha-2 country codes from which inbound calls are allowed.
              If not set or empty, calls from all countries are allowed.

          allowed_outbound_country_list: List of ISO 3166-1 alpha-2 country codes to which outbound calls are allowed. If
              not set or empty, calls to all countries are allowed.

          codecs: SIP codec preferences for custom phone numbers and enterprise Bandwidth phone
              numbers, used for inbound and outbound gateway calls. Include AMR-WB first to
              prefer HD Voice, with standard codecs after it for fallback. Retell-managed
              Twilio and Telnyx phone numbers do not support this setting. An empty list uses
              the gateway's default codecs. Codec names are extensible and are not limited to
              the examples.

          ignore_e164_validation: If true, E.164 validation for phone_number is skipped. This is useful for
              internal pseudo numbers when using custom telephony. If omitted, default is
              true. Must be a boolean literal; string values like "true" or "false" are
              invalid.

          inbound_agents: Inbound agents to bind to the number with weights. If set and non-empty, one
              agent will be picked randomly for each inbound call, with probability
              proportional to the weight. Total weights must add up to 1.

          inbound_webhook_url: If set, Retell will send a webhook for inbound calls, where you can override the
              agent ID, set dynamic variables, reject the call, and configure other fields
              specific to that call. Includes call_inbound.call_id for deduplication across
              HTTP retries. Early setup failures may not create a call history record.

          nickname: Nickname of the number. This is for your reference only.

          outbound_agents: Outbound agents to bind to the number with weights. If set and non-empty, one
              agent will be picked randomly for each outbound call, with probability
              proportional to the weight. Total weights must add up to 1.

          sip_trunk_auth_password: The password used for authentication for the SIP trunk.

          sip_trunk_auth_username: The username used for authentication for the SIP trunk.

          transport: Outbound transport protocol to update for the phone number. Valid values are
              "TLS", "TCP" and "UDP". Default is "TCP".

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/import-phone-number",
            body=maybe_transform(
                {
                    "phone_number": phone_number,
                    "termination_uri": termination_uri,
                    "allowed_inbound_country_list": allowed_inbound_country_list,
                    "allowed_outbound_country_list": allowed_outbound_country_list,
                    "codecs": codecs,
                    "ignore_e164_validation": ignore_e164_validation,
                    "inbound_agents": inbound_agents,
                    "inbound_webhook_url": inbound_webhook_url,
                    "nickname": nickname,
                    "outbound_agents": outbound_agents,
                    "sip_trunk_auth_password": sip_trunk_auth_password,
                    "sip_trunk_auth_username": sip_trunk_auth_username,
                    "transport": transport,
                },
                phone_number_import_params.PhoneNumberImportParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=PhoneNumberResponse,
        )

    def search(
        self,
        *,
        limit: int | Omit = omit,
        pagination_key: str | Omit = omit,
        sort_order: Literal["ascending", "descending"] | Omit = omit,
        filter_criteria: phone_number_search_params.FilterCriteria | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> PhoneNumberSearchResponse:
        """
        List phone numbers with filters and pagination.

        Args:
          limit: Maximum number of items to return.

          pagination_key: Pagination key for fetching the next page.

          sort_order: Sort order for results.

          filter_criteria: Filters for listing phone numbers. All provided filters are connected with AND.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v2/list-phone-numbers",
            body=maybe_transform(
                {"filter_criteria": filter_criteria}, phone_number_search_params.PhoneNumberSearchParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "pagination_key": pagination_key,
                        "sort_order": sort_order,
                    },
                    phone_number_search_params.PhoneNumberSearchParams,
                ),
            ),
            cast_to=PhoneNumberSearchResponse,
        )


class AsyncPhoneNumberResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncPhoneNumberResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncPhoneNumberResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncPhoneNumberResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#with_streaming_response
        """
        return AsyncPhoneNumberResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        allowed_inbound_country_list: Optional[SequenceNotStr[str]] | Omit = omit,
        allowed_outbound_country_list: Optional[SequenceNotStr[str]] | Omit = omit,
        area_code: int | Omit = omit,
        country_code: Literal["US", "CA"] | Omit = omit,
        fallback_number: Optional[str] | Omit = omit,
        inbound_agents: Optional[Iterable[phone_number_create_params.InboundAgent]] | Omit = omit,
        inbound_webhook_url: Optional[str] | Omit = omit,
        nickname: str | Omit = omit,
        number_provider: Literal["twilio", "telnyx", "bandwidth"] | Omit = omit,
        outbound_agents: Optional[Iterable[phone_number_create_params.OutboundAgent]] | Omit = omit,
        phone_number: str | Omit = omit,
        toll_free: bool | Omit = omit,
        transport: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> PhoneNumberResponse:
        """Buy a new phone number from Retell and bind agents to it.

        To use a number from
        your own carrier or SIP trunk, use import-phone-number instead.

        Args:
          allowed_inbound_country_list: List of ISO 3166-1 alpha-2 country codes from which inbound calls are allowed.
              If not set or empty, calls from all countries are allowed.

          allowed_outbound_country_list: List of ISO 3166-1 alpha-2 country codes to which outbound calls are allowed. If
              not set or empty, calls to all countries are allowed.

          area_code: Area code of the number to obtain. Format is a 3 digit integer. Currently only
              supports US area code.

          country_code: The ISO 3166-1 alpha-2 country code of the number you are trying to purchase. If
              left empty, will default to "US".

          fallback_number: When inbound call concurrency is reached and a slot does not free up after
              extended ringing, the call will fall back to this number. Can be either a Retell
              phone number or an external number. Cannot be the same as this phone number, and
              cannot be a number that already has its own fallback configured (prevents nested
              forwarding).

          inbound_agents: Inbound agents to bind to the number with weights. If set and non-empty, one
              agent will be picked randomly for each inbound call, with probability
              proportional to the weight. Total weights must add up to 1.

          inbound_webhook_url: If set, Retell will send a webhook for inbound calls, where you can override the
              agent ID, set dynamic variables, reject the call, and configure other fields
              specific to that call. Includes call_inbound.call_id for deduplication across
              HTTP retries. Early setup failures may not create a call history record.

          nickname: Nickname of the number. This is for your reference only.

          number_provider: The provider to purchase the phone number from. Default to twilio. Bandwidth
              numbers only support UDP transport.

          outbound_agents: Outbound agents to bind to the number with weights. If set and non-empty, one
              agent will be picked randomly for each outbound call, with probability
              proportional to the weight. Total weights must add up to 1.

          phone_number: The number you are trying to purchase in E.164 format of the number (+country
              code then number with no space and no special characters).

          toll_free: Whether to purchase a toll-free number. Toll-free numbers incur higher costs.

          transport: Outbound transport protocol to use for the phone number. Valid values are "TLS",
              "TCP" and "UDP". Default is "TCP". For managed Twilio numbers, "TLS" enables TLS
              signaling and SRTP media in both directions. Telnyx numbers support "TCP" and
              "UDP". Bandwidth numbers only support "UDP".

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/create-phone-number",
            body=await async_maybe_transform(
                {
                    "allowed_inbound_country_list": allowed_inbound_country_list,
                    "allowed_outbound_country_list": allowed_outbound_country_list,
                    "area_code": area_code,
                    "country_code": country_code,
                    "fallback_number": fallback_number,
                    "inbound_agents": inbound_agents,
                    "inbound_webhook_url": inbound_webhook_url,
                    "nickname": nickname,
                    "number_provider": number_provider,
                    "outbound_agents": outbound_agents,
                    "phone_number": phone_number,
                    "toll_free": toll_free,
                    "transport": transport,
                },
                phone_number_create_params.PhoneNumberCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=PhoneNumberResponse,
        )

    async def retrieve(
        self,
        phone_number: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> PhoneNumberResponse:
        """
        Retrieve details of a specific phone number

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not phone_number:
            raise ValueError(f"Expected a non-empty value for `phone_number` but received {phone_number!r}")
        return await self._get(
            path_template("/get-phone-number/{phone_number}", phone_number=phone_number),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=PhoneNumberResponse,
        )

    async def update(
        self,
        phone_number: str,
        *,
        allowed_inbound_country_list: Optional[SequenceNotStr[str]] | Omit = omit,
        allowed_outbound_country_list: Optional[SequenceNotStr[str]] | Omit = omit,
        auth_password: str | Omit = omit,
        auth_username: str | Omit = omit,
        codecs: SequenceNotStr[str] | Omit = omit,
        fallback_number: Optional[str] | Omit = omit,
        inbound_agents: Optional[Iterable[phone_number_update_params.InboundAgent]] | Omit = omit,
        inbound_fallback_enabled: bool | Omit = omit,
        inbound_sms_agents: Optional[Iterable[phone_number_update_params.InboundSMSAgent]] | Omit = omit,
        inbound_sms_webhook_url: Optional[str] | Omit = omit,
        inbound_webhook_url: Optional[str] | Omit = omit,
        nickname: Optional[str] | Omit = omit,
        outbound_agents: Optional[Iterable[phone_number_update_params.OutboundAgent]] | Omit = omit,
        outbound_sms_agents: Optional[Iterable[phone_number_update_params.OutboundSMSAgent]] | Omit = omit,
        termination_uri: str | Omit = omit,
        transport: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> PhoneNumberResponse:
        """
        Update settings for a phone number, such as the agents bound to it for inbound
        and outbound calls and SMS. SIP codec preferences apply only to custom phone
        numbers.

        Args:
          allowed_inbound_country_list: List of ISO 3166-1 alpha-2 country codes from which inbound calls are allowed.
              If not set or empty, calls from all countries are allowed.

          allowed_outbound_country_list: List of ISO 3166-1 alpha-2 country codes to which outbound calls are allowed. If
              not set or empty, calls to all countries are allowed.

          auth_password: The password used for authentication for the SIP trunk to update for the phone
              number.

          auth_username: The username used for authentication for the SIP trunk to update for the phone
              number.

          codecs: SIP codec preferences for custom phone numbers and enterprise Bandwidth phone
              numbers, used for inbound and outbound gateway calls. Include AMR-WB first to
              prefer HD Voice, with standard codecs after it for fallback. Retell-managed
              Twilio and Telnyx phone numbers do not support this setting. An empty list uses
              the gateway's default codecs. Codec names are extensible and are not limited to
              the examples.

          fallback_number: When inbound call concurrency is reached and a slot does not free up after
              extended ringing, the call will fall back to this number. Can be either a Retell
              phone number or an external number. Set to null to remove. Cannot be the same as
              this phone number, and cannot be a number that already has its own fallback
              configured (prevents nested forwarding).

          inbound_agents: Inbound agents to bind to the number with weights. If set and non-empty, one
              agent will be picked randomly for each inbound call, with probability
              proportional to the weight. Total weights must add up to 1.

          inbound_fallback_enabled: Whether to enable inbound fallback for this phone number. When enabled, inbound
              calls are transferred to the fallback number. Requires fallback_number to be
              set.

          inbound_sms_agents: Inbound SMS agents to bind to the number with weights. If set and non-empty, one
              agent will be picked randomly for each inbound SMS, with probability
              proportional to the weight. Total weights must add up to 1.

          inbound_sms_webhook_url: If set, Retell will send a webhook for inbound SMS, where you can override the
              agent ID, set dynamic variables, reject the SMS, and configure other fields
              specific to that chat. Includes chat_inbound.chat_id for deduplication across
              HTTP retries. Early setup failures may not create a chat history record.

          inbound_webhook_url: If set, Retell will send a webhook for inbound calls, where you can override the
              agent ID, set dynamic variables, reject the call, and configure other fields
              specific to that call. Includes call_inbound.call_id for deduplication across
              HTTP retries. Early setup failures may not create a call history record.

          nickname: Nickname of the number. This is for your reference only.

          outbound_agents: Outbound agents to bind to the number with weights. If set and non-empty, one
              agent will be picked randomly for each outbound call, with probability
              proportional to the weight. Total weights must add up to 1.

          outbound_sms_agents: Outbound SMS agents to bind to the number with weights. If set and non-empty,
              one agent will be picked randomly for each outbound SMS, with probability
              proportional to the weight. Total weights must add up to 1.

          termination_uri: The termination uri to update for the phone number. This is used for outbound
              calls.

          transport: Outbound transport protocol to update for the phone number. Valid values are
              "TLS", "TCP" and "UDP". Default is "TCP". For managed Twilio numbers, selecting
              "TLS" moves this number to a secure trunk for inbound and outbound calls.
              Selecting "TCP" or "UDP" moves it back to the default trunk.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not phone_number:
            raise ValueError(f"Expected a non-empty value for `phone_number` but received {phone_number!r}")
        return await self._patch(
            path_template("/update-phone-number/{phone_number}", phone_number=phone_number),
            body=await async_maybe_transform(
                {
                    "allowed_inbound_country_list": allowed_inbound_country_list,
                    "allowed_outbound_country_list": allowed_outbound_country_list,
                    "auth_password": auth_password,
                    "auth_username": auth_username,
                    "codecs": codecs,
                    "fallback_number": fallback_number,
                    "inbound_agents": inbound_agents,
                    "inbound_fallback_enabled": inbound_fallback_enabled,
                    "inbound_sms_agents": inbound_sms_agents,
                    "inbound_sms_webhook_url": inbound_sms_webhook_url,
                    "inbound_webhook_url": inbound_webhook_url,
                    "nickname": nickname,
                    "outbound_agents": outbound_agents,
                    "outbound_sms_agents": outbound_sms_agents,
                    "termination_uri": termination_uri,
                    "transport": transport,
                },
                phone_number_update_params.PhoneNumberUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=PhoneNumberResponse,
        )

    async def list(
        self,
        *,
        limit: int | Omit = omit,
        pagination_key: str | Omit = omit,
        sort_order: Literal["ascending", "descending"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> PhoneNumberListResponse:
        """
        List phone numbers with pagination

        Args:
          limit: Maximum number of items to return.

          pagination_key: Pagination key for fetching the next page.

          sort_order: Sort order for results.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v2/list-phone-numbers",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=await async_maybe_transform(
                    {
                        "limit": limit,
                        "pagination_key": pagination_key,
                        "sort_order": sort_order,
                    },
                    phone_number_list_params.PhoneNumberListParams,
                ),
            ),
            cast_to=PhoneNumberListResponse,
        )

    async def delete(
        self,
        phone_number: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> None:
        """Delete an existing phone number.

        A number bought from Retell is released back to
        its carrier, and you may not be able to buy it again.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not phone_number:
            raise ValueError(f"Expected a non-empty value for `phone_number` but received {phone_number!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/delete-phone-number/{phone_number}", phone_number=phone_number),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=NoneType,
        )

    async def import_(
        self,
        *,
        phone_number: str,
        termination_uri: str,
        allowed_inbound_country_list: Optional[SequenceNotStr[str]] | Omit = omit,
        allowed_outbound_country_list: Optional[SequenceNotStr[str]] | Omit = omit,
        codecs: SequenceNotStr[str] | Omit = omit,
        ignore_e164_validation: bool | Omit = omit,
        inbound_agents: Optional[Iterable[phone_number_import_params.InboundAgent]] | Omit = omit,
        inbound_webhook_url: Optional[str] | Omit = omit,
        nickname: str | Omit = omit,
        outbound_agents: Optional[Iterable[phone_number_import_params.OutboundAgent]] | Omit = omit,
        sip_trunk_auth_password: str | Omit = omit,
        sip_trunk_auth_username: str | Omit = omit,
        transport: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> PhoneNumberResponse:
        """
        Import a phone number you own from custom telephony (SIP trunk) and bind agents
        to it. To buy a number from Retell, use create-phone-number instead.

        Args:
          phone_number: The number you are trying to import in E.164 format of the number (+country
              code, then number with no space, no special characters), used as the unique
              identifier for phone number APIs.

          termination_uri: The termination uri to uniquely identify your elastic SIP trunk. This is used
              for outbound calls. For Twilio elastic SIP trunks it always end with
              ".pstn.twilio.com".

          allowed_inbound_country_list: List of ISO 3166-1 alpha-2 country codes from which inbound calls are allowed.
              If not set or empty, calls from all countries are allowed.

          allowed_outbound_country_list: List of ISO 3166-1 alpha-2 country codes to which outbound calls are allowed. If
              not set or empty, calls to all countries are allowed.

          codecs: SIP codec preferences for custom phone numbers and enterprise Bandwidth phone
              numbers, used for inbound and outbound gateway calls. Include AMR-WB first to
              prefer HD Voice, with standard codecs after it for fallback. Retell-managed
              Twilio and Telnyx phone numbers do not support this setting. An empty list uses
              the gateway's default codecs. Codec names are extensible and are not limited to
              the examples.

          ignore_e164_validation: If true, E.164 validation for phone_number is skipped. This is useful for
              internal pseudo numbers when using custom telephony. If omitted, default is
              true. Must be a boolean literal; string values like "true" or "false" are
              invalid.

          inbound_agents: Inbound agents to bind to the number with weights. If set and non-empty, one
              agent will be picked randomly for each inbound call, with probability
              proportional to the weight. Total weights must add up to 1.

          inbound_webhook_url: If set, Retell will send a webhook for inbound calls, where you can override the
              agent ID, set dynamic variables, reject the call, and configure other fields
              specific to that call. Includes call_inbound.call_id for deduplication across
              HTTP retries. Early setup failures may not create a call history record.

          nickname: Nickname of the number. This is for your reference only.

          outbound_agents: Outbound agents to bind to the number with weights. If set and non-empty, one
              agent will be picked randomly for each outbound call, with probability
              proportional to the weight. Total weights must add up to 1.

          sip_trunk_auth_password: The password used for authentication for the SIP trunk.

          sip_trunk_auth_username: The username used for authentication for the SIP trunk.

          transport: Outbound transport protocol to update for the phone number. Valid values are
              "TLS", "TCP" and "UDP". Default is "TCP".

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/import-phone-number",
            body=await async_maybe_transform(
                {
                    "phone_number": phone_number,
                    "termination_uri": termination_uri,
                    "allowed_inbound_country_list": allowed_inbound_country_list,
                    "allowed_outbound_country_list": allowed_outbound_country_list,
                    "codecs": codecs,
                    "ignore_e164_validation": ignore_e164_validation,
                    "inbound_agents": inbound_agents,
                    "inbound_webhook_url": inbound_webhook_url,
                    "nickname": nickname,
                    "outbound_agents": outbound_agents,
                    "sip_trunk_auth_password": sip_trunk_auth_password,
                    "sip_trunk_auth_username": sip_trunk_auth_username,
                    "transport": transport,
                },
                phone_number_import_params.PhoneNumberImportParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=PhoneNumberResponse,
        )

    async def search(
        self,
        *,
        limit: int | Omit = omit,
        pagination_key: str | Omit = omit,
        sort_order: Literal["ascending", "descending"] | Omit = omit,
        filter_criteria: phone_number_search_params.FilterCriteria | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> PhoneNumberSearchResponse:
        """
        List phone numbers with filters and pagination.

        Args:
          limit: Maximum number of items to return.

          pagination_key: Pagination key for fetching the next page.

          sort_order: Sort order for results.

          filter_criteria: Filters for listing phone numbers. All provided filters are connected with AND.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v2/list-phone-numbers",
            body=await async_maybe_transform(
                {"filter_criteria": filter_criteria}, phone_number_search_params.PhoneNumberSearchParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=await async_maybe_transform(
                    {
                        "limit": limit,
                        "pagination_key": pagination_key,
                        "sort_order": sort_order,
                    },
                    phone_number_search_params.PhoneNumberSearchParams,
                ),
            ),
            cast_to=PhoneNumberSearchResponse,
        )


class PhoneNumberResourceWithRawResponse:
    def __init__(self, phone_number: PhoneNumberResource) -> None:
        self._phone_number = phone_number

        self.create = to_raw_response_wrapper(
            phone_number.create,
        )
        self.retrieve = to_raw_response_wrapper(
            phone_number.retrieve,
        )
        self.update = to_raw_response_wrapper(
            phone_number.update,
        )
        self.list = to_raw_response_wrapper(
            phone_number.list,
        )
        self.delete = to_raw_response_wrapper(
            phone_number.delete,
        )
        self.import_ = to_raw_response_wrapper(
            phone_number.import_,
        )
        self.search = to_raw_response_wrapper(
            phone_number.search,
        )


class AsyncPhoneNumberResourceWithRawResponse:
    def __init__(self, phone_number: AsyncPhoneNumberResource) -> None:
        self._phone_number = phone_number

        self.create = async_to_raw_response_wrapper(
            phone_number.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            phone_number.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            phone_number.update,
        )
        self.list = async_to_raw_response_wrapper(
            phone_number.list,
        )
        self.delete = async_to_raw_response_wrapper(
            phone_number.delete,
        )
        self.import_ = async_to_raw_response_wrapper(
            phone_number.import_,
        )
        self.search = async_to_raw_response_wrapper(
            phone_number.search,
        )


class PhoneNumberResourceWithStreamingResponse:
    def __init__(self, phone_number: PhoneNumberResource) -> None:
        self._phone_number = phone_number

        self.create = to_streamed_response_wrapper(
            phone_number.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            phone_number.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            phone_number.update,
        )
        self.list = to_streamed_response_wrapper(
            phone_number.list,
        )
        self.delete = to_streamed_response_wrapper(
            phone_number.delete,
        )
        self.import_ = to_streamed_response_wrapper(
            phone_number.import_,
        )
        self.search = to_streamed_response_wrapper(
            phone_number.search,
        )


class AsyncPhoneNumberResourceWithStreamingResponse:
    def __init__(self, phone_number: AsyncPhoneNumberResource) -> None:
        self._phone_number = phone_number

        self.create = async_to_streamed_response_wrapper(
            phone_number.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            phone_number.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            phone_number.update,
        )
        self.list = async_to_streamed_response_wrapper(
            phone_number.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            phone_number.delete,
        )
        self.import_ = async_to_streamed_response_wrapper(
            phone_number.import_,
        )
        self.search = async_to_streamed_response_wrapper(
            phone_number.search,
        )
