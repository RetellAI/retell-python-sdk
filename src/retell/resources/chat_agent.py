# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Any, List, Union, Iterable, Optional, cast
from typing_extensions import Literal

import httpx

from ..types import (
    chat_agent_list_params,
    chat_agent_create_params,
    chat_agent_update_params,
    chat_agent_publish_params,
    chat_agent_retrieve_params,
    chat_agent_create_version_params,
    chat_agent_delete_version_params,
)
from .._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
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
from ..types.chat_agent_response import ChatAgentResponse
from ..types.chat_agent_list_response import ChatAgentListResponse
from ..types.chat_agent_create_version_response import ChatAgentCreateVersionResponse

__all__ = ["ChatAgentResource", "AsyncChatAgentResource"]


class ChatAgentResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ChatAgentResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#accessing-raw-response-data-eg-headers
        """
        return ChatAgentResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ChatAgentResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#with_streaming_response
        """
        return ChatAgentResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        response_engine: chat_agent_create_params.ResponseEngine,
        agent_name: Optional[str] | Omit = omit,
        auto_close_message: Optional[str] | Omit = omit,
        contact_memory_config: chat_agent_create_params.ContactMemoryConfig | Omit = omit,
        data_storage_retention_days: Optional[int] | Omit = omit,
        data_storage_setting: Optional[Literal["everything", "everything_except_pii", "basic_attributes_only"]]
        | Omit = omit,
        end_chat_after_silence_ms: Optional[int] | Omit = omit,
        guardrail_config: chat_agent_create_params.GuardrailConfig | Omit = omit,
        handbook_config: chat_agent_create_params.HandbookConfig | Omit = omit,
        language: Union[
            Literal[
                "en-US",
                "en-IN",
                "en-GB",
                "en-AU",
                "en-NZ",
                "de-DE",
                "es-ES",
                "es-419",
                "hi-IN",
                "fr-FR",
                "fr-CA",
                "ja-JP",
                "pt-PT",
                "pt-BR",
                "zh-CN",
                "ru-RU",
                "it-IT",
                "ko-KR",
                "nl-NL",
                "nl-BE",
                "pl-PL",
                "tr-TR",
                "vi-VN",
                "ro-RO",
                "bg-BG",
                "ca-ES",
                "th-TH",
                "da-DK",
                "fi-FI",
                "el-GR",
                "hu-HU",
                "id-ID",
                "no-NO",
                "sk-SK",
                "sv-SE",
                "lt-LT",
                "lv-LV",
                "cs-CZ",
                "ms-MY",
                "af-ZA",
                "ar-SA",
                "az-AZ",
                "bs-BA",
                "cy-GB",
                "fa-IR",
                "fil-PH",
                "gl-ES",
                "he-IL",
                "hr-HR",
                "hy-AM",
                "is-IS",
                "kk-KZ",
                "kn-IN",
                "mk-MK",
                "mr-IN",
                "ne-NP",
                "sl-SI",
                "sr-RS",
                "sw-KE",
                "ta-IN",
                "ur-IN",
                "yue-CN",
                "uk-UA",
            ],
            List[
                Literal[
                    "en-US",
                    "en-IN",
                    "en-GB",
                    "en-AU",
                    "en-NZ",
                    "de-DE",
                    "es-ES",
                    "es-419",
                    "hi-IN",
                    "fr-FR",
                    "fr-CA",
                    "ja-JP",
                    "pt-PT",
                    "pt-BR",
                    "zh-CN",
                    "ru-RU",
                    "it-IT",
                    "ko-KR",
                    "nl-NL",
                    "nl-BE",
                    "pl-PL",
                    "tr-TR",
                    "vi-VN",
                    "ro-RO",
                    "bg-BG",
                    "ca-ES",
                    "th-TH",
                    "da-DK",
                    "fi-FI",
                    "el-GR",
                    "hu-HU",
                    "id-ID",
                    "no-NO",
                    "sk-SK",
                    "sv-SE",
                    "lt-LT",
                    "lv-LV",
                    "cs-CZ",
                    "ms-MY",
                    "af-ZA",
                    "ar-SA",
                    "az-AZ",
                    "bs-BA",
                    "cy-GB",
                    "fa-IR",
                    "fil-PH",
                    "gl-ES",
                    "he-IL",
                    "hr-HR",
                    "hy-AM",
                    "is-IS",
                    "kk-KZ",
                    "kn-IN",
                    "mk-MK",
                    "mr-IN",
                    "ne-NP",
                    "sl-SI",
                    "sr-RS",
                    "sw-KE",
                    "ta-IN",
                    "ur-IN",
                    "yue-CN",
                    "uk-UA",
                ]
            ],
        ]
        | Omit = omit,
        opt_in_signed_url: bool | Omit = omit,
        pii_config: chat_agent_create_params.PiiConfig | Omit = omit,
        post_chat_analysis_data: Optional[Iterable[chat_agent_create_params.PostChatAnalysisData]] | Omit = omit,
        post_chat_analysis_model: Optional[
            Literal[
                "gpt-4.1",
                "gpt-4.1-mini",
                "gpt-5",
                "gpt-5-mini",
                "gpt-5-nano",
                "gpt-5.1",
                "gpt-5.2",
                "gpt-5.4",
                "gpt-5.4-mini",
                "gpt-5.4-nano",
                "gpt-5.5",
                "gpt-5.6-terra",
                "gpt-5.6-luna",
                "gpt-6.3-astra",
                "gpt-6.2-astra",
                "gpt-6.2-sol",
                "gpt-6-astra",
                "gpt-6-sol",
                "gpt-6.1-sol",
                "gpt-6.1-terra",
                "gpt-6-luna",
                "tell-1",
                "claude-4.6-sonnet",
                "claude-5-opus",
                "claude-5.5-opus",
                "claude-5-sonnet",
                "claude-5.6-sonnet",
                "claude-5.5-sonnet",
                "claude-5.5-haiku",
                "claude-4.5-haiku",
                "gemini-3.0-flash",
                "gemini-3.1-flash-lite",
                "gemini-3.5-flash",
                "gemini-3.5-flash-lite",
                "gemini-3.6-flash",
                "gemini-3.7-flash",
                "gemini-3.8-flash",
                "gemini-4-neon",
                "gemini-helium",
                "gemini-4-hydrogen",
                "gemini-4-carbon",
                "gemini-4-argon",
            ]
        ]
        | Omit = omit,
        post_session_tools: Optional[Iterable[chat_agent_create_params.PostSessionTool]] | Omit = omit,
        pre_session_tools: Optional[Iterable[chat_agent_create_params.PreSessionTool]] | Omit = omit,
        signed_url_expiration_ms: Optional[int] | Omit = omit,
        timezone: Optional[str] | Omit = omit,
        version_title: Optional[str] | Omit = omit,
        webhook_events: Optional[List[Literal["chat_started", "chat_ended", "chat_analyzed", "transcript_updated"]]]
        | Omit = omit,
        webhook_timeout_ms: int | Omit = omit,
        webhook_url: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatAgentResponse:
        """
        Create a chat agent, for create-chat and create-sms-chat; for phone or web calls
        use create-agent. Create its response engine first, usually a Retell LLM
        (create-retell-llm) or conversation flow (create-conversation-flow), and pass
        its id in `response_engine`. The prompt and the tools used during the
        conversation live on the response engine.

        Args:
          response_engine: The Response Engine to attach to the agent. It is used to generate responses for
              the agent. You need to create a Response Engine first before attaching it to an
              agent.

          agent_name: The name of the chat agent. Only used for your own reference.

          auto_close_message: Message to display when the chat is automatically closed.

          contact_memory_config: Contact memory settings for phone calls and SMS chats. Creating an agent
              defaults enable_update to false and enable_read to true. Updates only change the
              supplied flags; omitted flags stay unchanged and an empty object has no effect.
              Set a flag to false to disable it. The configuration cannot be cleared. Existing
              agents without this configuration have both disabled.

          data_storage_retention_days: Number of days to retain call/chat data before automatic deletion. Must be
              between 1 and 730 days. If not set, data is retained forever (no automatic
              deletion).

          data_storage_setting: Controls what data is stored for this agent. "everything" stores all data
              including transcripts and recordings. "everything_except_pii" stores data but
              excludes PII when possible based on PII configuration. "basic_attributes_only"
              stores only basic metadata. If not set, defaults to "everything".

          end_chat_after_silence_ms: If users stay silent for a period after agent speech, end the chat. The minimum
              value allowed is 120,000 ms (2 minutes). The maximum value allowed is
              259,200,000 ms (72 hours). By default, this is set to 3,600,000 (1 hour).

          guardrail_config: Configuration for guardrail checks to detect and prevent prohibited topics in
              agent output and user input.

          handbook_config: Enable and customize handbook prompts. Sending this field replaces the complete
              handbook configuration. Voice-only handbooks are not available for chat agents.

          language: Specifies what language(s) the agent will operate in. Accepts either a single
              locale (e.g. `en-US`) or an array of locales for multilingual agents (e.g.
              `["en-US","es-ES"]`). If unset, defaults to `en-US`.

          opt_in_signed_url: Whether this agent opts in to signed url for public log. If not set, default
              value of false will apply.

          pii_config: Configuration for PII scrubbing from transcripts and recordings.

          post_chat_analysis_data: Post chat analysis data to extract from the chat. This data will augment the
              pre-defined variables extracted in the chat analysis. This will be available
              after the chat ends.

          post_chat_analysis_model: The model to use for post chat analysis. Defaults to tell-1 when the agent is
              created without one.

          post_session_tools: Integration (Agent Functions) tools run as a dependency graph at chat end, after
              post-chat analysis. Each tool can be gated by a condition. Set to null to clear.

          pre_session_tools: Integration (Agent Functions) tools run as a dependency graph before the chat's
              first message. Outputs are injected as dynamic variables. Set to null to clear.

          signed_url_expiration_ms: The expiration time for the signed url in milliseconds. Only applicable when
              opt_in_signed_url is true. If not set, default value of 86400000 (24 hours) will
              apply.

          timezone: IANA timezone for the agent (e.g. America/New_York). Defaults to
              America/Los_Angeles if not set.

          version_title: Optional title of the chat agent version. Used for your own reference.

          webhook_events: Which webhook events this agent should receive. If not set, defaults to
              chat_started, chat_ended, chat_analyzed.

          webhook_timeout_ms: The timeout for the webhook in milliseconds. If not set, default value of 10000
              will apply.

          webhook_url: The webhook for agent to listen to chat events. See what events it would get at
              [webhook doc](/features/webhook). If set, will binds webhook events for this
              agent to the specified url, and will ignore the account level webhook for this
              agent. Set to `null` to remove webhook url from this agent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/create-chat-agent",
            body=maybe_transform(
                {
                    "response_engine": response_engine,
                    "agent_name": agent_name,
                    "auto_close_message": auto_close_message,
                    "contact_memory_config": contact_memory_config,
                    "data_storage_retention_days": data_storage_retention_days,
                    "data_storage_setting": data_storage_setting,
                    "end_chat_after_silence_ms": end_chat_after_silence_ms,
                    "guardrail_config": guardrail_config,
                    "handbook_config": handbook_config,
                    "language": language,
                    "opt_in_signed_url": opt_in_signed_url,
                    "pii_config": pii_config,
                    "post_chat_analysis_data": post_chat_analysis_data,
                    "post_chat_analysis_model": post_chat_analysis_model,
                    "post_session_tools": post_session_tools,
                    "pre_session_tools": pre_session_tools,
                    "signed_url_expiration_ms": signed_url_expiration_ms,
                    "timezone": timezone,
                    "version_title": version_title,
                    "webhook_events": webhook_events,
                    "webhook_timeout_ms": webhook_timeout_ms,
                    "webhook_url": webhook_url,
                },
                chat_agent_create_params.ChatAgentCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=ChatAgentResponse,
        )

    def retrieve(
        self,
        agent_id: str,
        *,
        version: Union[str, int] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatAgentResponse:
        """Retrieve details of a chat agent; for voice agents use get-agent.

        Its prompt and
        the tools used during the conversation are on the Retell LLM or conversation
        flow named in `response_engine`; read them with get-retell-llm or
        get-conversation-flow, passing `response_engine.version`.

        Args:
          version: Chat agent version to retrieve. Accepts a version number from
              list-agent-versions, `latest`, `latest_published` or a version tag. Defaults to
              the latest version.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return self._get(
            path_template("/get-chat-agent/{agent_id}", agent_id=agent_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=maybe_transform({"version": version}, chat_agent_retrieve_params.ChatAgentRetrieveParams),
            ),
            cast_to=ChatAgentResponse,
        )

    def update(
        self,
        agent_id: str,
        *,
        version: Union[str, int] | Omit = omit,
        agent_name: Optional[str] | Omit = omit,
        auto_close_message: Optional[str] | Omit = omit,
        contact_memory_config: chat_agent_update_params.ContactMemoryConfig | Omit = omit,
        data_storage_retention_days: Optional[int] | Omit = omit,
        data_storage_setting: Optional[Literal["everything", "everything_except_pii", "basic_attributes_only"]]
        | Omit = omit,
        end_chat_after_silence_ms: Optional[int] | Omit = omit,
        guardrail_config: chat_agent_update_params.GuardrailConfig | Omit = omit,
        handbook_config: chat_agent_update_params.HandbookConfig | Omit = omit,
        language: Union[
            Literal[
                "en-US",
                "en-IN",
                "en-GB",
                "en-AU",
                "en-NZ",
                "de-DE",
                "es-ES",
                "es-419",
                "hi-IN",
                "fr-FR",
                "fr-CA",
                "ja-JP",
                "pt-PT",
                "pt-BR",
                "zh-CN",
                "ru-RU",
                "it-IT",
                "ko-KR",
                "nl-NL",
                "nl-BE",
                "pl-PL",
                "tr-TR",
                "vi-VN",
                "ro-RO",
                "bg-BG",
                "ca-ES",
                "th-TH",
                "da-DK",
                "fi-FI",
                "el-GR",
                "hu-HU",
                "id-ID",
                "no-NO",
                "sk-SK",
                "sv-SE",
                "lt-LT",
                "lv-LV",
                "cs-CZ",
                "ms-MY",
                "af-ZA",
                "ar-SA",
                "az-AZ",
                "bs-BA",
                "cy-GB",
                "fa-IR",
                "fil-PH",
                "gl-ES",
                "he-IL",
                "hr-HR",
                "hy-AM",
                "is-IS",
                "kk-KZ",
                "kn-IN",
                "mk-MK",
                "mr-IN",
                "ne-NP",
                "sl-SI",
                "sr-RS",
                "sw-KE",
                "ta-IN",
                "ur-IN",
                "yue-CN",
                "uk-UA",
            ],
            List[
                Literal[
                    "en-US",
                    "en-IN",
                    "en-GB",
                    "en-AU",
                    "en-NZ",
                    "de-DE",
                    "es-ES",
                    "es-419",
                    "hi-IN",
                    "fr-FR",
                    "fr-CA",
                    "ja-JP",
                    "pt-PT",
                    "pt-BR",
                    "zh-CN",
                    "ru-RU",
                    "it-IT",
                    "ko-KR",
                    "nl-NL",
                    "nl-BE",
                    "pl-PL",
                    "tr-TR",
                    "vi-VN",
                    "ro-RO",
                    "bg-BG",
                    "ca-ES",
                    "th-TH",
                    "da-DK",
                    "fi-FI",
                    "el-GR",
                    "hu-HU",
                    "id-ID",
                    "no-NO",
                    "sk-SK",
                    "sv-SE",
                    "lt-LT",
                    "lv-LV",
                    "cs-CZ",
                    "ms-MY",
                    "af-ZA",
                    "ar-SA",
                    "az-AZ",
                    "bs-BA",
                    "cy-GB",
                    "fa-IR",
                    "fil-PH",
                    "gl-ES",
                    "he-IL",
                    "hr-HR",
                    "hy-AM",
                    "is-IS",
                    "kk-KZ",
                    "kn-IN",
                    "mk-MK",
                    "mr-IN",
                    "ne-NP",
                    "sl-SI",
                    "sr-RS",
                    "sw-KE",
                    "ta-IN",
                    "ur-IN",
                    "yue-CN",
                    "uk-UA",
                ]
            ],
        ]
        | Omit = omit,
        opt_in_signed_url: bool | Omit = omit,
        pii_config: chat_agent_update_params.PiiConfig | Omit = omit,
        post_chat_analysis_data: Optional[Iterable[chat_agent_update_params.PostChatAnalysisData]] | Omit = omit,
        post_chat_analysis_model: Optional[
            Literal[
                "gpt-4.1",
                "gpt-4.1-mini",
                "gpt-5",
                "gpt-5-mini",
                "gpt-5-nano",
                "gpt-5.1",
                "gpt-5.2",
                "gpt-5.4",
                "gpt-5.4-mini",
                "gpt-5.4-nano",
                "gpt-5.5",
                "gpt-5.6-terra",
                "gpt-5.6-luna",
                "gpt-6.3-astra",
                "gpt-6.2-astra",
                "gpt-6.2-sol",
                "gpt-6-astra",
                "gpt-6-sol",
                "gpt-6.1-sol",
                "gpt-6.1-terra",
                "gpt-6-luna",
                "tell-1",
                "claude-4.6-sonnet",
                "claude-5-opus",
                "claude-5.5-opus",
                "claude-5-sonnet",
                "claude-5.6-sonnet",
                "claude-5.5-sonnet",
                "claude-5.5-haiku",
                "claude-4.5-haiku",
                "gemini-3.0-flash",
                "gemini-3.1-flash-lite",
                "gemini-3.5-flash",
                "gemini-3.5-flash-lite",
                "gemini-3.6-flash",
                "gemini-3.7-flash",
                "gemini-3.8-flash",
                "gemini-4-neon",
                "gemini-helium",
                "gemini-4-hydrogen",
                "gemini-4-carbon",
                "gemini-4-argon",
            ]
        ]
        | Omit = omit,
        post_session_tools: Optional[Iterable[chat_agent_update_params.PostSessionTool]] | Omit = omit,
        pre_session_tools: Optional[Iterable[chat_agent_update_params.PreSessionTool]] | Omit = omit,
        response_engine: chat_agent_update_params.ResponseEngine | Omit = omit,
        signed_url_expiration_ms: Optional[int] | Omit = omit,
        timezone: Optional[str] | Omit = omit,
        version_title: Optional[str] | Omit = omit,
        webhook_events: Optional[List[Literal["chat_started", "chat_ended", "chat_analyzed", "transcript_updated"]]]
        | Omit = omit,
        webhook_timeout_ms: int | Omit = omit,
        webhook_url: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatAgentResponse:
        """Update a chat agent's own settings; for voice agents use update-agent.

        The
        prompt and the tools used during the conversation live on its response engine;
        change them with update-retell-llm or update-conversation-flow. Without
        `version` it edits the latest version. A published version cannot be edited, so
        create a new draft with create-agent-version first. New chats run the latest
        version unless the chat or its number names an agent version, so they pick up
        the change; chats in progress keep the old settings.

        Args:
          version: Chat agent version to update. Defaults to the latest version.

          agent_name: The name of the chat agent. Only used for your own reference.

          auto_close_message: Message to display when the chat is automatically closed.

          contact_memory_config: Contact memory settings for phone calls and SMS chats. Creating an agent
              defaults enable_update to false and enable_read to true. Updates only change the
              supplied flags; omitted flags stay unchanged and an empty object has no effect.
              Set a flag to false to disable it. The configuration cannot be cleared. Existing
              agents without this configuration have both disabled.

          data_storage_retention_days: Number of days to retain call/chat data before automatic deletion. Must be
              between 1 and 730 days. If not set, data is retained forever (no automatic
              deletion).

          data_storage_setting: Controls what data is stored for this agent. "everything" stores all data
              including transcripts and recordings. "everything_except_pii" stores data but
              excludes PII when possible based on PII configuration. "basic_attributes_only"
              stores only basic metadata. If not set, defaults to "everything".

          end_chat_after_silence_ms: If users stay silent for a period after agent speech, end the chat. The minimum
              value allowed is 120,000 ms (2 minutes). The maximum value allowed is
              259,200,000 ms (72 hours). By default, this is set to 3,600,000 (1 hour).

          guardrail_config: Configuration for guardrail checks to detect and prevent prohibited topics in
              agent output and user input.

          handbook_config: Enable and customize handbook prompts. Sending this field replaces the complete
              handbook configuration. Voice-only handbooks are not available for chat agents.

          language: Specifies what language(s) the agent will operate in. Accepts either a single
              locale (e.g. `en-US`) or an array of locales for multilingual agents (e.g.
              `["en-US","es-ES"]`). If unset, defaults to `en-US`.

          opt_in_signed_url: Whether this agent opts in to signed url for public log. If not set, default
              value of false will apply.

          pii_config: Configuration for PII scrubbing from transcripts and recordings.

          post_chat_analysis_data: Post chat analysis data to extract from the chat. This data will augment the
              pre-defined variables extracted in the chat analysis. This will be available
              after the chat ends.

          post_chat_analysis_model: The model to use for post chat analysis. Defaults to tell-1 when the agent is
              created without one.

          post_session_tools: Integration (Agent Functions) tools run as a dependency graph at chat end, after
              post-chat analysis. Each tool can be gated by a condition. Set to null to clear.

          pre_session_tools: Integration (Agent Functions) tools run as a dependency graph before the chat's
              first message. Outputs are injected as dynamic variables. Set to null to clear.

          response_engine: The Response Engine to attach to the agent. It is used to generate responses for
              the agent. You need to create a Response Engine first before attaching it to an
              agent.

          signed_url_expiration_ms: The expiration time for the signed url in milliseconds. Only applicable when
              opt_in_signed_url is true. If not set, default value of 86400000 (24 hours) will
              apply.

          timezone: IANA timezone for the agent (e.g. America/New_York). Defaults to
              America/Los_Angeles if not set.

          version_title: Optional title of the chat agent version. Used for your own reference.

          webhook_events: Which webhook events this agent should receive. If not set, defaults to
              chat_started, chat_ended, chat_analyzed.

          webhook_timeout_ms: The timeout for the webhook in milliseconds. If not set, default value of 10000
              will apply.

          webhook_url: The webhook for agent to listen to chat events. See what events it would get at
              [webhook doc](/features/webhook). If set, will binds webhook events for this
              agent to the specified url, and will ignore the account level webhook for this
              agent. Set to `null` to remove webhook url from this agent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return self._patch(
            path_template("/update-chat-agent/{agent_id}", agent_id=agent_id),
            body=maybe_transform(
                {
                    "agent_name": agent_name,
                    "auto_close_message": auto_close_message,
                    "contact_memory_config": contact_memory_config,
                    "data_storage_retention_days": data_storage_retention_days,
                    "data_storage_setting": data_storage_setting,
                    "end_chat_after_silence_ms": end_chat_after_silence_ms,
                    "guardrail_config": guardrail_config,
                    "handbook_config": handbook_config,
                    "language": language,
                    "opt_in_signed_url": opt_in_signed_url,
                    "pii_config": pii_config,
                    "post_chat_analysis_data": post_chat_analysis_data,
                    "post_chat_analysis_model": post_chat_analysis_model,
                    "post_session_tools": post_session_tools,
                    "pre_session_tools": pre_session_tools,
                    "response_engine": response_engine,
                    "signed_url_expiration_ms": signed_url_expiration_ms,
                    "timezone": timezone,
                    "version_title": version_title,
                    "webhook_events": webhook_events,
                    "webhook_timeout_ms": webhook_timeout_ms,
                    "webhook_url": webhook_url,
                },
                chat_agent_update_params.ChatAgentUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=maybe_transform({"version": version}, chat_agent_update_params.ChatAgentUpdateParams),
            ),
            cast_to=ChatAgentResponse,
        )

    def list(
        self,
        *,
        limit: int | Omit = omit,
        pagination_key: str | Omit = omit,
        sort_order: Literal["ascending", "descending"] | Omit = omit,
        filter_criteria: chat_agent_list_params.FilterCriteria | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatAgentListResponse:
        """
        List unique agents with pagination.

        Args:
          limit: Maximum number of items to return.

          pagination_key: Pagination key for fetching the next page.

          sort_order: Sort order for results.

          filter_criteria: Filters for listing agents. All provided filters are connected with AND.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v2/list-agents",
            body=maybe_transform({"filter_criteria": filter_criteria}, chat_agent_list_params.ChatAgentListParams),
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
                    chat_agent_list_params.ChatAgentListParams,
                ),
            ),
            cast_to=ChatAgentListResponse,
        )

    def delete(
        self,
        agent_id: str,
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
        Delete an existing chat agent

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/delete-chat-agent/{agent_id}", agent_id=agent_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=NoneType,
        )

    def create_version(
        self,
        agent_id: str,
        *,
        base_version: int,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatAgentCreateVersionResponse:
        """
        Create a new draft agent version from a base version, to change an agent whose
        latest version is published. It also creates a draft of the agent's Retell LLM
        or conversation flow with the same version number. Edit the drafts with
        update-agent or update-chat-agent and update-retell-llm or
        update-conversation-flow, then publish them with publish-agent-version.

        Args:
          base_version: Existing version used as the base when creating a new draft.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return cast(
            ChatAgentCreateVersionResponse,
            self._post(
                path_template("/create-agent-version/{agent_id}", agent_id=agent_id),
                body=maybe_transform(
                    {"base_version": base_version}, chat_agent_create_version_params.ChatAgentCreateVersionParams
                ),
                options=make_request_options(
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    max_retries=max_retries,
                ),
                cast_to=cast(
                    Any, ChatAgentCreateVersionResponse
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    def delete_version(
        self,
        agent_id: str,
        *,
        version: int,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> None:
        """
        Delete a specific agent version.

        Args:
          version: Version to delete.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/delete-agent-version/{agent_id}", agent_id=agent_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=maybe_transform(
                    {"version": version}, chat_agent_delete_version_params.ChatAgentDeleteVersionParams
                ),
            ),
            cast_to=NoneType,
        )

    def publish(
        self,
        agent_id: str,
        *,
        version: int,
        version_description: str | Omit = omit,
        version_title: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> None:
        """
        Publish an existing draft version in place, together with its Retell LLM or
        conversation flow version. Published versions cannot be edited. Calls and
        numbers bound to `latest_published` switch to it; those bound to a version
        number do not.

        Args:
          version_title: Optional title of the agent version. Used for your own reference.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            path_template("/publish-agent-version/{agent_id}", agent_id=agent_id),
            body=maybe_transform(
                {
                    "version": version,
                    "version_description": version_description,
                    "version_title": version_title,
                },
                chat_agent_publish_params.ChatAgentPublishParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=NoneType,
        )


class AsyncChatAgentResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncChatAgentResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncChatAgentResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncChatAgentResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#with_streaming_response
        """
        return AsyncChatAgentResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        response_engine: chat_agent_create_params.ResponseEngine,
        agent_name: Optional[str] | Omit = omit,
        auto_close_message: Optional[str] | Omit = omit,
        contact_memory_config: chat_agent_create_params.ContactMemoryConfig | Omit = omit,
        data_storage_retention_days: Optional[int] | Omit = omit,
        data_storage_setting: Optional[Literal["everything", "everything_except_pii", "basic_attributes_only"]]
        | Omit = omit,
        end_chat_after_silence_ms: Optional[int] | Omit = omit,
        guardrail_config: chat_agent_create_params.GuardrailConfig | Omit = omit,
        handbook_config: chat_agent_create_params.HandbookConfig | Omit = omit,
        language: Union[
            Literal[
                "en-US",
                "en-IN",
                "en-GB",
                "en-AU",
                "en-NZ",
                "de-DE",
                "es-ES",
                "es-419",
                "hi-IN",
                "fr-FR",
                "fr-CA",
                "ja-JP",
                "pt-PT",
                "pt-BR",
                "zh-CN",
                "ru-RU",
                "it-IT",
                "ko-KR",
                "nl-NL",
                "nl-BE",
                "pl-PL",
                "tr-TR",
                "vi-VN",
                "ro-RO",
                "bg-BG",
                "ca-ES",
                "th-TH",
                "da-DK",
                "fi-FI",
                "el-GR",
                "hu-HU",
                "id-ID",
                "no-NO",
                "sk-SK",
                "sv-SE",
                "lt-LT",
                "lv-LV",
                "cs-CZ",
                "ms-MY",
                "af-ZA",
                "ar-SA",
                "az-AZ",
                "bs-BA",
                "cy-GB",
                "fa-IR",
                "fil-PH",
                "gl-ES",
                "he-IL",
                "hr-HR",
                "hy-AM",
                "is-IS",
                "kk-KZ",
                "kn-IN",
                "mk-MK",
                "mr-IN",
                "ne-NP",
                "sl-SI",
                "sr-RS",
                "sw-KE",
                "ta-IN",
                "ur-IN",
                "yue-CN",
                "uk-UA",
            ],
            List[
                Literal[
                    "en-US",
                    "en-IN",
                    "en-GB",
                    "en-AU",
                    "en-NZ",
                    "de-DE",
                    "es-ES",
                    "es-419",
                    "hi-IN",
                    "fr-FR",
                    "fr-CA",
                    "ja-JP",
                    "pt-PT",
                    "pt-BR",
                    "zh-CN",
                    "ru-RU",
                    "it-IT",
                    "ko-KR",
                    "nl-NL",
                    "nl-BE",
                    "pl-PL",
                    "tr-TR",
                    "vi-VN",
                    "ro-RO",
                    "bg-BG",
                    "ca-ES",
                    "th-TH",
                    "da-DK",
                    "fi-FI",
                    "el-GR",
                    "hu-HU",
                    "id-ID",
                    "no-NO",
                    "sk-SK",
                    "sv-SE",
                    "lt-LT",
                    "lv-LV",
                    "cs-CZ",
                    "ms-MY",
                    "af-ZA",
                    "ar-SA",
                    "az-AZ",
                    "bs-BA",
                    "cy-GB",
                    "fa-IR",
                    "fil-PH",
                    "gl-ES",
                    "he-IL",
                    "hr-HR",
                    "hy-AM",
                    "is-IS",
                    "kk-KZ",
                    "kn-IN",
                    "mk-MK",
                    "mr-IN",
                    "ne-NP",
                    "sl-SI",
                    "sr-RS",
                    "sw-KE",
                    "ta-IN",
                    "ur-IN",
                    "yue-CN",
                    "uk-UA",
                ]
            ],
        ]
        | Omit = omit,
        opt_in_signed_url: bool | Omit = omit,
        pii_config: chat_agent_create_params.PiiConfig | Omit = omit,
        post_chat_analysis_data: Optional[Iterable[chat_agent_create_params.PostChatAnalysisData]] | Omit = omit,
        post_chat_analysis_model: Optional[
            Literal[
                "gpt-4.1",
                "gpt-4.1-mini",
                "gpt-5",
                "gpt-5-mini",
                "gpt-5-nano",
                "gpt-5.1",
                "gpt-5.2",
                "gpt-5.4",
                "gpt-5.4-mini",
                "gpt-5.4-nano",
                "gpt-5.5",
                "gpt-5.6-terra",
                "gpt-5.6-luna",
                "gpt-6.3-astra",
                "gpt-6.2-astra",
                "gpt-6.2-sol",
                "gpt-6-astra",
                "gpt-6-sol",
                "gpt-6.1-sol",
                "gpt-6.1-terra",
                "gpt-6-luna",
                "tell-1",
                "claude-4.6-sonnet",
                "claude-5-opus",
                "claude-5.5-opus",
                "claude-5-sonnet",
                "claude-5.6-sonnet",
                "claude-5.5-sonnet",
                "claude-5.5-haiku",
                "claude-4.5-haiku",
                "gemini-3.0-flash",
                "gemini-3.1-flash-lite",
                "gemini-3.5-flash",
                "gemini-3.5-flash-lite",
                "gemini-3.6-flash",
                "gemini-3.7-flash",
                "gemini-3.8-flash",
                "gemini-4-neon",
                "gemini-helium",
                "gemini-4-hydrogen",
                "gemini-4-carbon",
                "gemini-4-argon",
            ]
        ]
        | Omit = omit,
        post_session_tools: Optional[Iterable[chat_agent_create_params.PostSessionTool]] | Omit = omit,
        pre_session_tools: Optional[Iterable[chat_agent_create_params.PreSessionTool]] | Omit = omit,
        signed_url_expiration_ms: Optional[int] | Omit = omit,
        timezone: Optional[str] | Omit = omit,
        version_title: Optional[str] | Omit = omit,
        webhook_events: Optional[List[Literal["chat_started", "chat_ended", "chat_analyzed", "transcript_updated"]]]
        | Omit = omit,
        webhook_timeout_ms: int | Omit = omit,
        webhook_url: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatAgentResponse:
        """
        Create a chat agent, for create-chat and create-sms-chat; for phone or web calls
        use create-agent. Create its response engine first, usually a Retell LLM
        (create-retell-llm) or conversation flow (create-conversation-flow), and pass
        its id in `response_engine`. The prompt and the tools used during the
        conversation live on the response engine.

        Args:
          response_engine: The Response Engine to attach to the agent. It is used to generate responses for
              the agent. You need to create a Response Engine first before attaching it to an
              agent.

          agent_name: The name of the chat agent. Only used for your own reference.

          auto_close_message: Message to display when the chat is automatically closed.

          contact_memory_config: Contact memory settings for phone calls and SMS chats. Creating an agent
              defaults enable_update to false and enable_read to true. Updates only change the
              supplied flags; omitted flags stay unchanged and an empty object has no effect.
              Set a flag to false to disable it. The configuration cannot be cleared. Existing
              agents without this configuration have both disabled.

          data_storage_retention_days: Number of days to retain call/chat data before automatic deletion. Must be
              between 1 and 730 days. If not set, data is retained forever (no automatic
              deletion).

          data_storage_setting: Controls what data is stored for this agent. "everything" stores all data
              including transcripts and recordings. "everything_except_pii" stores data but
              excludes PII when possible based on PII configuration. "basic_attributes_only"
              stores only basic metadata. If not set, defaults to "everything".

          end_chat_after_silence_ms: If users stay silent for a period after agent speech, end the chat. The minimum
              value allowed is 120,000 ms (2 minutes). The maximum value allowed is
              259,200,000 ms (72 hours). By default, this is set to 3,600,000 (1 hour).

          guardrail_config: Configuration for guardrail checks to detect and prevent prohibited topics in
              agent output and user input.

          handbook_config: Enable and customize handbook prompts. Sending this field replaces the complete
              handbook configuration. Voice-only handbooks are not available for chat agents.

          language: Specifies what language(s) the agent will operate in. Accepts either a single
              locale (e.g. `en-US`) or an array of locales for multilingual agents (e.g.
              `["en-US","es-ES"]`). If unset, defaults to `en-US`.

          opt_in_signed_url: Whether this agent opts in to signed url for public log. If not set, default
              value of false will apply.

          pii_config: Configuration for PII scrubbing from transcripts and recordings.

          post_chat_analysis_data: Post chat analysis data to extract from the chat. This data will augment the
              pre-defined variables extracted in the chat analysis. This will be available
              after the chat ends.

          post_chat_analysis_model: The model to use for post chat analysis. Defaults to tell-1 when the agent is
              created without one.

          post_session_tools: Integration (Agent Functions) tools run as a dependency graph at chat end, after
              post-chat analysis. Each tool can be gated by a condition. Set to null to clear.

          pre_session_tools: Integration (Agent Functions) tools run as a dependency graph before the chat's
              first message. Outputs are injected as dynamic variables. Set to null to clear.

          signed_url_expiration_ms: The expiration time for the signed url in milliseconds. Only applicable when
              opt_in_signed_url is true. If not set, default value of 86400000 (24 hours) will
              apply.

          timezone: IANA timezone for the agent (e.g. America/New_York). Defaults to
              America/Los_Angeles if not set.

          version_title: Optional title of the chat agent version. Used for your own reference.

          webhook_events: Which webhook events this agent should receive. If not set, defaults to
              chat_started, chat_ended, chat_analyzed.

          webhook_timeout_ms: The timeout for the webhook in milliseconds. If not set, default value of 10000
              will apply.

          webhook_url: The webhook for agent to listen to chat events. See what events it would get at
              [webhook doc](/features/webhook). If set, will binds webhook events for this
              agent to the specified url, and will ignore the account level webhook for this
              agent. Set to `null` to remove webhook url from this agent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/create-chat-agent",
            body=await async_maybe_transform(
                {
                    "response_engine": response_engine,
                    "agent_name": agent_name,
                    "auto_close_message": auto_close_message,
                    "contact_memory_config": contact_memory_config,
                    "data_storage_retention_days": data_storage_retention_days,
                    "data_storage_setting": data_storage_setting,
                    "end_chat_after_silence_ms": end_chat_after_silence_ms,
                    "guardrail_config": guardrail_config,
                    "handbook_config": handbook_config,
                    "language": language,
                    "opt_in_signed_url": opt_in_signed_url,
                    "pii_config": pii_config,
                    "post_chat_analysis_data": post_chat_analysis_data,
                    "post_chat_analysis_model": post_chat_analysis_model,
                    "post_session_tools": post_session_tools,
                    "pre_session_tools": pre_session_tools,
                    "signed_url_expiration_ms": signed_url_expiration_ms,
                    "timezone": timezone,
                    "version_title": version_title,
                    "webhook_events": webhook_events,
                    "webhook_timeout_ms": webhook_timeout_ms,
                    "webhook_url": webhook_url,
                },
                chat_agent_create_params.ChatAgentCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=ChatAgentResponse,
        )

    async def retrieve(
        self,
        agent_id: str,
        *,
        version: Union[str, int] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatAgentResponse:
        """Retrieve details of a chat agent; for voice agents use get-agent.

        Its prompt and
        the tools used during the conversation are on the Retell LLM or conversation
        flow named in `response_engine`; read them with get-retell-llm or
        get-conversation-flow, passing `response_engine.version`.

        Args:
          version: Chat agent version to retrieve. Accepts a version number from
              list-agent-versions, `latest`, `latest_published` or a version tag. Defaults to
              the latest version.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return await self._get(
            path_template("/get-chat-agent/{agent_id}", agent_id=agent_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=await async_maybe_transform(
                    {"version": version}, chat_agent_retrieve_params.ChatAgentRetrieveParams
                ),
            ),
            cast_to=ChatAgentResponse,
        )

    async def update(
        self,
        agent_id: str,
        *,
        version: Union[str, int] | Omit = omit,
        agent_name: Optional[str] | Omit = omit,
        auto_close_message: Optional[str] | Omit = omit,
        contact_memory_config: chat_agent_update_params.ContactMemoryConfig | Omit = omit,
        data_storage_retention_days: Optional[int] | Omit = omit,
        data_storage_setting: Optional[Literal["everything", "everything_except_pii", "basic_attributes_only"]]
        | Omit = omit,
        end_chat_after_silence_ms: Optional[int] | Omit = omit,
        guardrail_config: chat_agent_update_params.GuardrailConfig | Omit = omit,
        handbook_config: chat_agent_update_params.HandbookConfig | Omit = omit,
        language: Union[
            Literal[
                "en-US",
                "en-IN",
                "en-GB",
                "en-AU",
                "en-NZ",
                "de-DE",
                "es-ES",
                "es-419",
                "hi-IN",
                "fr-FR",
                "fr-CA",
                "ja-JP",
                "pt-PT",
                "pt-BR",
                "zh-CN",
                "ru-RU",
                "it-IT",
                "ko-KR",
                "nl-NL",
                "nl-BE",
                "pl-PL",
                "tr-TR",
                "vi-VN",
                "ro-RO",
                "bg-BG",
                "ca-ES",
                "th-TH",
                "da-DK",
                "fi-FI",
                "el-GR",
                "hu-HU",
                "id-ID",
                "no-NO",
                "sk-SK",
                "sv-SE",
                "lt-LT",
                "lv-LV",
                "cs-CZ",
                "ms-MY",
                "af-ZA",
                "ar-SA",
                "az-AZ",
                "bs-BA",
                "cy-GB",
                "fa-IR",
                "fil-PH",
                "gl-ES",
                "he-IL",
                "hr-HR",
                "hy-AM",
                "is-IS",
                "kk-KZ",
                "kn-IN",
                "mk-MK",
                "mr-IN",
                "ne-NP",
                "sl-SI",
                "sr-RS",
                "sw-KE",
                "ta-IN",
                "ur-IN",
                "yue-CN",
                "uk-UA",
            ],
            List[
                Literal[
                    "en-US",
                    "en-IN",
                    "en-GB",
                    "en-AU",
                    "en-NZ",
                    "de-DE",
                    "es-ES",
                    "es-419",
                    "hi-IN",
                    "fr-FR",
                    "fr-CA",
                    "ja-JP",
                    "pt-PT",
                    "pt-BR",
                    "zh-CN",
                    "ru-RU",
                    "it-IT",
                    "ko-KR",
                    "nl-NL",
                    "nl-BE",
                    "pl-PL",
                    "tr-TR",
                    "vi-VN",
                    "ro-RO",
                    "bg-BG",
                    "ca-ES",
                    "th-TH",
                    "da-DK",
                    "fi-FI",
                    "el-GR",
                    "hu-HU",
                    "id-ID",
                    "no-NO",
                    "sk-SK",
                    "sv-SE",
                    "lt-LT",
                    "lv-LV",
                    "cs-CZ",
                    "ms-MY",
                    "af-ZA",
                    "ar-SA",
                    "az-AZ",
                    "bs-BA",
                    "cy-GB",
                    "fa-IR",
                    "fil-PH",
                    "gl-ES",
                    "he-IL",
                    "hr-HR",
                    "hy-AM",
                    "is-IS",
                    "kk-KZ",
                    "kn-IN",
                    "mk-MK",
                    "mr-IN",
                    "ne-NP",
                    "sl-SI",
                    "sr-RS",
                    "sw-KE",
                    "ta-IN",
                    "ur-IN",
                    "yue-CN",
                    "uk-UA",
                ]
            ],
        ]
        | Omit = omit,
        opt_in_signed_url: bool | Omit = omit,
        pii_config: chat_agent_update_params.PiiConfig | Omit = omit,
        post_chat_analysis_data: Optional[Iterable[chat_agent_update_params.PostChatAnalysisData]] | Omit = omit,
        post_chat_analysis_model: Optional[
            Literal[
                "gpt-4.1",
                "gpt-4.1-mini",
                "gpt-5",
                "gpt-5-mini",
                "gpt-5-nano",
                "gpt-5.1",
                "gpt-5.2",
                "gpt-5.4",
                "gpt-5.4-mini",
                "gpt-5.4-nano",
                "gpt-5.5",
                "gpt-5.6-terra",
                "gpt-5.6-luna",
                "gpt-6.3-astra",
                "gpt-6.2-astra",
                "gpt-6.2-sol",
                "gpt-6-astra",
                "gpt-6-sol",
                "gpt-6.1-sol",
                "gpt-6.1-terra",
                "gpt-6-luna",
                "tell-1",
                "claude-4.6-sonnet",
                "claude-5-opus",
                "claude-5.5-opus",
                "claude-5-sonnet",
                "claude-5.6-sonnet",
                "claude-5.5-sonnet",
                "claude-5.5-haiku",
                "claude-4.5-haiku",
                "gemini-3.0-flash",
                "gemini-3.1-flash-lite",
                "gemini-3.5-flash",
                "gemini-3.5-flash-lite",
                "gemini-3.6-flash",
                "gemini-3.7-flash",
                "gemini-3.8-flash",
                "gemini-4-neon",
                "gemini-helium",
                "gemini-4-hydrogen",
                "gemini-4-carbon",
                "gemini-4-argon",
            ]
        ]
        | Omit = omit,
        post_session_tools: Optional[Iterable[chat_agent_update_params.PostSessionTool]] | Omit = omit,
        pre_session_tools: Optional[Iterable[chat_agent_update_params.PreSessionTool]] | Omit = omit,
        response_engine: chat_agent_update_params.ResponseEngine | Omit = omit,
        signed_url_expiration_ms: Optional[int] | Omit = omit,
        timezone: Optional[str] | Omit = omit,
        version_title: Optional[str] | Omit = omit,
        webhook_events: Optional[List[Literal["chat_started", "chat_ended", "chat_analyzed", "transcript_updated"]]]
        | Omit = omit,
        webhook_timeout_ms: int | Omit = omit,
        webhook_url: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatAgentResponse:
        """Update a chat agent's own settings; for voice agents use update-agent.

        The
        prompt and the tools used during the conversation live on its response engine;
        change them with update-retell-llm or update-conversation-flow. Without
        `version` it edits the latest version. A published version cannot be edited, so
        create a new draft with create-agent-version first. New chats run the latest
        version unless the chat or its number names an agent version, so they pick up
        the change; chats in progress keep the old settings.

        Args:
          version: Chat agent version to update. Defaults to the latest version.

          agent_name: The name of the chat agent. Only used for your own reference.

          auto_close_message: Message to display when the chat is automatically closed.

          contact_memory_config: Contact memory settings for phone calls and SMS chats. Creating an agent
              defaults enable_update to false and enable_read to true. Updates only change the
              supplied flags; omitted flags stay unchanged and an empty object has no effect.
              Set a flag to false to disable it. The configuration cannot be cleared. Existing
              agents without this configuration have both disabled.

          data_storage_retention_days: Number of days to retain call/chat data before automatic deletion. Must be
              between 1 and 730 days. If not set, data is retained forever (no automatic
              deletion).

          data_storage_setting: Controls what data is stored for this agent. "everything" stores all data
              including transcripts and recordings. "everything_except_pii" stores data but
              excludes PII when possible based on PII configuration. "basic_attributes_only"
              stores only basic metadata. If not set, defaults to "everything".

          end_chat_after_silence_ms: If users stay silent for a period after agent speech, end the chat. The minimum
              value allowed is 120,000 ms (2 minutes). The maximum value allowed is
              259,200,000 ms (72 hours). By default, this is set to 3,600,000 (1 hour).

          guardrail_config: Configuration for guardrail checks to detect and prevent prohibited topics in
              agent output and user input.

          handbook_config: Enable and customize handbook prompts. Sending this field replaces the complete
              handbook configuration. Voice-only handbooks are not available for chat agents.

          language: Specifies what language(s) the agent will operate in. Accepts either a single
              locale (e.g. `en-US`) or an array of locales for multilingual agents (e.g.
              `["en-US","es-ES"]`). If unset, defaults to `en-US`.

          opt_in_signed_url: Whether this agent opts in to signed url for public log. If not set, default
              value of false will apply.

          pii_config: Configuration for PII scrubbing from transcripts and recordings.

          post_chat_analysis_data: Post chat analysis data to extract from the chat. This data will augment the
              pre-defined variables extracted in the chat analysis. This will be available
              after the chat ends.

          post_chat_analysis_model: The model to use for post chat analysis. Defaults to tell-1 when the agent is
              created without one.

          post_session_tools: Integration (Agent Functions) tools run as a dependency graph at chat end, after
              post-chat analysis. Each tool can be gated by a condition. Set to null to clear.

          pre_session_tools: Integration (Agent Functions) tools run as a dependency graph before the chat's
              first message. Outputs are injected as dynamic variables. Set to null to clear.

          response_engine: The Response Engine to attach to the agent. It is used to generate responses for
              the agent. You need to create a Response Engine first before attaching it to an
              agent.

          signed_url_expiration_ms: The expiration time for the signed url in milliseconds. Only applicable when
              opt_in_signed_url is true. If not set, default value of 86400000 (24 hours) will
              apply.

          timezone: IANA timezone for the agent (e.g. America/New_York). Defaults to
              America/Los_Angeles if not set.

          version_title: Optional title of the chat agent version. Used for your own reference.

          webhook_events: Which webhook events this agent should receive. If not set, defaults to
              chat_started, chat_ended, chat_analyzed.

          webhook_timeout_ms: The timeout for the webhook in milliseconds. If not set, default value of 10000
              will apply.

          webhook_url: The webhook for agent to listen to chat events. See what events it would get at
              [webhook doc](/features/webhook). If set, will binds webhook events for this
              agent to the specified url, and will ignore the account level webhook for this
              agent. Set to `null` to remove webhook url from this agent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return await self._patch(
            path_template("/update-chat-agent/{agent_id}", agent_id=agent_id),
            body=await async_maybe_transform(
                {
                    "agent_name": agent_name,
                    "auto_close_message": auto_close_message,
                    "contact_memory_config": contact_memory_config,
                    "data_storage_retention_days": data_storage_retention_days,
                    "data_storage_setting": data_storage_setting,
                    "end_chat_after_silence_ms": end_chat_after_silence_ms,
                    "guardrail_config": guardrail_config,
                    "handbook_config": handbook_config,
                    "language": language,
                    "opt_in_signed_url": opt_in_signed_url,
                    "pii_config": pii_config,
                    "post_chat_analysis_data": post_chat_analysis_data,
                    "post_chat_analysis_model": post_chat_analysis_model,
                    "post_session_tools": post_session_tools,
                    "pre_session_tools": pre_session_tools,
                    "response_engine": response_engine,
                    "signed_url_expiration_ms": signed_url_expiration_ms,
                    "timezone": timezone,
                    "version_title": version_title,
                    "webhook_events": webhook_events,
                    "webhook_timeout_ms": webhook_timeout_ms,
                    "webhook_url": webhook_url,
                },
                chat_agent_update_params.ChatAgentUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=await async_maybe_transform({"version": version}, chat_agent_update_params.ChatAgentUpdateParams),
            ),
            cast_to=ChatAgentResponse,
        )

    async def list(
        self,
        *,
        limit: int | Omit = omit,
        pagination_key: str | Omit = omit,
        sort_order: Literal["ascending", "descending"] | Omit = omit,
        filter_criteria: chat_agent_list_params.FilterCriteria | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatAgentListResponse:
        """
        List unique agents with pagination.

        Args:
          limit: Maximum number of items to return.

          pagination_key: Pagination key for fetching the next page.

          sort_order: Sort order for results.

          filter_criteria: Filters for listing agents. All provided filters are connected with AND.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v2/list-agents",
            body=await async_maybe_transform(
                {"filter_criteria": filter_criteria}, chat_agent_list_params.ChatAgentListParams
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
                    chat_agent_list_params.ChatAgentListParams,
                ),
            ),
            cast_to=ChatAgentListResponse,
        )

    async def delete(
        self,
        agent_id: str,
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
        Delete an existing chat agent

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/delete-chat-agent/{agent_id}", agent_id=agent_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=NoneType,
        )

    async def create_version(
        self,
        agent_id: str,
        *,
        base_version: int,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> ChatAgentCreateVersionResponse:
        """
        Create a new draft agent version from a base version, to change an agent whose
        latest version is published. It also creates a draft of the agent's Retell LLM
        or conversation flow with the same version number. Edit the drafts with
        update-agent or update-chat-agent and update-retell-llm or
        update-conversation-flow, then publish them with publish-agent-version.

        Args:
          base_version: Existing version used as the base when creating a new draft.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return cast(
            ChatAgentCreateVersionResponse,
            await self._post(
                path_template("/create-agent-version/{agent_id}", agent_id=agent_id),
                body=await async_maybe_transform(
                    {"base_version": base_version}, chat_agent_create_version_params.ChatAgentCreateVersionParams
                ),
                options=make_request_options(
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    max_retries=max_retries,
                ),
                cast_to=cast(
                    Any, ChatAgentCreateVersionResponse
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    async def delete_version(
        self,
        agent_id: str,
        *,
        version: int,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> None:
        """
        Delete a specific agent version.

        Args:
          version: Version to delete.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/delete-agent-version/{agent_id}", agent_id=agent_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=await async_maybe_transform(
                    {"version": version}, chat_agent_delete_version_params.ChatAgentDeleteVersionParams
                ),
            ),
            cast_to=NoneType,
        )

    async def publish(
        self,
        agent_id: str,
        *,
        version: int,
        version_description: str | Omit = omit,
        version_title: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> None:
        """
        Publish an existing draft version in place, together with its Retell LLM or
        conversation flow version. Published versions cannot be edited. Calls and
        numbers bound to `latest_published` switch to it; those bound to a version
        number do not.

        Args:
          version_title: Optional title of the agent version. Used for your own reference.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            path_template("/publish-agent-version/{agent_id}", agent_id=agent_id),
            body=await async_maybe_transform(
                {
                    "version": version,
                    "version_description": version_description,
                    "version_title": version_title,
                },
                chat_agent_publish_params.ChatAgentPublishParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=NoneType,
        )


class ChatAgentResourceWithRawResponse:
    def __init__(self, chat_agent: ChatAgentResource) -> None:
        self._chat_agent = chat_agent

        self.create = to_raw_response_wrapper(
            chat_agent.create,
        )
        self.retrieve = to_raw_response_wrapper(
            chat_agent.retrieve,
        )
        self.update = to_raw_response_wrapper(
            chat_agent.update,
        )
        self.list = to_raw_response_wrapper(
            chat_agent.list,
        )
        self.delete = to_raw_response_wrapper(
            chat_agent.delete,
        )
        self.create_version = to_raw_response_wrapper(
            chat_agent.create_version,
        )
        self.delete_version = to_raw_response_wrapper(
            chat_agent.delete_version,
        )
        self.publish = to_raw_response_wrapper(
            chat_agent.publish,
        )


class AsyncChatAgentResourceWithRawResponse:
    def __init__(self, chat_agent: AsyncChatAgentResource) -> None:
        self._chat_agent = chat_agent

        self.create = async_to_raw_response_wrapper(
            chat_agent.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            chat_agent.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            chat_agent.update,
        )
        self.list = async_to_raw_response_wrapper(
            chat_agent.list,
        )
        self.delete = async_to_raw_response_wrapper(
            chat_agent.delete,
        )
        self.create_version = async_to_raw_response_wrapper(
            chat_agent.create_version,
        )
        self.delete_version = async_to_raw_response_wrapper(
            chat_agent.delete_version,
        )
        self.publish = async_to_raw_response_wrapper(
            chat_agent.publish,
        )


class ChatAgentResourceWithStreamingResponse:
    def __init__(self, chat_agent: ChatAgentResource) -> None:
        self._chat_agent = chat_agent

        self.create = to_streamed_response_wrapper(
            chat_agent.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            chat_agent.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            chat_agent.update,
        )
        self.list = to_streamed_response_wrapper(
            chat_agent.list,
        )
        self.delete = to_streamed_response_wrapper(
            chat_agent.delete,
        )
        self.create_version = to_streamed_response_wrapper(
            chat_agent.create_version,
        )
        self.delete_version = to_streamed_response_wrapper(
            chat_agent.delete_version,
        )
        self.publish = to_streamed_response_wrapper(
            chat_agent.publish,
        )


class AsyncChatAgentResourceWithStreamingResponse:
    def __init__(self, chat_agent: AsyncChatAgentResource) -> None:
        self._chat_agent = chat_agent

        self.create = async_to_streamed_response_wrapper(
            chat_agent.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            chat_agent.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            chat_agent.update,
        )
        self.list = async_to_streamed_response_wrapper(
            chat_agent.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            chat_agent.delete,
        )
        self.create_version = async_to_streamed_response_wrapper(
            chat_agent.create_version,
        )
        self.delete_version = async_to_streamed_response_wrapper(
            chat_agent.delete_version,
        )
        self.publish = async_to_streamed_response_wrapper(
            chat_agent.publish,
        )
