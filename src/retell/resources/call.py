# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Any, Dict, Union, Optional, cast
from typing_extensions import Literal

import httpx

from ..types import (
    call_list_params,
    call_update_params,
    call_update_live_params,
    call_take_over_live_params,
    call_create_web_call_params,
    call_create_phone_call_params,
    call_register_phone_call_params,
)
from .._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from .._utils import is_given, path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._constants import DEFAULT_TIMEOUT
from .._base_client import make_request_options
from ..types.call_response import CallResponse
from ..types.call_list_response import CallListResponse
from ..types.phone_call_response import PhoneCallResponse
from ..types.create_web_call_response import CreateWebCallResponse
from ..types.call_listen_live_response import CallListenLiveResponse
from ..types.call_update_live_response import CallUpdateLiveResponse
from ..types.call_take_over_live_response import CallTakeOverLiveResponse

__all__ = ["CallResource", "AsyncCallResource"]


class CallResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> CallResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#accessing-raw-response-data-eg-headers
        """
        return CallResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> CallResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#with_streaming_response
        """
        return CallResourceWithStreamingResponse(self)

    def retrieve(
        self,
        call_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CallResponse:
        """
        Retrieve details of a specific call

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return cast(
            CallResponse,
            self._get(
                path_template("/v2/get-call/{call_id}", call_id=call_id),
                options=make_request_options(
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    max_retries=max_retries,
                ),
                cast_to=cast(Any, CallResponse),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    def update(
        self,
        call_id: str,
        *,
        custom_attributes: Dict[str, Union[str, float, bool]] | Omit = omit,
        data_storage_setting: Literal["everything", "everything_except_pii", "basic_attributes_only"] | Omit = omit,
        metadata: object | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CallResponse:
        """
        Update metadata and sensitive data storage settings for an existing call.

        Args:
          custom_attributes: Custom attributes for the call, as key-value pairs. Each attribute must first be
              defined for your organization in the Retell dashboard (Call History → Actions →
              Custom attributes) before it can be set here. The object key must match the id
              of an existing organization-level custom attribute; keys that do not match a
              defined attribute are ignored and will not be saved. Values must be a string,
              number, or boolean.

          data_storage_setting: Data storage setting for this call. Overrides the agent's default setting.
              "everything" stores all data, "everything_except_pii" excludes PII when
              possible, "basic_attributes_only" stores only metadata. Cannot be downgraded
              from more restrictive to less restrictive settings. Applies to linked transfer
              sub-calls as well; completed sub-calls are cleaned immediately, and active
              sub-calls use the updated setting when they finish.

          metadata: An arbitrary object for storage purpose only. You can put anything here like
              your internal customer id associated with the call. Not used for processing. You
              can later get this field from the call object. Size limited to 50kB max.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return cast(
            CallResponse,
            self._patch(
                path_template("/v2/update-call/{call_id}", call_id=call_id),
                body=maybe_transform(
                    {
                        "custom_attributes": custom_attributes,
                        "data_storage_setting": data_storage_setting,
                        "metadata": metadata,
                    },
                    call_update_params.CallUpdateParams,
                ),
                options=make_request_options(
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    max_retries=max_retries,
                ),
                cast_to=cast(Any, CallResponse),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    def list(
        self,
        *,
        filter_criteria: call_list_params.FilterCriteria | Omit = omit,
        include_total: bool | Omit = omit,
        limit: int | Omit = omit,
        pagination_key: str | Omit = omit,
        skip: int | Omit = omit,
        sort_order: Literal["ascending", "descending"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CallListResponse:
        """
        List calls with unified cursor pagination response.

        Args:
          filter_criteria: Filter criteria for calls. All conditions are implicitly connected with AND.

          include_total: Whether to include `total` (count of all calls matching `filter_criteria`,
              ignoring `limit`/`skip`/`pagination_key`) in the response. Defaults to false.
              Each enabled request triggers an additional aggregate query, so opt in only when
              the total is needed.

          limit: Maximum number of calls to return.

          pagination_key: Opaque pagination cursor from a previous response.

          skip: Number of records to skip for pagination.

          sort_order: Sort calls by `start_timestamp` in ascending or descending order.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not is_given(timeout) and self._client.timeout == DEFAULT_TIMEOUT:
            timeout = 300
        return self._post(
            "/v3/list-calls",
            body=maybe_transform(
                {
                    "filter_criteria": filter_criteria,
                    "include_total": include_total,
                    "limit": limit,
                    "pagination_key": pagination_key,
                    "skip": skip,
                    "sort_order": sort_order,
                },
                call_list_params.CallListParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CallListResponse,
        )

    def delete(
        self,
        call_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> None:
        """Delete a specific call and its associated data, such as transcript and
        recording.

        This cannot be undone. A call that has not ended cannot be deleted;
        end an ongoing call first with stop-call.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/v2/delete-call/{call_id}", call_id=call_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=NoneType,
        )

    def create_phone_call(
        self,
        *,
        from_number: str,
        to_number: str,
        agent_override: call_create_phone_call_params.AgentOverride | Omit = omit,
        custom_sip_headers: Dict[str, str] | Omit = omit,
        honor_internal_dnc: bool | Omit = omit,
        idempotency_key: str | Omit = omit,
        ignore_e164_validation: bool | Omit = omit,
        metadata: object | Omit = omit,
        override_agent_id: str | Omit = omit,
        override_agent_version: Union[str, int] | Omit = omit,
        retell_llm_dynamic_variables: Dict[str, str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> PhoneCallResponse:
        """Create a new outbound phone call.

        For many calls at once use create-batch-call,
        for multi-step outreach create-campaign, and for a browser call create-web-call.
        The call uses the outbound agent bound to `from_number` (see
        list-phone-numbers), or the voice agent in `override_agent_id`; with neither,
        the request fails.

        Args:
          from_number: The number you own in E.164 format. Must be a number purchased from Retell or
              imported to Retell.

          to_number: The number you want to call, in E.164 format. If using a number purchased from
              Retell, only US numbers are supported as destination.

          agent_override: For this particular call, override agent configuration with these settings. This
              allows you to customize agent behavior for individual calls without modifying
              the base agent.

          custom_sip_headers: Add optional custom SIP headers to the call.

          honor_internal_dnc: If true, the call is rejected with a 400 error when the contact for to_number is
              marked do_not_call. The check is skipped when the organization has opted out of
              contacts. If omitted, the default value is false.

          idempotency_key: Optional key to retry the same request for up to one hour without creating
              another call. Use a new key for each new call.

          ignore_e164_validation: If true, the e.164 validation will be ignored for the from_number. This can be
              useful when you want to dial to internal pseudo numbers. This only applies when
              you are using custom telephony and does not apply when you are using Retell
              Telephony. If omitted, the default value is false.

          metadata: An arbitrary object for storage purpose only. You can put anything here like
              your internal customer id associated with the call. Not used for processing. You
              can later get this field from the call object.

          override_agent_id: For this particular call, override the agent used with this agent id. This does
              not bind the agent to this number, this is for one time override.

          override_agent_version: For this particular call, override the agent version used with this version.
              This does not bind the agent version to this number, this is for one time
              override.

          retell_llm_dynamic_variables: Add optional dynamic variables in key value pairs of string that injects into
              your Response Engine prompt and tool description. Only applicable for Response
              Engine.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not is_given(max_retries):
            max_retries = 0
        if not is_given(timeout) and self._client.timeout == DEFAULT_TIMEOUT:
            timeout = 120
        return self._post(
            "/v2/create-phone-call",
            body=maybe_transform(
                {
                    "from_number": from_number,
                    "to_number": to_number,
                    "agent_override": agent_override,
                    "custom_sip_headers": custom_sip_headers,
                    "honor_internal_dnc": honor_internal_dnc,
                    "idempotency_key": idempotency_key,
                    "ignore_e164_validation": ignore_e164_validation,
                    "metadata": metadata,
                    "override_agent_id": override_agent_id,
                    "override_agent_version": override_agent_version,
                    "retell_llm_dynamic_variables": retell_llm_dynamic_variables,
                },
                call_create_phone_call_params.CallCreatePhoneCallParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=PhoneCallResponse,
        )

    def create_web_call(
        self,
        *,
        agent_id: str,
        agent_override: call_create_web_call_params.AgentOverride | Omit = omit,
        agent_version: Union[str, int] | Omit = omit,
        current_node_id: Optional[str] | Omit = omit,
        current_state: Optional[str] | Omit = omit,
        metadata: object | Omit = omit,
        retell_llm_dynamic_variables: Dict[str, str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CreateWebCallResponse:
        """
        Create a new web call and return browser connection details.

        Args:
          agent_id: Unique id of the voice agent used for the call. A payment agent starts an
              isolated PCI test call that ends when payment completes.

          agent_override: For this particular call, override agent configuration with these settings. This
              allows you to customize agent behavior for individual calls without modifying
              the base agent.

          agent_version: The version of the agent to use for the call.

          current_node_id: Start the call at this conversation flow node (stage). Must be a valid node id
              in the agent's conversation flow. Only applicable when the agent uses
              conversation flow as the response engine. For a payment agent, the node belongs
              to its own conversation flow. Ignored for retell-llm agents.

          current_state: Start the conversation in this state (stage). Must be a valid state name in the
              agent's Retell LLM. Only applicable when the agent uses Retell LLM with states.
              Ignored for conversation-flow agents.

          metadata: An arbitrary object for storage purpose only. You can put anything here like
              your internal customer id associated with the call. Not used for processing. You
              can later get this field from the call object.

          retell_llm_dynamic_variables: Add optional dynamic variables in key value pairs of string that injects into
              your Response Engine prompt and tool description. Only applicable for Response
              Engine.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v3/create-web-call",
            body=maybe_transform(
                {
                    "agent_id": agent_id,
                    "agent_override": agent_override,
                    "agent_version": agent_version,
                    "current_node_id": current_node_id,
                    "current_state": current_state,
                    "metadata": metadata,
                    "retell_llm_dynamic_variables": retell_llm_dynamic_variables,
                },
                call_create_web_call_params.CallCreateWebCallParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CreateWebCallResponse,
        )

    def listen_live(
        self,
        call_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CallListenLiveResponse:
        """
        Mint a subscribe-only access token for an in-progress call so a client can
        listen to live audio. The returned token grants join + subscribe on the call's
        existing audio room; it cannot publish. The call must be in ONGOING status.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return self._post(
            path_template("/v2/listen-live-call/{call_id}", call_id=call_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CallListenLiveResponse,
        )

    def register_phone_call(
        self,
        *,
        agent_id: str,
        agent_override: call_register_phone_call_params.AgentOverride | Omit = omit,
        agent_version: Union[str, int] | Omit = omit,
        direction: Literal["inbound", "outbound"] | Omit = omit,
        from_number: str | Omit = omit,
        metadata: object | Omit = omit,
        retell_llm_dynamic_variables: Dict[str, str] | Omit = omit,
        to_number: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> PhoneCallResponse:
        """
        Register a phone call for custom telephony, where your own telephony system
        connects the call to Retell; it returns the `call_id` for that connection. To
        place a call from a number bought or imported in Retell, use create-phone-call
        instead.

        Args:
          agent_id: The agent to use for the call.

          agent_override: For this particular call, override agent configuration with these settings. This
              allows you to customize agent behavior for individual calls without modifying
              the base agent.

          agent_version: The version of the agent to use for the call.

          direction: Direction of the phone call. Stored for tracking purpose.

          from_number: The number you own in E.164 format. Stored for tracking purpose.

          metadata: An arbitrary object for storage purpose only. You can put anything here like
              your internal customer id associated with the call. Not used for processing. You
              can later get this field from the call object.

          retell_llm_dynamic_variables: Add optional dynamic variables in key value pairs of string that injects into
              your Response Engine prompt and tool description. Only applicable for Response
              Engine.

          to_number: The number you want to call, in E.164 format. Stored for tracking purpose.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v2/register-phone-call",
            body=maybe_transform(
                {
                    "agent_id": agent_id,
                    "agent_override": agent_override,
                    "agent_version": agent_version,
                    "direction": direction,
                    "from_number": from_number,
                    "metadata": metadata,
                    "retell_llm_dynamic_variables": retell_llm_dynamic_variables,
                    "to_number": to_number,
                },
                call_register_phone_call_params.CallRegisterPhoneCallParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=PhoneCallResponse,
        )

    def rerun_analysis(
        self,
        call_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CallResponse:
        """Rerun post-call analysis for a specific call.

        This operation incurs charges.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return cast(
            CallResponse,
            self._put(
                path_template("/rerun-call-analysis/{call_id}", call_id=call_id),
                options=make_request_options(
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    max_retries=max_retries,
                ),
                cast_to=cast(Any, CallResponse),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    def stop(
        self,
        call_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> None:
        """
        Stop an ongoing call.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            path_template("/v2/stop-call/{call_id}", call_id=call_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=NoneType,
        )

    def take_over_live(
        self,
        call_id: str,
        *,
        participant_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CallTakeOverLiveResponse:
        """Take over an in-progress call from the AI agent.

        The agent stops responding and
        the specified live-listen participant is allowed to speak directly to the
        caller. The call must be in ONGOING status. Calls cannot be taken over while a
        PCI session is active.

        Args:
          participant_id: The id of the live-listen participant to upgrade, obtained when joining via
              /v2/listen-live-call.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return self._post(
            path_template("/v2/take-over-live-call/{call_id}", call_id=call_id),
            body=maybe_transform({"participant_id": participant_id}, call_take_over_live_params.CallTakeOverLiveParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CallTakeOverLiveResponse,
        )

    def update_live(
        self,
        call_id: str,
        *,
        call_control: call_update_live_params.CallControl | Omit = omit,
        fields_to_override: call_update_live_params.FieldsToOverride | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CallUpdateLiveResponse:
        """Update an ongoing call at runtime.

        Supports overriding dynamic variables,
        metadata, and the data storage setting on the running call, and controlling the
        live agent (inject context, trigger a response). These overrides take effect
        immediately on the live call; metadata and data storage setting changes are also
        persisted to the call record. To update a call that is no longer ongoing, use
        /v2/update-call/{call_id}.

        Args:
          call_control: Live agent control. At least one of `additional_context` or `trigger_response`
              should be supplied; an empty object is a no-op.

          fields_to_override: Call fields to override on the running call. Each field is applied to the live
              call immediately; omitted fields are left unchanged.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return self._patch(
            path_template("/v2/update-live-call/{call_id}", call_id=call_id),
            body=maybe_transform(
                {
                    "call_control": call_control,
                    "fields_to_override": fields_to_override,
                },
                call_update_live_params.CallUpdateLiveParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CallUpdateLiveResponse,
        )


class AsyncCallResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncCallResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncCallResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncCallResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#with_streaming_response
        """
        return AsyncCallResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        call_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CallResponse:
        """
        Retrieve details of a specific call

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return cast(
            CallResponse,
            await self._get(
                path_template("/v2/get-call/{call_id}", call_id=call_id),
                options=make_request_options(
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    max_retries=max_retries,
                ),
                cast_to=cast(Any, CallResponse),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    async def update(
        self,
        call_id: str,
        *,
        custom_attributes: Dict[str, Union[str, float, bool]] | Omit = omit,
        data_storage_setting: Literal["everything", "everything_except_pii", "basic_attributes_only"] | Omit = omit,
        metadata: object | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CallResponse:
        """
        Update metadata and sensitive data storage settings for an existing call.

        Args:
          custom_attributes: Custom attributes for the call, as key-value pairs. Each attribute must first be
              defined for your organization in the Retell dashboard (Call History → Actions →
              Custom attributes) before it can be set here. The object key must match the id
              of an existing organization-level custom attribute; keys that do not match a
              defined attribute are ignored and will not be saved. Values must be a string,
              number, or boolean.

          data_storage_setting: Data storage setting for this call. Overrides the agent's default setting.
              "everything" stores all data, "everything_except_pii" excludes PII when
              possible, "basic_attributes_only" stores only metadata. Cannot be downgraded
              from more restrictive to less restrictive settings. Applies to linked transfer
              sub-calls as well; completed sub-calls are cleaned immediately, and active
              sub-calls use the updated setting when they finish.

          metadata: An arbitrary object for storage purpose only. You can put anything here like
              your internal customer id associated with the call. Not used for processing. You
              can later get this field from the call object. Size limited to 50kB max.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return cast(
            CallResponse,
            await self._patch(
                path_template("/v2/update-call/{call_id}", call_id=call_id),
                body=await async_maybe_transform(
                    {
                        "custom_attributes": custom_attributes,
                        "data_storage_setting": data_storage_setting,
                        "metadata": metadata,
                    },
                    call_update_params.CallUpdateParams,
                ),
                options=make_request_options(
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    max_retries=max_retries,
                ),
                cast_to=cast(Any, CallResponse),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    async def list(
        self,
        *,
        filter_criteria: call_list_params.FilterCriteria | Omit = omit,
        include_total: bool | Omit = omit,
        limit: int | Omit = omit,
        pagination_key: str | Omit = omit,
        skip: int | Omit = omit,
        sort_order: Literal["ascending", "descending"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CallListResponse:
        """
        List calls with unified cursor pagination response.

        Args:
          filter_criteria: Filter criteria for calls. All conditions are implicitly connected with AND.

          include_total: Whether to include `total` (count of all calls matching `filter_criteria`,
              ignoring `limit`/`skip`/`pagination_key`) in the response. Defaults to false.
              Each enabled request triggers an additional aggregate query, so opt in only when
              the total is needed.

          limit: Maximum number of calls to return.

          pagination_key: Opaque pagination cursor from a previous response.

          skip: Number of records to skip for pagination.

          sort_order: Sort calls by `start_timestamp` in ascending or descending order.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not is_given(timeout) and self._client.timeout == DEFAULT_TIMEOUT:
            timeout = 300
        return await self._post(
            "/v3/list-calls",
            body=await async_maybe_transform(
                {
                    "filter_criteria": filter_criteria,
                    "include_total": include_total,
                    "limit": limit,
                    "pagination_key": pagination_key,
                    "skip": skip,
                    "sort_order": sort_order,
                },
                call_list_params.CallListParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CallListResponse,
        )

    async def delete(
        self,
        call_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> None:
        """Delete a specific call and its associated data, such as transcript and
        recording.

        This cannot be undone. A call that has not ended cannot be deleted;
        end an ongoing call first with stop-call.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/v2/delete-call/{call_id}", call_id=call_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=NoneType,
        )

    async def create_phone_call(
        self,
        *,
        from_number: str,
        to_number: str,
        agent_override: call_create_phone_call_params.AgentOverride | Omit = omit,
        custom_sip_headers: Dict[str, str] | Omit = omit,
        honor_internal_dnc: bool | Omit = omit,
        idempotency_key: str | Omit = omit,
        ignore_e164_validation: bool | Omit = omit,
        metadata: object | Omit = omit,
        override_agent_id: str | Omit = omit,
        override_agent_version: Union[str, int] | Omit = omit,
        retell_llm_dynamic_variables: Dict[str, str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> PhoneCallResponse:
        """Create a new outbound phone call.

        For many calls at once use create-batch-call,
        for multi-step outreach create-campaign, and for a browser call create-web-call.
        The call uses the outbound agent bound to `from_number` (see
        list-phone-numbers), or the voice agent in `override_agent_id`; with neither,
        the request fails.

        Args:
          from_number: The number you own in E.164 format. Must be a number purchased from Retell or
              imported to Retell.

          to_number: The number you want to call, in E.164 format. If using a number purchased from
              Retell, only US numbers are supported as destination.

          agent_override: For this particular call, override agent configuration with these settings. This
              allows you to customize agent behavior for individual calls without modifying
              the base agent.

          custom_sip_headers: Add optional custom SIP headers to the call.

          honor_internal_dnc: If true, the call is rejected with a 400 error when the contact for to_number is
              marked do_not_call. The check is skipped when the organization has opted out of
              contacts. If omitted, the default value is false.

          idempotency_key: Optional key to retry the same request for up to one hour without creating
              another call. Use a new key for each new call.

          ignore_e164_validation: If true, the e.164 validation will be ignored for the from_number. This can be
              useful when you want to dial to internal pseudo numbers. This only applies when
              you are using custom telephony and does not apply when you are using Retell
              Telephony. If omitted, the default value is false.

          metadata: An arbitrary object for storage purpose only. You can put anything here like
              your internal customer id associated with the call. Not used for processing. You
              can later get this field from the call object.

          override_agent_id: For this particular call, override the agent used with this agent id. This does
              not bind the agent to this number, this is for one time override.

          override_agent_version: For this particular call, override the agent version used with this version.
              This does not bind the agent version to this number, this is for one time
              override.

          retell_llm_dynamic_variables: Add optional dynamic variables in key value pairs of string that injects into
              your Response Engine prompt and tool description. Only applicable for Response
              Engine.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not is_given(max_retries):
            max_retries = 0
        if not is_given(timeout) and self._client.timeout == DEFAULT_TIMEOUT:
            timeout = 120
        return await self._post(
            "/v2/create-phone-call",
            body=await async_maybe_transform(
                {
                    "from_number": from_number,
                    "to_number": to_number,
                    "agent_override": agent_override,
                    "custom_sip_headers": custom_sip_headers,
                    "honor_internal_dnc": honor_internal_dnc,
                    "idempotency_key": idempotency_key,
                    "ignore_e164_validation": ignore_e164_validation,
                    "metadata": metadata,
                    "override_agent_id": override_agent_id,
                    "override_agent_version": override_agent_version,
                    "retell_llm_dynamic_variables": retell_llm_dynamic_variables,
                },
                call_create_phone_call_params.CallCreatePhoneCallParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=PhoneCallResponse,
        )

    async def create_web_call(
        self,
        *,
        agent_id: str,
        agent_override: call_create_web_call_params.AgentOverride | Omit = omit,
        agent_version: Union[str, int] | Omit = omit,
        current_node_id: Optional[str] | Omit = omit,
        current_state: Optional[str] | Omit = omit,
        metadata: object | Omit = omit,
        retell_llm_dynamic_variables: Dict[str, str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CreateWebCallResponse:
        """
        Create a new web call and return browser connection details.

        Args:
          agent_id: Unique id of the voice agent used for the call. A payment agent starts an
              isolated PCI test call that ends when payment completes.

          agent_override: For this particular call, override agent configuration with these settings. This
              allows you to customize agent behavior for individual calls without modifying
              the base agent.

          agent_version: The version of the agent to use for the call.

          current_node_id: Start the call at this conversation flow node (stage). Must be a valid node id
              in the agent's conversation flow. Only applicable when the agent uses
              conversation flow as the response engine. For a payment agent, the node belongs
              to its own conversation flow. Ignored for retell-llm agents.

          current_state: Start the conversation in this state (stage). Must be a valid state name in the
              agent's Retell LLM. Only applicable when the agent uses Retell LLM with states.
              Ignored for conversation-flow agents.

          metadata: An arbitrary object for storage purpose only. You can put anything here like
              your internal customer id associated with the call. Not used for processing. You
              can later get this field from the call object.

          retell_llm_dynamic_variables: Add optional dynamic variables in key value pairs of string that injects into
              your Response Engine prompt and tool description. Only applicable for Response
              Engine.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v3/create-web-call",
            body=await async_maybe_transform(
                {
                    "agent_id": agent_id,
                    "agent_override": agent_override,
                    "agent_version": agent_version,
                    "current_node_id": current_node_id,
                    "current_state": current_state,
                    "metadata": metadata,
                    "retell_llm_dynamic_variables": retell_llm_dynamic_variables,
                },
                call_create_web_call_params.CallCreateWebCallParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CreateWebCallResponse,
        )

    async def listen_live(
        self,
        call_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CallListenLiveResponse:
        """
        Mint a subscribe-only access token for an in-progress call so a client can
        listen to live audio. The returned token grants join + subscribe on the call's
        existing audio room; it cannot publish. The call must be in ONGOING status.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return await self._post(
            path_template("/v2/listen-live-call/{call_id}", call_id=call_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CallListenLiveResponse,
        )

    async def register_phone_call(
        self,
        *,
        agent_id: str,
        agent_override: call_register_phone_call_params.AgentOverride | Omit = omit,
        agent_version: Union[str, int] | Omit = omit,
        direction: Literal["inbound", "outbound"] | Omit = omit,
        from_number: str | Omit = omit,
        metadata: object | Omit = omit,
        retell_llm_dynamic_variables: Dict[str, str] | Omit = omit,
        to_number: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> PhoneCallResponse:
        """
        Register a phone call for custom telephony, where your own telephony system
        connects the call to Retell; it returns the `call_id` for that connection. To
        place a call from a number bought or imported in Retell, use create-phone-call
        instead.

        Args:
          agent_id: The agent to use for the call.

          agent_override: For this particular call, override agent configuration with these settings. This
              allows you to customize agent behavior for individual calls without modifying
              the base agent.

          agent_version: The version of the agent to use for the call.

          direction: Direction of the phone call. Stored for tracking purpose.

          from_number: The number you own in E.164 format. Stored for tracking purpose.

          metadata: An arbitrary object for storage purpose only. You can put anything here like
              your internal customer id associated with the call. Not used for processing. You
              can later get this field from the call object.

          retell_llm_dynamic_variables: Add optional dynamic variables in key value pairs of string that injects into
              your Response Engine prompt and tool description. Only applicable for Response
              Engine.

          to_number: The number you want to call, in E.164 format. Stored for tracking purpose.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v2/register-phone-call",
            body=await async_maybe_transform(
                {
                    "agent_id": agent_id,
                    "agent_override": agent_override,
                    "agent_version": agent_version,
                    "direction": direction,
                    "from_number": from_number,
                    "metadata": metadata,
                    "retell_llm_dynamic_variables": retell_llm_dynamic_variables,
                    "to_number": to_number,
                },
                call_register_phone_call_params.CallRegisterPhoneCallParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=PhoneCallResponse,
        )

    async def rerun_analysis(
        self,
        call_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CallResponse:
        """Rerun post-call analysis for a specific call.

        This operation incurs charges.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return cast(
            CallResponse,
            await self._put(
                path_template("/rerun-call-analysis/{call_id}", call_id=call_id),
                options=make_request_options(
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    max_retries=max_retries,
                ),
                cast_to=cast(Any, CallResponse),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    async def stop(
        self,
        call_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> None:
        """
        Stop an ongoing call.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            path_template("/v2/stop-call/{call_id}", call_id=call_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=NoneType,
        )

    async def take_over_live(
        self,
        call_id: str,
        *,
        participant_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CallTakeOverLiveResponse:
        """Take over an in-progress call from the AI agent.

        The agent stops responding and
        the specified live-listen participant is allowed to speak directly to the
        caller. The call must be in ONGOING status. Calls cannot be taken over while a
        PCI session is active.

        Args:
          participant_id: The id of the live-listen participant to upgrade, obtained when joining via
              /v2/listen-live-call.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return await self._post(
            path_template("/v2/take-over-live-call/{call_id}", call_id=call_id),
            body=await async_maybe_transform(
                {"participant_id": participant_id}, call_take_over_live_params.CallTakeOverLiveParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CallTakeOverLiveResponse,
        )

    async def update_live(
        self,
        call_id: str,
        *,
        call_control: call_update_live_params.CallControl | Omit = omit,
        fields_to_override: call_update_live_params.FieldsToOverride | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> CallUpdateLiveResponse:
        """Update an ongoing call at runtime.

        Supports overriding dynamic variables,
        metadata, and the data storage setting on the running call, and controlling the
        live agent (inject context, trigger a response). These overrides take effect
        immediately on the live call; metadata and data storage setting changes are also
        persisted to the call record. To update a call that is no longer ongoing, use
        /v2/update-call/{call_id}.

        Args:
          call_control: Live agent control. At least one of `additional_context` or `trigger_response`
              should be supplied; an empty object is a no-op.

          fields_to_override: Call fields to override on the running call. Each field is applied to the live
              call immediately; omitted fields are left unchanged.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not call_id:
            raise ValueError(f"Expected a non-empty value for `call_id` but received {call_id!r}")
        return await self._patch(
            path_template("/v2/update-live-call/{call_id}", call_id=call_id),
            body=await async_maybe_transform(
                {
                    "call_control": call_control,
                    "fields_to_override": fields_to_override,
                },
                call_update_live_params.CallUpdateLiveParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=CallUpdateLiveResponse,
        )


class CallResourceWithRawResponse:
    def __init__(self, call: CallResource) -> None:
        self._call = call

        self.retrieve = to_raw_response_wrapper(
            call.retrieve,
        )
        self.update = to_raw_response_wrapper(
            call.update,
        )
        self.list = to_raw_response_wrapper(
            call.list,
        )
        self.delete = to_raw_response_wrapper(
            call.delete,
        )
        self.create_phone_call = to_raw_response_wrapper(
            call.create_phone_call,
        )
        self.create_web_call = to_raw_response_wrapper(
            call.create_web_call,
        )
        self.listen_live = to_raw_response_wrapper(
            call.listen_live,
        )
        self.register_phone_call = to_raw_response_wrapper(
            call.register_phone_call,
        )
        self.rerun_analysis = to_raw_response_wrapper(
            call.rerun_analysis,
        )
        self.stop = to_raw_response_wrapper(
            call.stop,
        )
        self.take_over_live = to_raw_response_wrapper(
            call.take_over_live,
        )
        self.update_live = to_raw_response_wrapper(
            call.update_live,
        )


class AsyncCallResourceWithRawResponse:
    def __init__(self, call: AsyncCallResource) -> None:
        self._call = call

        self.retrieve = async_to_raw_response_wrapper(
            call.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            call.update,
        )
        self.list = async_to_raw_response_wrapper(
            call.list,
        )
        self.delete = async_to_raw_response_wrapper(
            call.delete,
        )
        self.create_phone_call = async_to_raw_response_wrapper(
            call.create_phone_call,
        )
        self.create_web_call = async_to_raw_response_wrapper(
            call.create_web_call,
        )
        self.listen_live = async_to_raw_response_wrapper(
            call.listen_live,
        )
        self.register_phone_call = async_to_raw_response_wrapper(
            call.register_phone_call,
        )
        self.rerun_analysis = async_to_raw_response_wrapper(
            call.rerun_analysis,
        )
        self.stop = async_to_raw_response_wrapper(
            call.stop,
        )
        self.take_over_live = async_to_raw_response_wrapper(
            call.take_over_live,
        )
        self.update_live = async_to_raw_response_wrapper(
            call.update_live,
        )


class CallResourceWithStreamingResponse:
    def __init__(self, call: CallResource) -> None:
        self._call = call

        self.retrieve = to_streamed_response_wrapper(
            call.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            call.update,
        )
        self.list = to_streamed_response_wrapper(
            call.list,
        )
        self.delete = to_streamed_response_wrapper(
            call.delete,
        )
        self.create_phone_call = to_streamed_response_wrapper(
            call.create_phone_call,
        )
        self.create_web_call = to_streamed_response_wrapper(
            call.create_web_call,
        )
        self.listen_live = to_streamed_response_wrapper(
            call.listen_live,
        )
        self.register_phone_call = to_streamed_response_wrapper(
            call.register_phone_call,
        )
        self.rerun_analysis = to_streamed_response_wrapper(
            call.rerun_analysis,
        )
        self.stop = to_streamed_response_wrapper(
            call.stop,
        )
        self.take_over_live = to_streamed_response_wrapper(
            call.take_over_live,
        )
        self.update_live = to_streamed_response_wrapper(
            call.update_live,
        )


class AsyncCallResourceWithStreamingResponse:
    def __init__(self, call: AsyncCallResource) -> None:
        self._call = call

        self.retrieve = async_to_streamed_response_wrapper(
            call.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            call.update,
        )
        self.list = async_to_streamed_response_wrapper(
            call.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            call.delete,
        )
        self.create_phone_call = async_to_streamed_response_wrapper(
            call.create_phone_call,
        )
        self.create_web_call = async_to_streamed_response_wrapper(
            call.create_web_call,
        )
        self.listen_live = async_to_streamed_response_wrapper(
            call.listen_live,
        )
        self.register_phone_call = async_to_streamed_response_wrapper(
            call.register_phone_call,
        )
        self.rerun_analysis = async_to_streamed_response_wrapper(
            call.rerun_analysis,
        )
        self.stop = async_to_streamed_response_wrapper(
            call.stop,
        )
        self.take_over_live = async_to_streamed_response_wrapper(
            call.take_over_live,
        )
        self.update_live = async_to_streamed_response_wrapper(
            call.update_live,
        )
