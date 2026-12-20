# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Optional
from typing_extensions import Literal, overload

import httpx

from ..types import (
    chat_list_params,
    chat_create_params,
    chat_update_params,
    chat_record_message_params,
    chat_create_sms_chat_params,
    chat_create_chat_completion_params,
)
from .._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from .._utils import is_given, path_template, required_args, maybe_transform, async_maybe_transform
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
from ..types.chat_response import ChatResponse
from ..types.chat_list_response import ChatListResponse
from ..types.chat_record_message_response import ChatRecordMessageResponse
from ..types.chat_create_chat_completion_response import ChatCreateChatCompletionResponse

__all__ = ["ChatResource", "AsyncChatResource"]


class ChatResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ChatResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#accessing-raw-response-data-eg-headers
        """
        return ChatResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ChatResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#with_streaming_response
        """
        return ChatResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        agent_id: str,
        agent_override: chat_create_params.AgentOverride | Omit = omit,
        agent_version: Union[str, int] | Omit = omit,
        metadata: object | Omit = omit,
        retell_llm_dynamic_variables: Dict[str, str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatResponse:
        """Create a chat session with a chat agent, for a text chat in your own app.

        Send
        each user message with create-chat-completion, which returns the agent's reply,
        and end the chat with end-chat. For SMS use create-sms-chat.

        Args:
          agent_id: The chat agent to use for the chat.

          agent_override: Override settings for this chat session. Supplied overrides are saved when the
              chat is created and do not modify the saved agent or response engine. Swapped
              agents use their own settings.

          agent_version: The version of the chat agent to use for the chat. If not provided, will default
              to latest version.

          metadata: An arbitrary object for storage purpose only. You can put anything here like
              your internal customer id associated with the chat. Not used for processing. You
              can later get this field from the chat object.

          retell_llm_dynamic_variables: Add optional dynamic variables in key value pairs of string that injects into
              your Response Engine prompt and tool description. Only applicable for Response
              Engine.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/create-chat",
            body=maybe_transform(
                {
                    "agent_id": agent_id,
                    "agent_override": agent_override,
                    "agent_version": agent_version,
                    "metadata": metadata,
                    "retell_llm_dynamic_variables": retell_llm_dynamic_variables,
                },
                chat_create_params.ChatCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=ChatResponse,
        )

    def retrieve(
        self,
        chat_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatResponse:
        """
        Retrieve details of a specific chat

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not chat_id:
            raise ValueError(f"Expected a non-empty value for `chat_id` but received {chat_id!r}")
        return self._get(
            path_template("/get-chat/{chat_id}", chat_id=chat_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=ChatResponse,
        )

    def update(
        self,
        chat_id: str,
        *,
        custom_attributes: Dict[str, Union[str, float, bool]] | Omit = omit,
        data_storage_setting: Literal["everything", "basic_attributes_only"] | Omit = omit,
        metadata: object | Omit = omit,
        override_dynamic_variables: Optional[Dict[str, str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatResponse:
        """
        Update metadata and sensitive data storage settings for an existing chat.

        Args:
          custom_attributes: Custom attributes for the chat, as key-value pairs. Each attribute must first be
              defined for your organization in the Retell dashboard (Chat History → Actions →
              Custom attributes) before it can be set here. The object key must match the id
              of an existing organization-level custom attribute; keys that do not match a
              defined attribute are ignored and will not be saved. Values must be a string,
              number, or boolean.

          data_storage_setting: Data storage setting for this chat. Overrides the agent's default setting.
              "everything" stores all data, "basic_attributes_only" stores only metadata.
              Cannot be downgraded from more restrictive to less restrictive settings.

          metadata: An arbitrary object for storage purpose only. You can put anything here like
              your internal customer id associated with the chat. Not used for processing. You
              can later get this field from the chat object. Size limited to 50kB max.

          override_dynamic_variables: Override dynamic variables represented as key-value pairs of strings. Setting
              this will override or add the dynamic variables set in the agent during the
              call. Only need to set the delta where you want to override, no need to set the
              entire dynamic variables object. Setting this to null will remove any existing
              override.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not chat_id:
            raise ValueError(f"Expected a non-empty value for `chat_id` but received {chat_id!r}")
        return self._patch(
            path_template("/update-chat/{chat_id}", chat_id=chat_id),
            body=maybe_transform(
                {
                    "custom_attributes": custom_attributes,
                    "data_storage_setting": data_storage_setting,
                    "metadata": metadata,
                    "override_dynamic_variables": override_dynamic_variables,
                },
                chat_update_params.ChatUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=ChatResponse,
        )

    def list(
        self,
        *,
        filter_criteria: chat_list_params.FilterCriteria | Omit = omit,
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
    ) -> ChatListResponse:
        """
        List chats with unified cursor pagination response.

        Args:
          filter_criteria: Filter criteria for chats to retrieve.

          include_total: Whether to include `total` (count of all chats matching `filter_criteria`,
              ignoring `limit`/`skip`/`pagination_key`) in the response. Defaults to false.
              Each enabled request triggers an additional aggregate query, so opt in only when
              the total is needed.

          limit: Maximum number of chats to return.

          pagination_key: Opaque pagination cursor from a previous response.

          skip: Number of records to skip for pagination.

          sort_order: Sort chats by `start_timestamp` in ascending or descending order.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not is_given(timeout) and self._client.timeout == DEFAULT_TIMEOUT:
            timeout = 300
        return self._post(
            "/v3/list-chats",
            body=maybe_transform(
                {
                    "filter_criteria": filter_criteria,
                    "include_total": include_total,
                    "limit": limit,
                    "pagination_key": pagination_key,
                    "skip": skip,
                    "sort_order": sort_order,
                },
                chat_list_params.ChatListParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=ChatListResponse,
        )

    def delete(
        self,
        chat_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> None:
        """Delete an existing chat and its messages.

        An ongoing chat cannot be deleted; end
        it first with end-chat.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not chat_id:
            raise ValueError(f"Expected a non-empty value for `chat_id` but received {chat_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/delete-chat/{chat_id}", chat_id=chat_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=NoneType,
        )

    def create_chat_completion(
        self,
        *,
        chat_id: str,
        content: str,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatCreateChatCompletionResponse:
        """
        Send a user message to an ongoing chat started by create-chat and get the
        agent's reply. Fails once the chat has ended. To test an agent without a chat,
        use agent-playground-completion.

        Args:
          chat_id: Unique id of the chat to create completion.

          content: User message to generate agent chat completion. The message is stored before the
              agent replies. An empty string stores no message and only has the agent take its
              turn.

          idempotency_key: Identifies this user message for 24 hours, so that a request retried with the
              same key does not store the message a second time. Without it, every request
              stores a new message.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not is_given(timeout) and self._client.timeout == DEFAULT_TIMEOUT:
            timeout = 300
        return self._post(
            "/create-chat-completion",
            body=maybe_transform(
                {
                    "chat_id": chat_id,
                    "content": content,
                    "idempotency_key": idempotency_key,
                },
                chat_create_chat_completion_params.ChatCreateChatCompletionParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=ChatCreateChatCompletionResponse,
        )

    def create_sms_chat(
        self,
        *,
        from_number: str,
        to_number: str,
        honor_internal_dnc: bool | Omit = omit,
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
    ) -> ChatResponse:
        """Start an outbound SMS chat conversation with a phone number.

        The agent is
        `override_agent_id`, or else the `from_number`'s outbound SMS agent, and must be
        a chat agent (create-chat-agent); with neither, the request fails. The initial
        SMS message will be automatically generated and sent based on the agent's
        configuration.

        Args:
          from_number: The phone number to send SMS from in E.164 format. Must be a number purchased
              from Retell or imported to Retell with SMS capability.

          to_number: The phone number to send SMS to in E.164 format

          honor_internal_dnc: If true, the chat is rejected with a 400 error when the contact for to_number is
              marked do_not_call. The check is skipped when the organization has opted out of
              contacts. If omitted, the default value is false.

          metadata: An arbitrary object for storage purpose only. You can put anything here like
              your internal customer id associated with the chat. Not used for processing. You
              can later get this field from the chat object.

          override_agent_id: For this particular chat, override the agent used with this agent id. This does
              not bind the agent to this number, this is for one time override.

          override_agent_version: For this particular chat, override the agent version used with this version.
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
        return self._post(
            "/create-sms-chat",
            body=maybe_transform(
                {
                    "from_number": from_number,
                    "to_number": to_number,
                    "honor_internal_dnc": honor_internal_dnc,
                    "metadata": metadata,
                    "override_agent_id": override_agent_id,
                    "override_agent_version": override_agent_version,
                    "retell_llm_dynamic_variables": retell_llm_dynamic_variables,
                },
                chat_create_sms_chat_params.ChatCreateSMSChatParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=ChatResponse,
        )

    def end(
        self,
        chat_id: str,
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
        End an ongoing chat

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not chat_id:
            raise ValueError(f"Expected a non-empty value for `chat_id` but received {chat_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._patch(
            path_template("/end-chat/{chat_id}", chat_id=chat_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=NoneType,
        )

    @overload
    def record_message(
        self,
        chat_id: str,
        *,
        idempotency_key: str,
        message: str,
        role: Literal["user"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatRecordMessageResponse:
        """Record a user or human transfer-target message in an ongoing escalated chat.

        SMS
        chats accept only transfer_target and send SMS before recording. API chats only
        record; delivery is the customer's responsibility. Idempotency keys are scoped
        to the chat. A key is remembered for 24 hours after its message is recorded.
        Concurrent requests for the same chat wait for one another. Reusing a key after
        success returns 200 with the original message_id and created_timestamp, without
        sending again. No duplicate-key error is raised. A request that fails before its
        message is recorded can be retried with the same key. Each execution makes one
        SMS send attempt. If delivery is uncertain or processing fails after sending, a
        retried request can send the SMS again and cause duplicates.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def record_message(
        self,
        chat_id: str,
        *,
        idempotency_key: str,
        message: str,
        role: Literal["transfer_target"],
        metadata: chat_record_message_params.Variant1Metadata | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatRecordMessageResponse:
        """Record a user or human transfer-target message in an ongoing escalated chat.

        SMS
        chats accept only transfer_target and send SMS before recording. API chats only
        record; delivery is the customer's responsibility. Idempotency keys are scoped
        to the chat. A key is remembered for 24 hours after its message is recorded.
        Concurrent requests for the same chat wait for one another. Reusing a key after
        success returns 200 with the original message_id and created_timestamp, without
        sending again. No duplicate-key error is raised. A request that fails before its
        message is recorded can be retried with the same key. Each execution makes one
        SMS send attempt. If delivery is uncertain or processing fails after sending, a
        retried request can send the SMS again and cause duplicates.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(["idempotency_key", "message", "role"])
    def record_message(
        self,
        chat_id: str,
        *,
        idempotency_key: str,
        message: str,
        role: Literal["user"] | Literal["transfer_target"],
        metadata: chat_record_message_params.Variant1Metadata | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatRecordMessageResponse:
        if not chat_id:
            raise ValueError(f"Expected a non-empty value for `chat_id` but received {chat_id!r}")
        return self._post(
            path_template("/record-chat-message/{chat_id}", chat_id=chat_id),
            body=maybe_transform(
                {
                    "idempotency_key": idempotency_key,
                    "message": message,
                    "role": role,
                    "metadata": metadata,
                },
                chat_record_message_params.ChatRecordMessageParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=ChatRecordMessageResponse,
        )

    def rerun_analysis(
        self,
        chat_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatResponse:
        """Rerun post-chat analysis for a specific chat.

        This operation incurs charges.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not chat_id:
            raise ValueError(f"Expected a non-empty value for `chat_id` but received {chat_id!r}")
        return self._put(
            path_template("/rerun-chat-analysis/{chat_id}", chat_id=chat_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=ChatResponse,
        )


class AsyncChatResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncChatResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncChatResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncChatResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#with_streaming_response
        """
        return AsyncChatResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        agent_id: str,
        agent_override: chat_create_params.AgentOverride | Omit = omit,
        agent_version: Union[str, int] | Omit = omit,
        metadata: object | Omit = omit,
        retell_llm_dynamic_variables: Dict[str, str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatResponse:
        """Create a chat session with a chat agent, for a text chat in your own app.

        Send
        each user message with create-chat-completion, which returns the agent's reply,
        and end the chat with end-chat. For SMS use create-sms-chat.

        Args:
          agent_id: The chat agent to use for the chat.

          agent_override: Override settings for this chat session. Supplied overrides are saved when the
              chat is created and do not modify the saved agent or response engine. Swapped
              agents use their own settings.

          agent_version: The version of the chat agent to use for the chat. If not provided, will default
              to latest version.

          metadata: An arbitrary object for storage purpose only. You can put anything here like
              your internal customer id associated with the chat. Not used for processing. You
              can later get this field from the chat object.

          retell_llm_dynamic_variables: Add optional dynamic variables in key value pairs of string that injects into
              your Response Engine prompt and tool description. Only applicable for Response
              Engine.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/create-chat",
            body=await async_maybe_transform(
                {
                    "agent_id": agent_id,
                    "agent_override": agent_override,
                    "agent_version": agent_version,
                    "metadata": metadata,
                    "retell_llm_dynamic_variables": retell_llm_dynamic_variables,
                },
                chat_create_params.ChatCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=ChatResponse,
        )

    async def retrieve(
        self,
        chat_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatResponse:
        """
        Retrieve details of a specific chat

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not chat_id:
            raise ValueError(f"Expected a non-empty value for `chat_id` but received {chat_id!r}")
        return await self._get(
            path_template("/get-chat/{chat_id}", chat_id=chat_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=ChatResponse,
        )

    async def update(
        self,
        chat_id: str,
        *,
        custom_attributes: Dict[str, Union[str, float, bool]] | Omit = omit,
        data_storage_setting: Literal["everything", "basic_attributes_only"] | Omit = omit,
        metadata: object | Omit = omit,
        override_dynamic_variables: Optional[Dict[str, str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatResponse:
        """
        Update metadata and sensitive data storage settings for an existing chat.

        Args:
          custom_attributes: Custom attributes for the chat, as key-value pairs. Each attribute must first be
              defined for your organization in the Retell dashboard (Chat History → Actions →
              Custom attributes) before it can be set here. The object key must match the id
              of an existing organization-level custom attribute; keys that do not match a
              defined attribute are ignored and will not be saved. Values must be a string,
              number, or boolean.

          data_storage_setting: Data storage setting for this chat. Overrides the agent's default setting.
              "everything" stores all data, "basic_attributes_only" stores only metadata.
              Cannot be downgraded from more restrictive to less restrictive settings.

          metadata: An arbitrary object for storage purpose only. You can put anything here like
              your internal customer id associated with the chat. Not used for processing. You
              can later get this field from the chat object. Size limited to 50kB max.

          override_dynamic_variables: Override dynamic variables represented as key-value pairs of strings. Setting
              this will override or add the dynamic variables set in the agent during the
              call. Only need to set the delta where you want to override, no need to set the
              entire dynamic variables object. Setting this to null will remove any existing
              override.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not chat_id:
            raise ValueError(f"Expected a non-empty value for `chat_id` but received {chat_id!r}")
        return await self._patch(
            path_template("/update-chat/{chat_id}", chat_id=chat_id),
            body=await async_maybe_transform(
                {
                    "custom_attributes": custom_attributes,
                    "data_storage_setting": data_storage_setting,
                    "metadata": metadata,
                    "override_dynamic_variables": override_dynamic_variables,
                },
                chat_update_params.ChatUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=ChatResponse,
        )

    async def list(
        self,
        *,
        filter_criteria: chat_list_params.FilterCriteria | Omit = omit,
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
    ) -> ChatListResponse:
        """
        List chats with unified cursor pagination response.

        Args:
          filter_criteria: Filter criteria for chats to retrieve.

          include_total: Whether to include `total` (count of all chats matching `filter_criteria`,
              ignoring `limit`/`skip`/`pagination_key`) in the response. Defaults to false.
              Each enabled request triggers an additional aggregate query, so opt in only when
              the total is needed.

          limit: Maximum number of chats to return.

          pagination_key: Opaque pagination cursor from a previous response.

          skip: Number of records to skip for pagination.

          sort_order: Sort chats by `start_timestamp` in ascending or descending order.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not is_given(timeout) and self._client.timeout == DEFAULT_TIMEOUT:
            timeout = 300
        return await self._post(
            "/v3/list-chats",
            body=await async_maybe_transform(
                {
                    "filter_criteria": filter_criteria,
                    "include_total": include_total,
                    "limit": limit,
                    "pagination_key": pagination_key,
                    "skip": skip,
                    "sort_order": sort_order,
                },
                chat_list_params.ChatListParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=ChatListResponse,
        )

    async def delete(
        self,
        chat_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> None:
        """Delete an existing chat and its messages.

        An ongoing chat cannot be deleted; end
        it first with end-chat.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not chat_id:
            raise ValueError(f"Expected a non-empty value for `chat_id` but received {chat_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/delete-chat/{chat_id}", chat_id=chat_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=NoneType,
        )

    async def create_chat_completion(
        self,
        *,
        chat_id: str,
        content: str,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatCreateChatCompletionResponse:
        """
        Send a user message to an ongoing chat started by create-chat and get the
        agent's reply. Fails once the chat has ended. To test an agent without a chat,
        use agent-playground-completion.

        Args:
          chat_id: Unique id of the chat to create completion.

          content: User message to generate agent chat completion. The message is stored before the
              agent replies. An empty string stores no message and only has the agent take its
              turn.

          idempotency_key: Identifies this user message for 24 hours, so that a request retried with the
              same key does not store the message a second time. Without it, every request
              stores a new message.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not is_given(timeout) and self._client.timeout == DEFAULT_TIMEOUT:
            timeout = 300
        return await self._post(
            "/create-chat-completion",
            body=await async_maybe_transform(
                {
                    "chat_id": chat_id,
                    "content": content,
                    "idempotency_key": idempotency_key,
                },
                chat_create_chat_completion_params.ChatCreateChatCompletionParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=ChatCreateChatCompletionResponse,
        )

    async def create_sms_chat(
        self,
        *,
        from_number: str,
        to_number: str,
        honor_internal_dnc: bool | Omit = omit,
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
    ) -> ChatResponse:
        """Start an outbound SMS chat conversation with a phone number.

        The agent is
        `override_agent_id`, or else the `from_number`'s outbound SMS agent, and must be
        a chat agent (create-chat-agent); with neither, the request fails. The initial
        SMS message will be automatically generated and sent based on the agent's
        configuration.

        Args:
          from_number: The phone number to send SMS from in E.164 format. Must be a number purchased
              from Retell or imported to Retell with SMS capability.

          to_number: The phone number to send SMS to in E.164 format

          honor_internal_dnc: If true, the chat is rejected with a 400 error when the contact for to_number is
              marked do_not_call. The check is skipped when the organization has opted out of
              contacts. If omitted, the default value is false.

          metadata: An arbitrary object for storage purpose only. You can put anything here like
              your internal customer id associated with the chat. Not used for processing. You
              can later get this field from the chat object.

          override_agent_id: For this particular chat, override the agent used with this agent id. This does
              not bind the agent to this number, this is for one time override.

          override_agent_version: For this particular chat, override the agent version used with this version.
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
        return await self._post(
            "/create-sms-chat",
            body=await async_maybe_transform(
                {
                    "from_number": from_number,
                    "to_number": to_number,
                    "honor_internal_dnc": honor_internal_dnc,
                    "metadata": metadata,
                    "override_agent_id": override_agent_id,
                    "override_agent_version": override_agent_version,
                    "retell_llm_dynamic_variables": retell_llm_dynamic_variables,
                },
                chat_create_sms_chat_params.ChatCreateSMSChatParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=ChatResponse,
        )

    async def end(
        self,
        chat_id: str,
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
        End an ongoing chat

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not chat_id:
            raise ValueError(f"Expected a non-empty value for `chat_id` but received {chat_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._patch(
            path_template("/end-chat/{chat_id}", chat_id=chat_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=NoneType,
        )

    @overload
    async def record_message(
        self,
        chat_id: str,
        *,
        idempotency_key: str,
        message: str,
        role: Literal["user"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatRecordMessageResponse:
        """Record a user or human transfer-target message in an ongoing escalated chat.

        SMS
        chats accept only transfer_target and send SMS before recording. API chats only
        record; delivery is the customer's responsibility. Idempotency keys are scoped
        to the chat. A key is remembered for 24 hours after its message is recorded.
        Concurrent requests for the same chat wait for one another. Reusing a key after
        success returns 200 with the original message_id and created_timestamp, without
        sending again. No duplicate-key error is raised. A request that fails before its
        message is recorded can be retried with the same key. Each execution makes one
        SMS send attempt. If delivery is uncertain or processing fails after sending, a
        retried request can send the SMS again and cause duplicates.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def record_message(
        self,
        chat_id: str,
        *,
        idempotency_key: str,
        message: str,
        role: Literal["transfer_target"],
        metadata: chat_record_message_params.Variant1Metadata | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatRecordMessageResponse:
        """Record a user or human transfer-target message in an ongoing escalated chat.

        SMS
        chats accept only transfer_target and send SMS before recording. API chats only
        record; delivery is the customer's responsibility. Idempotency keys are scoped
        to the chat. A key is remembered for 24 hours after its message is recorded.
        Concurrent requests for the same chat wait for one another. Reusing a key after
        success returns 200 with the original message_id and created_timestamp, without
        sending again. No duplicate-key error is raised. A request that fails before its
        message is recorded can be retried with the same key. Each execution makes one
        SMS send attempt. If delivery is uncertain or processing fails after sending, a
        retried request can send the SMS again and cause duplicates.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(["idempotency_key", "message", "role"])
    async def record_message(
        self,
        chat_id: str,
        *,
        idempotency_key: str,
        message: str,
        role: Literal["user"] | Literal["transfer_target"],
        metadata: chat_record_message_params.Variant1Metadata | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatRecordMessageResponse:
        if not chat_id:
            raise ValueError(f"Expected a non-empty value for `chat_id` but received {chat_id!r}")
        return await self._post(
            path_template("/record-chat-message/{chat_id}", chat_id=chat_id),
            body=await async_maybe_transform(
                {
                    "idempotency_key": idempotency_key,
                    "message": message,
                    "role": role,
                    "metadata": metadata,
                },
                chat_record_message_params.ChatRecordMessageParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=ChatRecordMessageResponse,
        )

    async def rerun_analysis(
        self,
        chat_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatResponse:
        """Rerun post-chat analysis for a specific chat.

        This operation incurs charges.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not chat_id:
            raise ValueError(f"Expected a non-empty value for `chat_id` but received {chat_id!r}")
        return await self._put(
            path_template("/rerun-chat-analysis/{chat_id}", chat_id=chat_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=ChatResponse,
        )


class ChatResourceWithRawResponse:
    def __init__(self, chat: ChatResource) -> None:
        self._chat = chat

        self.create = to_raw_response_wrapper(
            chat.create,
        )
        self.retrieve = to_raw_response_wrapper(
            chat.retrieve,
        )
        self.update = to_raw_response_wrapper(
            chat.update,
        )
        self.list = to_raw_response_wrapper(
            chat.list,
        )
        self.delete = to_raw_response_wrapper(
            chat.delete,
        )
        self.create_chat_completion = to_raw_response_wrapper(
            chat.create_chat_completion,
        )
        self.create_sms_chat = to_raw_response_wrapper(
            chat.create_sms_chat,
        )
        self.end = to_raw_response_wrapper(
            chat.end,
        )
        self.record_message = to_raw_response_wrapper(
            chat.record_message,
        )
        self.rerun_analysis = to_raw_response_wrapper(
            chat.rerun_analysis,
        )


class AsyncChatResourceWithRawResponse:
    def __init__(self, chat: AsyncChatResource) -> None:
        self._chat = chat

        self.create = async_to_raw_response_wrapper(
            chat.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            chat.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            chat.update,
        )
        self.list = async_to_raw_response_wrapper(
            chat.list,
        )
        self.delete = async_to_raw_response_wrapper(
            chat.delete,
        )
        self.create_chat_completion = async_to_raw_response_wrapper(
            chat.create_chat_completion,
        )
        self.create_sms_chat = async_to_raw_response_wrapper(
            chat.create_sms_chat,
        )
        self.end = async_to_raw_response_wrapper(
            chat.end,
        )
        self.record_message = async_to_raw_response_wrapper(
            chat.record_message,
        )
        self.rerun_analysis = async_to_raw_response_wrapper(
            chat.rerun_analysis,
        )


class ChatResourceWithStreamingResponse:
    def __init__(self, chat: ChatResource) -> None:
        self._chat = chat

        self.create = to_streamed_response_wrapper(
            chat.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            chat.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            chat.update,
        )
        self.list = to_streamed_response_wrapper(
            chat.list,
        )
        self.delete = to_streamed_response_wrapper(
            chat.delete,
        )
        self.create_chat_completion = to_streamed_response_wrapper(
            chat.create_chat_completion,
        )
        self.create_sms_chat = to_streamed_response_wrapper(
            chat.create_sms_chat,
        )
        self.end = to_streamed_response_wrapper(
            chat.end,
        )
        self.record_message = to_streamed_response_wrapper(
            chat.record_message,
        )
        self.rerun_analysis = to_streamed_response_wrapper(
            chat.rerun_analysis,
        )


class AsyncChatResourceWithStreamingResponse:
    def __init__(self, chat: AsyncChatResource) -> None:
        self._chat = chat

        self.create = async_to_streamed_response_wrapper(
            chat.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            chat.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            chat.update,
        )
        self.list = async_to_streamed_response_wrapper(
            chat.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            chat.delete,
        )
        self.create_chat_completion = async_to_streamed_response_wrapper(
            chat.create_chat_completion,
        )
        self.create_sms_chat = async_to_streamed_response_wrapper(
            chat.create_sms_chat,
        )
        self.end = async_to_streamed_response_wrapper(
            chat.end,
        )
        self.record_message = async_to_streamed_response_wrapper(
            chat.record_message,
        )
        self.rerun_analysis = async_to_streamed_response_wrapper(
            chat.rerun_analysis,
        )
