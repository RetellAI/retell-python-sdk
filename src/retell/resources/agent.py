# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Any, List, Union, Iterable, Optional, cast
from typing_extensions import Literal

import httpx

from ..types import (
    agent_list_params,
    agent_create_params,
    agent_repair_params,
    agent_update_params,
    agent_publish_params,
    agent_retrieve_params,
    agent_update_root_params,
    agent_list_versions_params,
    agent_create_version_params,
    agent_delete_version_params,
)
from .._types import Body, Omit, Query, Headers, NoneType, NotGiven, SequenceNotStr, omit, not_given
from .._utils import path_template, maybe_transform, strip_not_given, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.agent_response import AgentResponse
from ..types.agent_list_response import AgentListResponse
from ..types.agent_root_response import AgentRootResponse
from ..types.agent_repair_response import AgentRepairResponse
from ..types.agent_list_versions_response import AgentListVersionsResponse
from ..types.agent_create_version_response import AgentCreateVersionResponse
from ..types.agent_get_handbook_presets_response import AgentGetHandbookPresetsResponse

__all__ = ["AgentResource", "AsyncAgentResource"]


class AgentResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AgentResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AgentResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AgentResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#with_streaming_response
        """
        return AgentResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        response_engine: agent_create_params.ResponseEngine,
        voice_id: str,
        agent_name: Optional[str] | Omit = omit,
        allow_dtmf_interruption: bool | Omit = omit,
        allow_user_dtmf: bool | Omit = omit,
        ambient_sound: Optional[
            Literal[
                "coffee-shop",
                "convention-hall",
                "summer-outdoor",
                "mountain-outdoor",
                "static-noise",
                "call-center",
                "custom",
            ]
        ]
        | Omit = omit,
        ambient_sound_volume: float | Omit = omit,
        backchannel_frequency: float | Omit = omit,
        backchannel_words: Optional[SequenceNotStr[str]] | Omit = omit,
        begin_message_delay_ms: int | Omit = omit,
        boosted_keywords: Optional[SequenceNotStr[str]] | Omit = omit,
        call_screening_option: Optional[agent_create_params.CallScreeningOption] | Omit = omit,
        contact_memory_config: agent_create_params.ContactMemoryConfig | Omit = omit,
        custom_ambient_sound_asset_id: Optional[str] | Omit = omit,
        custom_stt_config: Optional[agent_create_params.CustomSttConfig] | Omit = omit,
        data_storage_retention_days: Optional[int] | Omit = omit,
        data_storage_setting: Literal["everything", "everything_except_pii", "basic_attributes_only"] | Omit = omit,
        denoising_enhancement_level: Optional[float] | Omit = omit,
        denoising_mode: Literal["no-denoise", "noise-cancellation", "noise-and-background-speech-cancellation"]
        | Omit = omit,
        enable_backchannel: bool | Omit = omit,
        enable_colloquial_model: bool | Omit = omit,
        enable_dnc_detection: bool | Omit = omit,
        enable_dynamic_responsiveness: bool | Omit = omit,
        enable_dynamic_voice_speed: bool | Omit = omit,
        enable_expressive_mode: bool | Omit = omit,
        end_call_after_silence_ms: int | Omit = omit,
        expressive_emotion_tags: List[
            Literal[
                "empathetic",
                "excited",
                "happy",
                "curious",
                "surprised",
                "sigh",
                "clear throat",
                "pause",
                "long pause",
                "emphasis",
            ]
        ]
        | Omit = omit,
        expressive_mode_prompt: Optional[str] | Omit = omit,
        fallback_voice_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        guardrail_config: agent_create_params.GuardrailConfig | Omit = omit,
        handbook_config: agent_create_params.HandbookConfig | Omit = omit,
        interruption_sensitivity: float | Omit = omit,
        is_transfer_agent: bool | Omit = omit,
        ivr_option: Optional[agent_create_params.IvrOption] | Omit = omit,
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
        max_call_duration_ms: int | Omit = omit,
        opt_in_signed_url: bool | Omit = omit,
        pii_config: agent_create_params.PiiConfig | Omit = omit,
        post_call_analysis_data: Optional[Iterable[agent_create_params.PostCallAnalysisData]] | Omit = omit,
        post_call_analysis_model: Optional[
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
        post_session_tools: Optional[Iterable[agent_create_params.PostSessionTool]] | Omit = omit,
        pre_session_tools: Optional[Iterable[agent_create_params.PreSessionTool]] | Omit = omit,
        pronunciation_dictionary: Optional[Iterable[agent_create_params.PronunciationDictionary]] | Omit = omit,
        reminder_max_count: int | Omit = omit,
        reminder_trigger_ms: float | Omit = omit,
        responsiveness: float | Omit = omit,
        ring_duration_ms: int | Omit = omit,
        signed_url_expiration_ms: Optional[int] | Omit = omit,
        stt_mode: Literal["fast", "accurate", "custom"] | Omit = omit,
        timezone: Optional[str] | Omit = omit,
        user_dtmf_options: Optional[agent_create_params.UserDtmfOptions] | Omit = omit,
        version_description: Optional[str] | Omit = omit,
        version_title: Optional[str] | Omit = omit,
        vocab_specialization: Literal["general", "medical"] | Omit = omit,
        voice_model: Optional[
            Literal[
                "eleven_flash_v2",
                "eleven_flash_v2_5",
                "eleven_multilingual_v2",
                "eleven_v3",
                "eleven_v3_conversational",
                "eleven_v4",
                "eleven_v4_turbo",
                "sonic-3",
                "sonic-3-latest",
                "sonic-3.5",
                "sonic-3.6",
                "tts-1",
                "gpt-4o-mini-tts",
                "speech-02-turbo",
                "speech-2.8-turbo",
                "s2-pro",
                "s2.1-pro",
                "drama-3",
                "s3-pro",
                "inworld-tts-2",
                "inworld-tts-2-flash",
            ]
        ]
        | Omit = omit,
        voice_speed: float | Omit = omit,
        voice_temperature: float | Omit = omit,
        voicemail_option: Optional[agent_create_params.VoicemailOption] | Omit = omit,
        volume: float | Omit = omit,
        webhook_events: Optional[
            List[
                Literal[
                    "call_started",
                    "call_ended",
                    "call_analyzed",
                    "transcript_updated",
                    "transfer_started",
                    "transfer_bridged",
                    "transfer_cancelled",
                    "transfer_ended",
                ]
            ]
        ]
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
    ) -> AgentResponse:
        """
        Create a voice agent, for phone and web calls; for chat or SMS use
        create-chat-agent. Create its response engine first, usually a Retell LLM
        (create-retell-llm) or conversation flow (create-conversation-flow), and pass
        its id in `response_engine`. The prompt and the tools used during the
        conversation live on the response engine; the voice (`voice_id`) and call
        settings live on the agent.

        Args:
          response_engine: The Response Engine to attach to the agent. It is used to generate responses for
              the agent. You need to create a Response Engine first before attaching it to an
              agent.

          voice_id: Unique voice id used for the agent. Use a `voice_id` from list-voices, or one
              returned by clone-voice or add-community-voice.

          agent_name: The name of the agent. Only used for your own reference.

          allow_dtmf_interruption: If set to true, DTMF input will interrupt the agent even when
              interruption_sensitivity is 0. Can be overridden per conversation or subagent
              node. Default to false.

          allow_user_dtmf: If set to true, DTMF input will be accepted and processed. If false, any DTMF
              input will be ignored. Default to true.

          ambient_sound: If set, will add ambient environment sound to the call to make experience more
              realistic. Currently supports the following options:

              - `coffee-shop`: Coffee shop ambience with people chatting in background.
                [Listen to Ambience](https://retell-utils-public.s3.us-west-2.amazonaws.com/coffee-shop.wav)
              - `convention-hall`: Convention hall ambience, with some echo and people
                chatting in background.
                [Listen to Ambience](https://retell-utils-public.s3.us-west-2.amazonaws.com/convention-hall.wav)
              - `summer-outdoor`: Summer outdoor ambience with cicada chirping.
                [Listen to Ambience](https://retell-utils-public.s3.us-west-2.amazonaws.com/summer-outdoor.wav)
              - `mountain-outdoor`: Mountain outdoor ambience with birds singing.
                [Listen to Ambience](https://retell-utils-public.s3.us-west-2.amazonaws.com/mountain-outdoor.wav)
              - `static-noise`: Constant static noise.
                [Listen to Ambience](https://retell-utils-public.s3.us-west-2.amazonaws.com/static-noise.wav)
              - `call-center`: Call center work noise.
                [Listen to Ambience](https://retell-utils-public.s3.us-west-2.amazonaws.com/call-center.wav)
              - `custom`: Uploaded audio selected by `custom_ambient_sound_asset_id`, looped
                for the call. Set to `null` to remove ambient sound from this agent.

          ambient_sound_volume: If set, will control the volume of the ambient sound. Value ranging from [0,2].
              Lower value means quieter ambient sound, while higher value means louder ambient
              sound. If unset, default value 1 will apply.

          backchannel_frequency: Only applicable when enable_backchannel is true. Controls how often the agent
              would backchannel when a backchannel is possible. Value ranging from [0,1].
              Lower value means less frequent backchannel, while higher value means more
              frequent backchannel. If unset, default value 0.8 will apply.

          backchannel_words: Only applicable when enable_backchannel is true. A list of words that the agent
              would use as backchannel. If not set, default backchannel words will apply.
              Check out
              [backchannel default words](/agent/interaction-configuration#backchannel) for
              more details. Note that certain voices do not work too well with certain words,
              so it's recommended to experiment before adding any words.

          begin_message_delay_ms: If set, will delay the first message by the specified amount of milliseconds, so
              that it gives user more time to prepare to take the call. Valid range is [0,
              5000]. If not set or set to 0, agent will speak immediately. Only applicable
              when agent speaks first.

          boosted_keywords: Provide a customized list of keywords to bias the transcriber model, so that
              these words are more likely to get transcribed. Commonly used for names, brands,
              street, etc. Entries may reference dynamic variables with `{{variable}}` syntax.

          call_screening_option: If this option is set, the agent prompt will include call screen handling
              instructions for identity and call purpose questions. Set this to null to
              disable call screen prompt instructions.

          contact_memory_config: Contact memory settings for phone calls and SMS chats. Creating an agent
              defaults enable_update to false and enable_read to true. Updates only change the
              supplied flags; omitted flags stay unchanged and an empty object has no effect.
              Set a flag to false to disable it. The configuration cannot be cleared. Existing
              agents without this configuration have both disabled.

          custom_ambient_sound_asset_id: Asset ID of the uploaded background audio. Required when `ambient_sound` is
              `custom`. Must reference an audio asset owned by the organization, uploaded
              through create-asset. Omitted fields preserve the existing selection. Switching
              to a preset or setting `ambient_sound` to null clears this reference.

          custom_stt_config: Custom STT configuration. Only used when stt_mode is set to custom.

          data_storage_retention_days: Number of days to retain call/chat data before automatic deletion. Must be
              between 1 and 730 days. If not set, data is retained forever (no automatic
              deletion).

          data_storage_setting: Granular setting to manage how Retell stores sensitive data (transcripts,
              recordings, logs, etc.). This replaces the deprecated
              `opt_out_sensitive_data_storage` field.

              - `everything`: Store all data including transcripts, recordings, and logs.
              - `everything_except_pii`: Store data without PII when PII is detected.
              - `basic_attributes_only`: Store only basic attributes; no
                transcripts/recordings/logs. If not set, default value of "everything" will
                apply.

          denoising_enhancement_level: Controls the enhancement level for background voice cancellation. Set to 0 to
              bypass background voice cancellation without BVC charges. Value ranging from
              [0,1]. Only applicable when denoising_mode is
              noise-and-background-speech-cancellation. Defaults to 0.8 if no value is
              configured. Set to null to clear the configured value. Omitting this field
              preserves the existing value.

          denoising_mode: If set, determines what denoising mode to use. Use "no-denoise" to bypass all
              audio denoising. Default to noise-cancellation.

          enable_backchannel: Controls whether the agent would backchannel (agent interjects the speaker with
              phrases like "yeah", "uh-huh" to signify interest and engagement). Backchannel
              when enabled tends to show up more in longer user utterances. If not set, agent
              will not backchannel.

          enable_colloquial_model: Whether to rewrite generated responses with the separately billed colloquial
              model. This setting is independent of handbook selection and is not supported
              for speech-to-speech response engines. Defaults to false.

          enable_dnc_detection: If set to true, the agent recognizes requests to stop calling or contacting the
              user, confirms once, and on a clear yes ends the call with disconnection reason
              user_requested_dnc and sets do_not_call to true on the contact for the user's
              phone number. If unset, default value false will apply.

          enable_dynamic_responsiveness: If set to true, the agent will dynamically adjust how quickly it responds based
              on the user's speech rate and past turn-taking behavior in the call. If unset,
              default value false will apply.

          enable_dynamic_voice_speed: If set to true, will enable dynamic voice speed adjustment based on the user's
              speech rate and conversation context. If unset, default value false will apply.

          enable_expressive_mode: Master toggle for expressive mode. When true, the agent may add expressive voice
              tags to the audio it generates. Only applicable for platform voices. If unset,
              defaults to false.

          end_call_after_silence_ms: If users stay silent for a period after agent speech, end the call. The minimum
              value allowed is 10,000 ms (10 s). By default, this is set to 600000 (10 min).

          expressive_emotion_tags: The expressive voice tags Retell pre-teaches the model to use when
              enable_expressive_mode is true. Custom tags defined in the system prompt are
              still allowed. If empty, the agent follows general expressive guidance without a
              fixed tag set.

          expressive_mode_prompt: Custom expressive voice guidance to use instead of the default Retell expressive
              prompt when enable_expressive_mode is true. If omitted or blank, the default
              expressive prompt will be used.

          fallback_voice_ids: When TTS provider for the selected voice is experiencing outages, we would use
              fallback voices listed here for the agent. Voice id and the fallback voice ids
              must be from different TTS providers. The system would go through the list in
              order, if the first one in the list is also having outage, it would use the next
              one. Set to null to remove voice fallback for the agent.

          guardrail_config: Configuration for guardrail checks to detect and prevent prohibited topics in
              agent output and user input.

          handbook_config: Enable and customize handbook prompts. Sending this field replaces the complete
              handbook configuration.

          interruption_sensitivity: Controls how sensitive the agent is to user interruptions. Value ranging from
              [0,1]. Lower value means it will take longer / more words for user to interrupt
              agent, while higher value means it's easier for user to interrupt agent. If
              unset, default value 1 will apply. When this is set to 0, agent would never be
              interrupted.

          is_transfer_agent: Whether to create the agent as a transfer agent for agentic warm transfer. You
              can only set this field when creating the agent. The response engine must also
              be configured for transfer use with is_transfer_llm or is_transfer_cf. Custom
              LLM agents cannot be transfer agents.

          ivr_option: If this option is set, the call will try to detect IVR in the first 3 minutes of
              the call. Actions defined will be applied when the IVR is detected. Set this to
              null to disable IVR detection.

          language: Specifies what language(s) the agent will operate in. Accepts either a single
              locale (e.g. `en-US`) or an array of locales for multilingual agents (e.g.
              `["en-US","es-ES"]`). If unset, defaults to `en-US`.

          max_call_duration_ms: Maximum allowed length for the call, will force end the call if reached. The
              minimum value allowed is 60,000 ms (1 min), and maximum value allowed is
              7,200,000 (2 hours). By default, this is set to 3,600,000 (1 hour).

          opt_in_signed_url: Whether this agent opts in for signed URLs for public logs and recordings. When
              enabled, the generated URLs will include security signatures that restrict
              access and automatically expire after 24 hours.

          pii_config: Configuration for PII scrubbing from transcripts and recordings.

          post_call_analysis_data: Post call analysis data to extract from the call. This data will augment the
              pre-defined variables extracted in the call analysis. This will be available
              after the call ends.

          post_call_analysis_model: The model to use for post call analysis. Defaults to tell-1 when the agent is
              created without one.

          post_session_tools: Integration (Agent Functions) tools run as a dependency graph during teardown,
              after post-call analysis. Each tool can be gated by a condition. On calls the
              graph is stopped after five minutes so teardown can finish. Set to null to
              clear.

          pre_session_tools: Integration (Agent Functions) tools run as a dependency graph during session
              setup, before the agent's first message. Outputs are injected as dynamic
              variables. On calls the graph gets one minute unless an outbound caller will be
              dialed after setup, in which case it gets five minutes. Past that session
              initialization continues and any remaining tools finish in the background, so
              their outputs no longer reach the agent's prompt. Set to null to clear.

          pronunciation_dictionary: A list of words / phrases and their pronunciation to be used to guide the audio
              synthesize for consistent pronunciation. Check the dashboard to see what
              provider supports this feature. Set to null to remove pronunciation dictionary
              from this agent.

          reminder_max_count: If set, controls how many times agent would remind user when user is
              unresponsive. Must be a non negative integer. If unset, default value of 1 will
              apply (remind once). Set to 0 to disable agent from reminding.

          reminder_trigger_ms: If set (in milliseconds), will trigger a reminder to the agent to speak if the
              user has been silent for the specified duration after some agent speech. Must be
              a positive number. If unset, default value of 10000 ms (10 s) will apply.

          responsiveness: Controls how responsive is the agent. Value ranging from [0,1]. Lower value
              means less responsive agent (wait more, respond slower), while higher value
              means faster exchanges (respond when it can). If unset, default value 1 will
              apply.

          ring_duration_ms: If set, the phone ringing will last for the specified amount of milliseconds.
              This applies for both outbound call ringtime, and call transfer ringtime.
              Default to 30000 (30 s). Valid range is [5000, 300000].

          signed_url_expiration_ms: The expiration time for the signed url in milliseconds. Only applicable when
              opt_in_signed_url is true. If not set, default value of 86400000 (24 hours) will
              apply.

          stt_mode: If set, determines whether speech to text should focus on latency or accuracy.
              Default to fast mode. When set to custom, custom_stt_config must be provided.

          timezone: IANA timezone for the agent (e.g. America/New_York). Defaults to
              America/Los_Angeles if not set.

          version_description: Optional description of the agent version. Used for your own reference and
              documentation.

          version_title: Optional title of the agent version. Used for your own reference.

          vocab_specialization: If set, determines the vocabulary set to use for transcription. This setting
              only applies for English agents, for non English agent, this setting is a no-op.
              Default to general.

          voice_model: Select the voice model used for the selected voice. Each provider has a set of
              available voice models. Set to null to remove voice model selection, and default
              ones will apply. Check out dashboard for more details of each voice model.

          voice_speed: Controls speed of voice. Value ranging from [0.5,2]. Lower value means slower
              speech, while higher value means faster speech rate. If unset, default value 1
              will apply.

          voice_temperature: Controls how stable the voice is. Value ranging from [0,2]. Lower value means
              more stable, and higher value means more variant speech generation. Check the
              dashboard to see what provider supports this feature. If unset, default value 1
              will apply.

          voicemail_option: If this option is set, the call will try to detect voicemail in the first 3
              minutes of the call. Actions defined (hangup, or leave a message) will be
              applied when the voicemail is detected. Set this to null to disable voicemail
              detection.

          volume: If set, will control the volume of the agent. Value ranging from [0,2]. Lower
              value means quieter agent speech, while higher value means louder agent speech.
              If unset, default value 1 will apply.

          webhook_events: Which webhook events this agent should receive. If not set, defaults to
              call_started, call_ended, call_analyzed.

          webhook_timeout_ms: The timeout for the webhook in milliseconds. If not set, default value of 10000
              will apply.

          webhook_url: The webhook for agent to listen to call events. See what events it would get at
              [webhook doc](/features/webhook). If set, will binds webhook events for this
              agent to the specified url, and will ignore the account level webhook for this
              agent. Set to `null` to remove webhook url from this agent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/create-agent",
            body=maybe_transform(
                {
                    "response_engine": response_engine,
                    "voice_id": voice_id,
                    "agent_name": agent_name,
                    "allow_dtmf_interruption": allow_dtmf_interruption,
                    "allow_user_dtmf": allow_user_dtmf,
                    "ambient_sound": ambient_sound,
                    "ambient_sound_volume": ambient_sound_volume,
                    "backchannel_frequency": backchannel_frequency,
                    "backchannel_words": backchannel_words,
                    "begin_message_delay_ms": begin_message_delay_ms,
                    "boosted_keywords": boosted_keywords,
                    "call_screening_option": call_screening_option,
                    "contact_memory_config": contact_memory_config,
                    "custom_ambient_sound_asset_id": custom_ambient_sound_asset_id,
                    "custom_stt_config": custom_stt_config,
                    "data_storage_retention_days": data_storage_retention_days,
                    "data_storage_setting": data_storage_setting,
                    "denoising_enhancement_level": denoising_enhancement_level,
                    "denoising_mode": denoising_mode,
                    "enable_backchannel": enable_backchannel,
                    "enable_colloquial_model": enable_colloquial_model,
                    "enable_dnc_detection": enable_dnc_detection,
                    "enable_dynamic_responsiveness": enable_dynamic_responsiveness,
                    "enable_dynamic_voice_speed": enable_dynamic_voice_speed,
                    "enable_expressive_mode": enable_expressive_mode,
                    "end_call_after_silence_ms": end_call_after_silence_ms,
                    "expressive_emotion_tags": expressive_emotion_tags,
                    "expressive_mode_prompt": expressive_mode_prompt,
                    "fallback_voice_ids": fallback_voice_ids,
                    "guardrail_config": guardrail_config,
                    "handbook_config": handbook_config,
                    "interruption_sensitivity": interruption_sensitivity,
                    "is_transfer_agent": is_transfer_agent,
                    "ivr_option": ivr_option,
                    "language": language,
                    "max_call_duration_ms": max_call_duration_ms,
                    "opt_in_signed_url": opt_in_signed_url,
                    "pii_config": pii_config,
                    "post_call_analysis_data": post_call_analysis_data,
                    "post_call_analysis_model": post_call_analysis_model,
                    "post_session_tools": post_session_tools,
                    "pre_session_tools": pre_session_tools,
                    "pronunciation_dictionary": pronunciation_dictionary,
                    "reminder_max_count": reminder_max_count,
                    "reminder_trigger_ms": reminder_trigger_ms,
                    "responsiveness": responsiveness,
                    "ring_duration_ms": ring_duration_ms,
                    "signed_url_expiration_ms": signed_url_expiration_ms,
                    "stt_mode": stt_mode,
                    "timezone": timezone,
                    "user_dtmf_options": user_dtmf_options,
                    "version_description": version_description,
                    "version_title": version_title,
                    "vocab_specialization": vocab_specialization,
                    "voice_model": voice_model,
                    "voice_speed": voice_speed,
                    "voice_temperature": voice_temperature,
                    "voicemail_option": voicemail_option,
                    "volume": volume,
                    "webhook_events": webhook_events,
                    "webhook_timeout_ms": webhook_timeout_ms,
                    "webhook_url": webhook_url,
                },
                agent_create_params.AgentCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AgentResponse,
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
    ) -> AgentResponse:
        """Retrieve details of a voice agent; for chat agents use get-chat-agent.

        Its
        prompt and the tools used during the conversation are on the Retell LLM or
        conversation flow named in `response_engine`; read them with get-retell-llm or
        get-conversation-flow, passing `response_engine.version`.

        Args:
          version: Agent version to retrieve. Accepts a version number from list-agent-versions,
              `latest`, `latest_published` or a version tag. Defaults to the latest version.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return self._get(
            path_template("/get-agent/{agent_id}", agent_id=agent_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=maybe_transform({"version": version}, agent_retrieve_params.AgentRetrieveParams),
            ),
            cast_to=AgentResponse,
        )

    def update(
        self,
        agent_id: str,
        *,
        version: Union[str, int] | Omit = omit,
        agent_name: Optional[str] | Omit = omit,
        allow_dtmf_interruption: bool | Omit = omit,
        allow_user_dtmf: bool | Omit = omit,
        ambient_sound: Optional[
            Literal[
                "coffee-shop",
                "convention-hall",
                "summer-outdoor",
                "mountain-outdoor",
                "static-noise",
                "call-center",
                "custom",
            ]
        ]
        | Omit = omit,
        ambient_sound_volume: float | Omit = omit,
        backchannel_frequency: float | Omit = omit,
        backchannel_words: Optional[SequenceNotStr[str]] | Omit = omit,
        begin_message_delay_ms: int | Omit = omit,
        boosted_keywords: Optional[SequenceNotStr[str]] | Omit = omit,
        call_screening_option: Optional[agent_update_params.CallScreeningOption] | Omit = omit,
        contact_memory_config: agent_update_params.ContactMemoryConfig | Omit = omit,
        custom_ambient_sound_asset_id: Optional[str] | Omit = omit,
        custom_stt_config: Optional[agent_update_params.CustomSttConfig] | Omit = omit,
        data_storage_retention_days: Optional[int] | Omit = omit,
        data_storage_setting: Literal["everything", "everything_except_pii", "basic_attributes_only"] | Omit = omit,
        denoising_enhancement_level: Optional[float] | Omit = omit,
        denoising_mode: Literal["no-denoise", "noise-cancellation", "noise-and-background-speech-cancellation"]
        | Omit = omit,
        enable_backchannel: bool | Omit = omit,
        enable_colloquial_model: bool | Omit = omit,
        enable_dnc_detection: bool | Omit = omit,
        enable_dynamic_responsiveness: bool | Omit = omit,
        enable_dynamic_voice_speed: bool | Omit = omit,
        enable_expressive_mode: bool | Omit = omit,
        end_call_after_silence_ms: int | Omit = omit,
        expressive_emotion_tags: List[
            Literal[
                "empathetic",
                "excited",
                "happy",
                "curious",
                "surprised",
                "sigh",
                "clear throat",
                "pause",
                "long pause",
                "emphasis",
            ]
        ]
        | Omit = omit,
        expressive_mode_prompt: Optional[str] | Omit = omit,
        fallback_voice_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        guardrail_config: agent_update_params.GuardrailConfig | Omit = omit,
        handbook_config: agent_update_params.HandbookConfig | Omit = omit,
        interruption_sensitivity: float | Omit = omit,
        ivr_option: Optional[agent_update_params.IvrOption] | Omit = omit,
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
        max_call_duration_ms: int | Omit = omit,
        opt_in_signed_url: bool | Omit = omit,
        pii_config: agent_update_params.PiiConfig | Omit = omit,
        post_call_analysis_data: Optional[Iterable[agent_update_params.PostCallAnalysisData]] | Omit = omit,
        post_call_analysis_model: Optional[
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
        post_session_tools: Optional[Iterable[agent_update_params.PostSessionTool]] | Omit = omit,
        pre_session_tools: Optional[Iterable[agent_update_params.PreSessionTool]] | Omit = omit,
        pronunciation_dictionary: Optional[Iterable[agent_update_params.PronunciationDictionary]] | Omit = omit,
        reminder_max_count: int | Omit = omit,
        reminder_trigger_ms: float | Omit = omit,
        response_engine: agent_update_params.ResponseEngine | Omit = omit,
        responsiveness: float | Omit = omit,
        ring_duration_ms: int | Omit = omit,
        signed_url_expiration_ms: Optional[int] | Omit = omit,
        stt_mode: Literal["fast", "accurate", "custom"] | Omit = omit,
        timezone: Optional[str] | Omit = omit,
        user_dtmf_options: Optional[agent_update_params.UserDtmfOptions] | Omit = omit,
        version_description: Optional[str] | Omit = omit,
        version_title: Optional[str] | Omit = omit,
        vocab_specialization: Literal["general", "medical"] | Omit = omit,
        voice_id: str | Omit = omit,
        voice_model: Optional[
            Literal[
                "eleven_flash_v2",
                "eleven_flash_v2_5",
                "eleven_multilingual_v2",
                "eleven_v3",
                "eleven_v3_conversational",
                "eleven_v4",
                "eleven_v4_turbo",
                "sonic-3",
                "sonic-3-latest",
                "sonic-3.5",
                "sonic-3.6",
                "tts-1",
                "gpt-4o-mini-tts",
                "speech-02-turbo",
                "speech-2.8-turbo",
                "s2-pro",
                "s2.1-pro",
                "drama-3",
                "s3-pro",
                "inworld-tts-2",
                "inworld-tts-2-flash",
            ]
        ]
        | Omit = omit,
        voice_speed: float | Omit = omit,
        voice_temperature: float | Omit = omit,
        voicemail_option: Optional[agent_update_params.VoicemailOption] | Omit = omit,
        volume: float | Omit = omit,
        webhook_events: Optional[
            List[
                Literal[
                    "call_started",
                    "call_ended",
                    "call_analyzed",
                    "transcript_updated",
                    "transfer_started",
                    "transfer_bridged",
                    "transfer_cancelled",
                    "transfer_ended",
                ]
            ]
        ]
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
    ) -> AgentResponse:
        """
        Update a voice agent's own settings, such as voice, language and webhook; for
        chat agents use update-chat-agent. The prompt and the tools used during the
        conversation live on its response engine; change them with update-retell-llm or
        update-conversation-flow. Without `version` it edits the latest version. A
        published version cannot be edited, so create a new draft with
        create-agent-version first. New calls run the latest version unless the call or
        its number names an agent version, so they pick up the change; calls in progress
        keep the old settings.

        Args:
          version: Agent version to update. Defaults to the latest version.

          agent_name: The name of the agent. Only used for your own reference.

          allow_dtmf_interruption: If set to true, DTMF input will interrupt the agent even when
              interruption_sensitivity is 0. Can be overridden per conversation or subagent
              node. Default to false.

          allow_user_dtmf: If set to true, DTMF input will be accepted and processed. If false, any DTMF
              input will be ignored. Default to true.

          ambient_sound: If set, will add ambient environment sound to the call to make experience more
              realistic. Currently supports the following options:

              - `coffee-shop`: Coffee shop ambience with people chatting in background.
                [Listen to Ambience](https://retell-utils-public.s3.us-west-2.amazonaws.com/coffee-shop.wav)
              - `convention-hall`: Convention hall ambience, with some echo and people
                chatting in background.
                [Listen to Ambience](https://retell-utils-public.s3.us-west-2.amazonaws.com/convention-hall.wav)
              - `summer-outdoor`: Summer outdoor ambience with cicada chirping.
                [Listen to Ambience](https://retell-utils-public.s3.us-west-2.amazonaws.com/summer-outdoor.wav)
              - `mountain-outdoor`: Mountain outdoor ambience with birds singing.
                [Listen to Ambience](https://retell-utils-public.s3.us-west-2.amazonaws.com/mountain-outdoor.wav)
              - `static-noise`: Constant static noise.
                [Listen to Ambience](https://retell-utils-public.s3.us-west-2.amazonaws.com/static-noise.wav)
              - `call-center`: Call center work noise.
                [Listen to Ambience](https://retell-utils-public.s3.us-west-2.amazonaws.com/call-center.wav)
              - `custom`: Uploaded audio selected by `custom_ambient_sound_asset_id`, looped
                for the call. Set to `null` to remove ambient sound from this agent.

          ambient_sound_volume: If set, will control the volume of the ambient sound. Value ranging from [0,2].
              Lower value means quieter ambient sound, while higher value means louder ambient
              sound. If unset, default value 1 will apply.

          backchannel_frequency: Only applicable when enable_backchannel is true. Controls how often the agent
              would backchannel when a backchannel is possible. Value ranging from [0,1].
              Lower value means less frequent backchannel, while higher value means more
              frequent backchannel. If unset, default value 0.8 will apply.

          backchannel_words: Only applicable when enable_backchannel is true. A list of words that the agent
              would use as backchannel. If not set, default backchannel words will apply.
              Check out
              [backchannel default words](/agent/interaction-configuration#backchannel) for
              more details. Note that certain voices do not work too well with certain words,
              so it's recommended to experiment before adding any words.

          begin_message_delay_ms: If set, will delay the first message by the specified amount of milliseconds, so
              that it gives user more time to prepare to take the call. Valid range is [0,
              5000]. If not set or set to 0, agent will speak immediately. Only applicable
              when agent speaks first.

          boosted_keywords: Provide a customized list of keywords to bias the transcriber model, so that
              these words are more likely to get transcribed. Commonly used for names, brands,
              street, etc. Entries may reference dynamic variables with `{{variable}}` syntax.

          call_screening_option: If this option is set, the agent prompt will include call screen handling
              instructions for identity and call purpose questions. Set this to null to
              disable call screen prompt instructions.

          contact_memory_config: Contact memory settings for phone calls and SMS chats. Creating an agent
              defaults enable_update to false and enable_read to true. Updates only change the
              supplied flags; omitted flags stay unchanged and an empty object has no effect.
              Set a flag to false to disable it. The configuration cannot be cleared. Existing
              agents without this configuration have both disabled.

          custom_ambient_sound_asset_id: Asset ID of the uploaded background audio. Required when `ambient_sound` is
              `custom`. Must reference an audio asset owned by the organization, uploaded
              through create-asset. Omitted fields preserve the existing selection. Switching
              to a preset or setting `ambient_sound` to null clears this reference.

          custom_stt_config: Custom STT configuration. Only used when stt_mode is set to custom.

          data_storage_retention_days: Number of days to retain call/chat data before automatic deletion. Must be
              between 1 and 730 days. If not set, data is retained forever (no automatic
              deletion).

          data_storage_setting: Granular setting to manage how Retell stores sensitive data (transcripts,
              recordings, logs, etc.). This replaces the deprecated
              `opt_out_sensitive_data_storage` field.

              - `everything`: Store all data including transcripts, recordings, and logs.
              - `everything_except_pii`: Store data without PII when PII is detected.
              - `basic_attributes_only`: Store only basic attributes; no
                transcripts/recordings/logs. If not set, default value of "everything" will
                apply.

          denoising_enhancement_level: Controls the enhancement level for background voice cancellation. Set to 0 to
              bypass background voice cancellation without BVC charges. Value ranging from
              [0,1]. Only applicable when denoising_mode is
              noise-and-background-speech-cancellation. Defaults to 0.8 if no value is
              configured. Set to null to clear the configured value. Omitting this field
              preserves the existing value.

          denoising_mode: If set, determines what denoising mode to use. Use "no-denoise" to bypass all
              audio denoising. Default to noise-cancellation.

          enable_backchannel: Controls whether the agent would backchannel (agent interjects the speaker with
              phrases like "yeah", "uh-huh" to signify interest and engagement). Backchannel
              when enabled tends to show up more in longer user utterances. If not set, agent
              will not backchannel.

          enable_colloquial_model: Whether to rewrite generated responses with the separately billed colloquial
              model. This setting is independent of handbook selection and is not supported
              for speech-to-speech response engines. Defaults to false.

          enable_dnc_detection: If set to true, the agent recognizes requests to stop calling or contacting the
              user, confirms once, and on a clear yes ends the call with disconnection reason
              user_requested_dnc and sets do_not_call to true on the contact for the user's
              phone number. If unset, default value false will apply.

          enable_dynamic_responsiveness: If set to true, the agent will dynamically adjust how quickly it responds based
              on the user's speech rate and past turn-taking behavior in the call. If unset,
              default value false will apply.

          enable_dynamic_voice_speed: If set to true, will enable dynamic voice speed adjustment based on the user's
              speech rate and conversation context. If unset, default value false will apply.

          enable_expressive_mode: Master toggle for expressive mode. When true, the agent may add expressive voice
              tags to the audio it generates. Only applicable for platform voices. If unset,
              defaults to false.

          end_call_after_silence_ms: If users stay silent for a period after agent speech, end the call. The minimum
              value allowed is 10,000 ms (10 s). By default, this is set to 600000 (10 min).

          expressive_emotion_tags: The expressive voice tags Retell pre-teaches the model to use when
              enable_expressive_mode is true. Custom tags defined in the system prompt are
              still allowed. If empty, the agent follows general expressive guidance without a
              fixed tag set.

          expressive_mode_prompt: Custom expressive voice guidance to use instead of the default Retell expressive
              prompt when enable_expressive_mode is true. If omitted or blank, the default
              expressive prompt will be used.

          fallback_voice_ids: When TTS provider for the selected voice is experiencing outages, we would use
              fallback voices listed here for the agent. Voice id and the fallback voice ids
              must be from different TTS providers. The system would go through the list in
              order, if the first one in the list is also having outage, it would use the next
              one. Set to null to remove voice fallback for the agent.

          guardrail_config: Configuration for guardrail checks to detect and prevent prohibited topics in
              agent output and user input.

          handbook_config: Enable and customize handbook prompts. Sending this field replaces the complete
              handbook configuration.

          interruption_sensitivity: Controls how sensitive the agent is to user interruptions. Value ranging from
              [0,1]. Lower value means it will take longer / more words for user to interrupt
              agent, while higher value means it's easier for user to interrupt agent. If
              unset, default value 1 will apply. When this is set to 0, agent would never be
              interrupted.

          ivr_option: If this option is set, the call will try to detect IVR in the first 3 minutes of
              the call. Actions defined will be applied when the IVR is detected. Set this to
              null to disable IVR detection.

          language: Specifies what language(s) the agent will operate in. Accepts either a single
              locale (e.g. `en-US`) or an array of locales for multilingual agents (e.g.
              `["en-US","es-ES"]`). If unset, defaults to `en-US`.

          max_call_duration_ms: Maximum allowed length for the call, will force end the call if reached. The
              minimum value allowed is 60,000 ms (1 min), and maximum value allowed is
              7,200,000 (2 hours). By default, this is set to 3,600,000 (1 hour).

          opt_in_signed_url: Whether this agent opts in for signed URLs for public logs and recordings. When
              enabled, the generated URLs will include security signatures that restrict
              access and automatically expire after 24 hours.

          pii_config: Configuration for PII scrubbing from transcripts and recordings.

          post_call_analysis_data: Post call analysis data to extract from the call. This data will augment the
              pre-defined variables extracted in the call analysis. This will be available
              after the call ends.

          post_call_analysis_model: The model to use for post call analysis. Defaults to tell-1 when the agent is
              created without one.

          post_session_tools: Integration (Agent Functions) tools run as a dependency graph during teardown,
              after post-call analysis. Each tool can be gated by a condition. On calls the
              graph is stopped after five minutes so teardown can finish. Set to null to
              clear.

          pre_session_tools: Integration (Agent Functions) tools run as a dependency graph during session
              setup, before the agent's first message. Outputs are injected as dynamic
              variables. On calls the graph gets one minute unless an outbound caller will be
              dialed after setup, in which case it gets five minutes. Past that session
              initialization continues and any remaining tools finish in the background, so
              their outputs no longer reach the agent's prompt. Set to null to clear.

          pronunciation_dictionary: A list of words / phrases and their pronunciation to be used to guide the audio
              synthesize for consistent pronunciation. Check the dashboard to see what
              provider supports this feature. Set to null to remove pronunciation dictionary
              from this agent.

          reminder_max_count: If set, controls how many times agent would remind user when user is
              unresponsive. Must be a non negative integer. If unset, default value of 1 will
              apply (remind once). Set to 0 to disable agent from reminding.

          reminder_trigger_ms: If set (in milliseconds), will trigger a reminder to the agent to speak if the
              user has been silent for the specified duration after some agent speech. Must be
              a positive number. If unset, default value of 10000 ms (10 s) will apply.

          response_engine: The Response Engine to attach to the agent. It is used to generate responses for
              the agent. You need to create a Response Engine first before attaching it to an
              agent.

          responsiveness: Controls how responsive is the agent. Value ranging from [0,1]. Lower value
              means less responsive agent (wait more, respond slower), while higher value
              means faster exchanges (respond when it can). If unset, default value 1 will
              apply.

          ring_duration_ms: If set, the phone ringing will last for the specified amount of milliseconds.
              This applies for both outbound call ringtime, and call transfer ringtime.
              Default to 30000 (30 s). Valid range is [5000, 300000].

          signed_url_expiration_ms: The expiration time for the signed url in milliseconds. Only applicable when
              opt_in_signed_url is true. If not set, default value of 86400000 (24 hours) will
              apply.

          stt_mode: If set, determines whether speech to text should focus on latency or accuracy.
              Default to fast mode. When set to custom, custom_stt_config must be provided.

          timezone: IANA timezone for the agent (e.g. America/New_York). Defaults to
              America/Los_Angeles if not set.

          version_description: Optional description of the agent version. Used for your own reference and
              documentation.

          version_title: Optional title of the agent version. Used for your own reference.

          vocab_specialization: If set, determines the vocabulary set to use for transcription. This setting
              only applies for English agents, for non English agent, this setting is a no-op.
              Default to general.

          voice_id: Unique voice id used for the agent. Use a `voice_id` from list-voices, or one
              returned by clone-voice or add-community-voice.

          voice_model: Select the voice model used for the selected voice. Each provider has a set of
              available voice models. Set to null to remove voice model selection, and default
              ones will apply. Check out dashboard for more details of each voice model.

          voice_speed: Controls speed of voice. Value ranging from [0.5,2]. Lower value means slower
              speech, while higher value means faster speech rate. If unset, default value 1
              will apply.

          voice_temperature: Controls how stable the voice is. Value ranging from [0,2]. Lower value means
              more stable, and higher value means more variant speech generation. Check the
              dashboard to see what provider supports this feature. If unset, default value 1
              will apply.

          voicemail_option: If this option is set, the call will try to detect voicemail in the first 3
              minutes of the call. Actions defined (hangup, or leave a message) will be
              applied when the voicemail is detected. Set this to null to disable voicemail
              detection.

          volume: If set, will control the volume of the agent. Value ranging from [0,2]. Lower
              value means quieter agent speech, while higher value means louder agent speech.
              If unset, default value 1 will apply.

          webhook_events: Which webhook events this agent should receive. If not set, defaults to
              call_started, call_ended, call_analyzed.

          webhook_timeout_ms: The timeout for the webhook in milliseconds. If not set, default value of 10000
              will apply.

          webhook_url: The webhook for agent to listen to call events. See what events it would get at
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
            path_template("/update-agent/{agent_id}", agent_id=agent_id),
            body=maybe_transform(
                {
                    "agent_name": agent_name,
                    "allow_dtmf_interruption": allow_dtmf_interruption,
                    "allow_user_dtmf": allow_user_dtmf,
                    "ambient_sound": ambient_sound,
                    "ambient_sound_volume": ambient_sound_volume,
                    "backchannel_frequency": backchannel_frequency,
                    "backchannel_words": backchannel_words,
                    "begin_message_delay_ms": begin_message_delay_ms,
                    "boosted_keywords": boosted_keywords,
                    "call_screening_option": call_screening_option,
                    "contact_memory_config": contact_memory_config,
                    "custom_ambient_sound_asset_id": custom_ambient_sound_asset_id,
                    "custom_stt_config": custom_stt_config,
                    "data_storage_retention_days": data_storage_retention_days,
                    "data_storage_setting": data_storage_setting,
                    "denoising_enhancement_level": denoising_enhancement_level,
                    "denoising_mode": denoising_mode,
                    "enable_backchannel": enable_backchannel,
                    "enable_colloquial_model": enable_colloquial_model,
                    "enable_dnc_detection": enable_dnc_detection,
                    "enable_dynamic_responsiveness": enable_dynamic_responsiveness,
                    "enable_dynamic_voice_speed": enable_dynamic_voice_speed,
                    "enable_expressive_mode": enable_expressive_mode,
                    "end_call_after_silence_ms": end_call_after_silence_ms,
                    "expressive_emotion_tags": expressive_emotion_tags,
                    "expressive_mode_prompt": expressive_mode_prompt,
                    "fallback_voice_ids": fallback_voice_ids,
                    "guardrail_config": guardrail_config,
                    "handbook_config": handbook_config,
                    "interruption_sensitivity": interruption_sensitivity,
                    "ivr_option": ivr_option,
                    "language": language,
                    "max_call_duration_ms": max_call_duration_ms,
                    "opt_in_signed_url": opt_in_signed_url,
                    "pii_config": pii_config,
                    "post_call_analysis_data": post_call_analysis_data,
                    "post_call_analysis_model": post_call_analysis_model,
                    "post_session_tools": post_session_tools,
                    "pre_session_tools": pre_session_tools,
                    "pronunciation_dictionary": pronunciation_dictionary,
                    "reminder_max_count": reminder_max_count,
                    "reminder_trigger_ms": reminder_trigger_ms,
                    "response_engine": response_engine,
                    "responsiveness": responsiveness,
                    "ring_duration_ms": ring_duration_ms,
                    "signed_url_expiration_ms": signed_url_expiration_ms,
                    "stt_mode": stt_mode,
                    "timezone": timezone,
                    "user_dtmf_options": user_dtmf_options,
                    "version_description": version_description,
                    "version_title": version_title,
                    "vocab_specialization": vocab_specialization,
                    "voice_id": voice_id,
                    "voice_model": voice_model,
                    "voice_speed": voice_speed,
                    "voice_temperature": voice_temperature,
                    "voicemail_option": voicemail_option,
                    "volume": volume,
                    "webhook_events": webhook_events,
                    "webhook_timeout_ms": webhook_timeout_ms,
                    "webhook_url": webhook_url,
                },
                agent_update_params.AgentUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=maybe_transform({"version": version}, agent_update_params.AgentUpdateParams),
            ),
            cast_to=AgentResponse,
        )

    def list(
        self,
        *,
        limit: int | Omit = omit,
        pagination_key: str | Omit = omit,
        sort_order: Literal["ascending", "descending"] | Omit = omit,
        filter_criteria: agent_list_params.FilterCriteria | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AgentListResponse:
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
            body=maybe_transform({"filter_criteria": filter_criteria}, agent_list_params.AgentListParams),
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
                    agent_list_params.AgentListParams,
                ),
            ),
            cast_to=AgentListResponse,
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
        Delete an existing agent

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
            path_template("/delete-agent/{agent_id}", agent_id=agent_id),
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
    ) -> AgentCreateVersionResponse:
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
            AgentCreateVersionResponse,
            self._post(
                path_template("/create-agent-version/{agent_id}", agent_id=agent_id),
                body=maybe_transform(
                    {"base_version": base_version}, agent_create_version_params.AgentCreateVersionParams
                ),
                options=make_request_options(
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    max_retries=max_retries,
                ),
                cast_to=cast(
                    Any, AgentCreateVersionResponse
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
                query=maybe_transform({"version": version}, agent_delete_version_params.AgentDeleteVersionParams),
            ),
            cast_to=NoneType,
        )

    def get_handbook_presets(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AgentGetHandbookPresetsResponse:
        """Retrieve all Retell-provided handbook prompts."""
        return self._get(
            "/get-handbook-presets",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AgentGetHandbookPresetsResponse,
        )

    def get_root(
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
    ) -> AgentRootResponse:
        """
        Get the settings and status that apply to all versions of an agent, such as its
        environment tags.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return self._get(
            path_template("/get-agent-root/{agent_id}", agent_id=agent_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AgentRootResponse,
        )

    def list_versions(
        self,
        agent_id: str,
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
    ) -> AgentListVersionsResponse:
        """
        List stored versions of a voice or chat agent with pagination.

        Args:
          limit: Maximum number of items to return.

          pagination_key: Pagination key for fetching the next page.

          sort_order: Sort order for results.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return self._get(
            path_template("/list-agent-versions/{agent_id}", agent_id=agent_id),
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
                    agent_list_versions_params.AgentListVersionsParams,
                ),
            ),
            cast_to=AgentListVersionsResponse,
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
                agent_publish_params.AgentPublishParams,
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

    def repair(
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
    ) -> AgentRepairResponse:
        """
        Remove references to resources that no longer exist in your workspace from an
        agent draft version and its response engine — tools whose app connection has
        been deleted, unknown knowledge bases, and deleted shared components — and remap
        voices that are no longer accessible to a default voice. If the agent's response
        engine version has been published, the engine is left untouched and only
        agent-level references are repaired. Repairing an agent with nothing to fix is a
        no-op.

        Args:
          version: Optional version of the agent to repair. Default to latest version. Published
              versions are immutable and cannot be repaired.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return cast(
            AgentRepairResponse,
            self._post(
                path_template("/repair-agent/{agent_id}", agent_id=agent_id),
                options=make_request_options(
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    max_retries=max_retries,
                    query=maybe_transform({"version": version}, agent_repair_params.AgentRepairParams),
                ),
                cast_to=cast(
                    Any, AgentRepairResponse
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    def update_root(
        self,
        agent_id: str,
        *,
        tags: agent_update_root_params.Tags | Omit = omit,
        if_match: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AgentRootResponse:
        """
        Change settings that apply to all versions of an agent, such as its environment
        tags.

        Args:
          tags: Environment tags to add, change, or delete, keyed by tag name. Set a tag to an
              object to add or change it, or to null to delete it. Tags you leave out stay as
              they are. The prod and staging tags cannot be deleted. An agent can have up to
              10 tags. Tag names must be 1-20 characters, start with a lowercase letter, use
              only lowercase letters, digits, underscores, or hyphens, and cannot be "latest",
              "latest_published", or "v" followed only by digits, such as "v2".

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        extra_headers = {**strip_not_given({"If-Match": if_match}), **(extra_headers or {})}
        return self._patch(
            path_template("/update-agent-root/{agent_id}", agent_id=agent_id),
            body=maybe_transform({"tags": tags}, agent_update_root_params.AgentUpdateRootParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AgentRootResponse,
        )


class AsyncAgentResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncAgentResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncAgentResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAgentResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#with_streaming_response
        """
        return AsyncAgentResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        response_engine: agent_create_params.ResponseEngine,
        voice_id: str,
        agent_name: Optional[str] | Omit = omit,
        allow_dtmf_interruption: bool | Omit = omit,
        allow_user_dtmf: bool | Omit = omit,
        ambient_sound: Optional[
            Literal[
                "coffee-shop",
                "convention-hall",
                "summer-outdoor",
                "mountain-outdoor",
                "static-noise",
                "call-center",
                "custom",
            ]
        ]
        | Omit = omit,
        ambient_sound_volume: float | Omit = omit,
        backchannel_frequency: float | Omit = omit,
        backchannel_words: Optional[SequenceNotStr[str]] | Omit = omit,
        begin_message_delay_ms: int | Omit = omit,
        boosted_keywords: Optional[SequenceNotStr[str]] | Omit = omit,
        call_screening_option: Optional[agent_create_params.CallScreeningOption] | Omit = omit,
        contact_memory_config: agent_create_params.ContactMemoryConfig | Omit = omit,
        custom_ambient_sound_asset_id: Optional[str] | Omit = omit,
        custom_stt_config: Optional[agent_create_params.CustomSttConfig] | Omit = omit,
        data_storage_retention_days: Optional[int] | Omit = omit,
        data_storage_setting: Literal["everything", "everything_except_pii", "basic_attributes_only"] | Omit = omit,
        denoising_enhancement_level: Optional[float] | Omit = omit,
        denoising_mode: Literal["no-denoise", "noise-cancellation", "noise-and-background-speech-cancellation"]
        | Omit = omit,
        enable_backchannel: bool | Omit = omit,
        enable_colloquial_model: bool | Omit = omit,
        enable_dnc_detection: bool | Omit = omit,
        enable_dynamic_responsiveness: bool | Omit = omit,
        enable_dynamic_voice_speed: bool | Omit = omit,
        enable_expressive_mode: bool | Omit = omit,
        end_call_after_silence_ms: int | Omit = omit,
        expressive_emotion_tags: List[
            Literal[
                "empathetic",
                "excited",
                "happy",
                "curious",
                "surprised",
                "sigh",
                "clear throat",
                "pause",
                "long pause",
                "emphasis",
            ]
        ]
        | Omit = omit,
        expressive_mode_prompt: Optional[str] | Omit = omit,
        fallback_voice_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        guardrail_config: agent_create_params.GuardrailConfig | Omit = omit,
        handbook_config: agent_create_params.HandbookConfig | Omit = omit,
        interruption_sensitivity: float | Omit = omit,
        is_transfer_agent: bool | Omit = omit,
        ivr_option: Optional[agent_create_params.IvrOption] | Omit = omit,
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
        max_call_duration_ms: int | Omit = omit,
        opt_in_signed_url: bool | Omit = omit,
        pii_config: agent_create_params.PiiConfig | Omit = omit,
        post_call_analysis_data: Optional[Iterable[agent_create_params.PostCallAnalysisData]] | Omit = omit,
        post_call_analysis_model: Optional[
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
        post_session_tools: Optional[Iterable[agent_create_params.PostSessionTool]] | Omit = omit,
        pre_session_tools: Optional[Iterable[agent_create_params.PreSessionTool]] | Omit = omit,
        pronunciation_dictionary: Optional[Iterable[agent_create_params.PronunciationDictionary]] | Omit = omit,
        reminder_max_count: int | Omit = omit,
        reminder_trigger_ms: float | Omit = omit,
        responsiveness: float | Omit = omit,
        ring_duration_ms: int | Omit = omit,
        signed_url_expiration_ms: Optional[int] | Omit = omit,
        stt_mode: Literal["fast", "accurate", "custom"] | Omit = omit,
        timezone: Optional[str] | Omit = omit,
        user_dtmf_options: Optional[agent_create_params.UserDtmfOptions] | Omit = omit,
        version_description: Optional[str] | Omit = omit,
        version_title: Optional[str] | Omit = omit,
        vocab_specialization: Literal["general", "medical"] | Omit = omit,
        voice_model: Optional[
            Literal[
                "eleven_flash_v2",
                "eleven_flash_v2_5",
                "eleven_multilingual_v2",
                "eleven_v3",
                "eleven_v3_conversational",
                "eleven_v4",
                "eleven_v4_turbo",
                "sonic-3",
                "sonic-3-latest",
                "sonic-3.5",
                "sonic-3.6",
                "tts-1",
                "gpt-4o-mini-tts",
                "speech-02-turbo",
                "speech-2.8-turbo",
                "s2-pro",
                "s2.1-pro",
                "drama-3",
                "s3-pro",
                "inworld-tts-2",
                "inworld-tts-2-flash",
            ]
        ]
        | Omit = omit,
        voice_speed: float | Omit = omit,
        voice_temperature: float | Omit = omit,
        voicemail_option: Optional[agent_create_params.VoicemailOption] | Omit = omit,
        volume: float | Omit = omit,
        webhook_events: Optional[
            List[
                Literal[
                    "call_started",
                    "call_ended",
                    "call_analyzed",
                    "transcript_updated",
                    "transfer_started",
                    "transfer_bridged",
                    "transfer_cancelled",
                    "transfer_ended",
                ]
            ]
        ]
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
    ) -> AgentResponse:
        """
        Create a voice agent, for phone and web calls; for chat or SMS use
        create-chat-agent. Create its response engine first, usually a Retell LLM
        (create-retell-llm) or conversation flow (create-conversation-flow), and pass
        its id in `response_engine`. The prompt and the tools used during the
        conversation live on the response engine; the voice (`voice_id`) and call
        settings live on the agent.

        Args:
          response_engine: The Response Engine to attach to the agent. It is used to generate responses for
              the agent. You need to create a Response Engine first before attaching it to an
              agent.

          voice_id: Unique voice id used for the agent. Use a `voice_id` from list-voices, or one
              returned by clone-voice or add-community-voice.

          agent_name: The name of the agent. Only used for your own reference.

          allow_dtmf_interruption: If set to true, DTMF input will interrupt the agent even when
              interruption_sensitivity is 0. Can be overridden per conversation or subagent
              node. Default to false.

          allow_user_dtmf: If set to true, DTMF input will be accepted and processed. If false, any DTMF
              input will be ignored. Default to true.

          ambient_sound: If set, will add ambient environment sound to the call to make experience more
              realistic. Currently supports the following options:

              - `coffee-shop`: Coffee shop ambience with people chatting in background.
                [Listen to Ambience](https://retell-utils-public.s3.us-west-2.amazonaws.com/coffee-shop.wav)
              - `convention-hall`: Convention hall ambience, with some echo and people
                chatting in background.
                [Listen to Ambience](https://retell-utils-public.s3.us-west-2.amazonaws.com/convention-hall.wav)
              - `summer-outdoor`: Summer outdoor ambience with cicada chirping.
                [Listen to Ambience](https://retell-utils-public.s3.us-west-2.amazonaws.com/summer-outdoor.wav)
              - `mountain-outdoor`: Mountain outdoor ambience with birds singing.
                [Listen to Ambience](https://retell-utils-public.s3.us-west-2.amazonaws.com/mountain-outdoor.wav)
              - `static-noise`: Constant static noise.
                [Listen to Ambience](https://retell-utils-public.s3.us-west-2.amazonaws.com/static-noise.wav)
              - `call-center`: Call center work noise.
                [Listen to Ambience](https://retell-utils-public.s3.us-west-2.amazonaws.com/call-center.wav)
              - `custom`: Uploaded audio selected by `custom_ambient_sound_asset_id`, looped
                for the call. Set to `null` to remove ambient sound from this agent.

          ambient_sound_volume: If set, will control the volume of the ambient sound. Value ranging from [0,2].
              Lower value means quieter ambient sound, while higher value means louder ambient
              sound. If unset, default value 1 will apply.

          backchannel_frequency: Only applicable when enable_backchannel is true. Controls how often the agent
              would backchannel when a backchannel is possible. Value ranging from [0,1].
              Lower value means less frequent backchannel, while higher value means more
              frequent backchannel. If unset, default value 0.8 will apply.

          backchannel_words: Only applicable when enable_backchannel is true. A list of words that the agent
              would use as backchannel. If not set, default backchannel words will apply.
              Check out
              [backchannel default words](/agent/interaction-configuration#backchannel) for
              more details. Note that certain voices do not work too well with certain words,
              so it's recommended to experiment before adding any words.

          begin_message_delay_ms: If set, will delay the first message by the specified amount of milliseconds, so
              that it gives user more time to prepare to take the call. Valid range is [0,
              5000]. If not set or set to 0, agent will speak immediately. Only applicable
              when agent speaks first.

          boosted_keywords: Provide a customized list of keywords to bias the transcriber model, so that
              these words are more likely to get transcribed. Commonly used for names, brands,
              street, etc. Entries may reference dynamic variables with `{{variable}}` syntax.

          call_screening_option: If this option is set, the agent prompt will include call screen handling
              instructions for identity and call purpose questions. Set this to null to
              disable call screen prompt instructions.

          contact_memory_config: Contact memory settings for phone calls and SMS chats. Creating an agent
              defaults enable_update to false and enable_read to true. Updates only change the
              supplied flags; omitted flags stay unchanged and an empty object has no effect.
              Set a flag to false to disable it. The configuration cannot be cleared. Existing
              agents without this configuration have both disabled.

          custom_ambient_sound_asset_id: Asset ID of the uploaded background audio. Required when `ambient_sound` is
              `custom`. Must reference an audio asset owned by the organization, uploaded
              through create-asset. Omitted fields preserve the existing selection. Switching
              to a preset or setting `ambient_sound` to null clears this reference.

          custom_stt_config: Custom STT configuration. Only used when stt_mode is set to custom.

          data_storage_retention_days: Number of days to retain call/chat data before automatic deletion. Must be
              between 1 and 730 days. If not set, data is retained forever (no automatic
              deletion).

          data_storage_setting: Granular setting to manage how Retell stores sensitive data (transcripts,
              recordings, logs, etc.). This replaces the deprecated
              `opt_out_sensitive_data_storage` field.

              - `everything`: Store all data including transcripts, recordings, and logs.
              - `everything_except_pii`: Store data without PII when PII is detected.
              - `basic_attributes_only`: Store only basic attributes; no
                transcripts/recordings/logs. If not set, default value of "everything" will
                apply.

          denoising_enhancement_level: Controls the enhancement level for background voice cancellation. Set to 0 to
              bypass background voice cancellation without BVC charges. Value ranging from
              [0,1]. Only applicable when denoising_mode is
              noise-and-background-speech-cancellation. Defaults to 0.8 if no value is
              configured. Set to null to clear the configured value. Omitting this field
              preserves the existing value.

          denoising_mode: If set, determines what denoising mode to use. Use "no-denoise" to bypass all
              audio denoising. Default to noise-cancellation.

          enable_backchannel: Controls whether the agent would backchannel (agent interjects the speaker with
              phrases like "yeah", "uh-huh" to signify interest and engagement). Backchannel
              when enabled tends to show up more in longer user utterances. If not set, agent
              will not backchannel.

          enable_colloquial_model: Whether to rewrite generated responses with the separately billed colloquial
              model. This setting is independent of handbook selection and is not supported
              for speech-to-speech response engines. Defaults to false.

          enable_dnc_detection: If set to true, the agent recognizes requests to stop calling or contacting the
              user, confirms once, and on a clear yes ends the call with disconnection reason
              user_requested_dnc and sets do_not_call to true on the contact for the user's
              phone number. If unset, default value false will apply.

          enable_dynamic_responsiveness: If set to true, the agent will dynamically adjust how quickly it responds based
              on the user's speech rate and past turn-taking behavior in the call. If unset,
              default value false will apply.

          enable_dynamic_voice_speed: If set to true, will enable dynamic voice speed adjustment based on the user's
              speech rate and conversation context. If unset, default value false will apply.

          enable_expressive_mode: Master toggle for expressive mode. When true, the agent may add expressive voice
              tags to the audio it generates. Only applicable for platform voices. If unset,
              defaults to false.

          end_call_after_silence_ms: If users stay silent for a period after agent speech, end the call. The minimum
              value allowed is 10,000 ms (10 s). By default, this is set to 600000 (10 min).

          expressive_emotion_tags: The expressive voice tags Retell pre-teaches the model to use when
              enable_expressive_mode is true. Custom tags defined in the system prompt are
              still allowed. If empty, the agent follows general expressive guidance without a
              fixed tag set.

          expressive_mode_prompt: Custom expressive voice guidance to use instead of the default Retell expressive
              prompt when enable_expressive_mode is true. If omitted or blank, the default
              expressive prompt will be used.

          fallback_voice_ids: When TTS provider for the selected voice is experiencing outages, we would use
              fallback voices listed here for the agent. Voice id and the fallback voice ids
              must be from different TTS providers. The system would go through the list in
              order, if the first one in the list is also having outage, it would use the next
              one. Set to null to remove voice fallback for the agent.

          guardrail_config: Configuration for guardrail checks to detect and prevent prohibited topics in
              agent output and user input.

          handbook_config: Enable and customize handbook prompts. Sending this field replaces the complete
              handbook configuration.

          interruption_sensitivity: Controls how sensitive the agent is to user interruptions. Value ranging from
              [0,1]. Lower value means it will take longer / more words for user to interrupt
              agent, while higher value means it's easier for user to interrupt agent. If
              unset, default value 1 will apply. When this is set to 0, agent would never be
              interrupted.

          is_transfer_agent: Whether to create the agent as a transfer agent for agentic warm transfer. You
              can only set this field when creating the agent. The response engine must also
              be configured for transfer use with is_transfer_llm or is_transfer_cf. Custom
              LLM agents cannot be transfer agents.

          ivr_option: If this option is set, the call will try to detect IVR in the first 3 minutes of
              the call. Actions defined will be applied when the IVR is detected. Set this to
              null to disable IVR detection.

          language: Specifies what language(s) the agent will operate in. Accepts either a single
              locale (e.g. `en-US`) or an array of locales for multilingual agents (e.g.
              `["en-US","es-ES"]`). If unset, defaults to `en-US`.

          max_call_duration_ms: Maximum allowed length for the call, will force end the call if reached. The
              minimum value allowed is 60,000 ms (1 min), and maximum value allowed is
              7,200,000 (2 hours). By default, this is set to 3,600,000 (1 hour).

          opt_in_signed_url: Whether this agent opts in for signed URLs for public logs and recordings. When
              enabled, the generated URLs will include security signatures that restrict
              access and automatically expire after 24 hours.

          pii_config: Configuration for PII scrubbing from transcripts and recordings.

          post_call_analysis_data: Post call analysis data to extract from the call. This data will augment the
              pre-defined variables extracted in the call analysis. This will be available
              after the call ends.

          post_call_analysis_model: The model to use for post call analysis. Defaults to tell-1 when the agent is
              created without one.

          post_session_tools: Integration (Agent Functions) tools run as a dependency graph during teardown,
              after post-call analysis. Each tool can be gated by a condition. On calls the
              graph is stopped after five minutes so teardown can finish. Set to null to
              clear.

          pre_session_tools: Integration (Agent Functions) tools run as a dependency graph during session
              setup, before the agent's first message. Outputs are injected as dynamic
              variables. On calls the graph gets one minute unless an outbound caller will be
              dialed after setup, in which case it gets five minutes. Past that session
              initialization continues and any remaining tools finish in the background, so
              their outputs no longer reach the agent's prompt. Set to null to clear.

          pronunciation_dictionary: A list of words / phrases and their pronunciation to be used to guide the audio
              synthesize for consistent pronunciation. Check the dashboard to see what
              provider supports this feature. Set to null to remove pronunciation dictionary
              from this agent.

          reminder_max_count: If set, controls how many times agent would remind user when user is
              unresponsive. Must be a non negative integer. If unset, default value of 1 will
              apply (remind once). Set to 0 to disable agent from reminding.

          reminder_trigger_ms: If set (in milliseconds), will trigger a reminder to the agent to speak if the
              user has been silent for the specified duration after some agent speech. Must be
              a positive number. If unset, default value of 10000 ms (10 s) will apply.

          responsiveness: Controls how responsive is the agent. Value ranging from [0,1]. Lower value
              means less responsive agent (wait more, respond slower), while higher value
              means faster exchanges (respond when it can). If unset, default value 1 will
              apply.

          ring_duration_ms: If set, the phone ringing will last for the specified amount of milliseconds.
              This applies for both outbound call ringtime, and call transfer ringtime.
              Default to 30000 (30 s). Valid range is [5000, 300000].

          signed_url_expiration_ms: The expiration time for the signed url in milliseconds. Only applicable when
              opt_in_signed_url is true. If not set, default value of 86400000 (24 hours) will
              apply.

          stt_mode: If set, determines whether speech to text should focus on latency or accuracy.
              Default to fast mode. When set to custom, custom_stt_config must be provided.

          timezone: IANA timezone for the agent (e.g. America/New_York). Defaults to
              America/Los_Angeles if not set.

          version_description: Optional description of the agent version. Used for your own reference and
              documentation.

          version_title: Optional title of the agent version. Used for your own reference.

          vocab_specialization: If set, determines the vocabulary set to use for transcription. This setting
              only applies for English agents, for non English agent, this setting is a no-op.
              Default to general.

          voice_model: Select the voice model used for the selected voice. Each provider has a set of
              available voice models. Set to null to remove voice model selection, and default
              ones will apply. Check out dashboard for more details of each voice model.

          voice_speed: Controls speed of voice. Value ranging from [0.5,2]. Lower value means slower
              speech, while higher value means faster speech rate. If unset, default value 1
              will apply.

          voice_temperature: Controls how stable the voice is. Value ranging from [0,2]. Lower value means
              more stable, and higher value means more variant speech generation. Check the
              dashboard to see what provider supports this feature. If unset, default value 1
              will apply.

          voicemail_option: If this option is set, the call will try to detect voicemail in the first 3
              minutes of the call. Actions defined (hangup, or leave a message) will be
              applied when the voicemail is detected. Set this to null to disable voicemail
              detection.

          volume: If set, will control the volume of the agent. Value ranging from [0,2]. Lower
              value means quieter agent speech, while higher value means louder agent speech.
              If unset, default value 1 will apply.

          webhook_events: Which webhook events this agent should receive. If not set, defaults to
              call_started, call_ended, call_analyzed.

          webhook_timeout_ms: The timeout for the webhook in milliseconds. If not set, default value of 10000
              will apply.

          webhook_url: The webhook for agent to listen to call events. See what events it would get at
              [webhook doc](/features/webhook). If set, will binds webhook events for this
              agent to the specified url, and will ignore the account level webhook for this
              agent. Set to `null` to remove webhook url from this agent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/create-agent",
            body=await async_maybe_transform(
                {
                    "response_engine": response_engine,
                    "voice_id": voice_id,
                    "agent_name": agent_name,
                    "allow_dtmf_interruption": allow_dtmf_interruption,
                    "allow_user_dtmf": allow_user_dtmf,
                    "ambient_sound": ambient_sound,
                    "ambient_sound_volume": ambient_sound_volume,
                    "backchannel_frequency": backchannel_frequency,
                    "backchannel_words": backchannel_words,
                    "begin_message_delay_ms": begin_message_delay_ms,
                    "boosted_keywords": boosted_keywords,
                    "call_screening_option": call_screening_option,
                    "contact_memory_config": contact_memory_config,
                    "custom_ambient_sound_asset_id": custom_ambient_sound_asset_id,
                    "custom_stt_config": custom_stt_config,
                    "data_storage_retention_days": data_storage_retention_days,
                    "data_storage_setting": data_storage_setting,
                    "denoising_enhancement_level": denoising_enhancement_level,
                    "denoising_mode": denoising_mode,
                    "enable_backchannel": enable_backchannel,
                    "enable_colloquial_model": enable_colloquial_model,
                    "enable_dnc_detection": enable_dnc_detection,
                    "enable_dynamic_responsiveness": enable_dynamic_responsiveness,
                    "enable_dynamic_voice_speed": enable_dynamic_voice_speed,
                    "enable_expressive_mode": enable_expressive_mode,
                    "end_call_after_silence_ms": end_call_after_silence_ms,
                    "expressive_emotion_tags": expressive_emotion_tags,
                    "expressive_mode_prompt": expressive_mode_prompt,
                    "fallback_voice_ids": fallback_voice_ids,
                    "guardrail_config": guardrail_config,
                    "handbook_config": handbook_config,
                    "interruption_sensitivity": interruption_sensitivity,
                    "is_transfer_agent": is_transfer_agent,
                    "ivr_option": ivr_option,
                    "language": language,
                    "max_call_duration_ms": max_call_duration_ms,
                    "opt_in_signed_url": opt_in_signed_url,
                    "pii_config": pii_config,
                    "post_call_analysis_data": post_call_analysis_data,
                    "post_call_analysis_model": post_call_analysis_model,
                    "post_session_tools": post_session_tools,
                    "pre_session_tools": pre_session_tools,
                    "pronunciation_dictionary": pronunciation_dictionary,
                    "reminder_max_count": reminder_max_count,
                    "reminder_trigger_ms": reminder_trigger_ms,
                    "responsiveness": responsiveness,
                    "ring_duration_ms": ring_duration_ms,
                    "signed_url_expiration_ms": signed_url_expiration_ms,
                    "stt_mode": stt_mode,
                    "timezone": timezone,
                    "user_dtmf_options": user_dtmf_options,
                    "version_description": version_description,
                    "version_title": version_title,
                    "vocab_specialization": vocab_specialization,
                    "voice_model": voice_model,
                    "voice_speed": voice_speed,
                    "voice_temperature": voice_temperature,
                    "voicemail_option": voicemail_option,
                    "volume": volume,
                    "webhook_events": webhook_events,
                    "webhook_timeout_ms": webhook_timeout_ms,
                    "webhook_url": webhook_url,
                },
                agent_create_params.AgentCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AgentResponse,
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
    ) -> AgentResponse:
        """Retrieve details of a voice agent; for chat agents use get-chat-agent.

        Its
        prompt and the tools used during the conversation are on the Retell LLM or
        conversation flow named in `response_engine`; read them with get-retell-llm or
        get-conversation-flow, passing `response_engine.version`.

        Args:
          version: Agent version to retrieve. Accepts a version number from list-agent-versions,
              `latest`, `latest_published` or a version tag. Defaults to the latest version.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return await self._get(
            path_template("/get-agent/{agent_id}", agent_id=agent_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=await async_maybe_transform({"version": version}, agent_retrieve_params.AgentRetrieveParams),
            ),
            cast_to=AgentResponse,
        )

    async def update(
        self,
        agent_id: str,
        *,
        version: Union[str, int] | Omit = omit,
        agent_name: Optional[str] | Omit = omit,
        allow_dtmf_interruption: bool | Omit = omit,
        allow_user_dtmf: bool | Omit = omit,
        ambient_sound: Optional[
            Literal[
                "coffee-shop",
                "convention-hall",
                "summer-outdoor",
                "mountain-outdoor",
                "static-noise",
                "call-center",
                "custom",
            ]
        ]
        | Omit = omit,
        ambient_sound_volume: float | Omit = omit,
        backchannel_frequency: float | Omit = omit,
        backchannel_words: Optional[SequenceNotStr[str]] | Omit = omit,
        begin_message_delay_ms: int | Omit = omit,
        boosted_keywords: Optional[SequenceNotStr[str]] | Omit = omit,
        call_screening_option: Optional[agent_update_params.CallScreeningOption] | Omit = omit,
        contact_memory_config: agent_update_params.ContactMemoryConfig | Omit = omit,
        custom_ambient_sound_asset_id: Optional[str] | Omit = omit,
        custom_stt_config: Optional[agent_update_params.CustomSttConfig] | Omit = omit,
        data_storage_retention_days: Optional[int] | Omit = omit,
        data_storage_setting: Literal["everything", "everything_except_pii", "basic_attributes_only"] | Omit = omit,
        denoising_enhancement_level: Optional[float] | Omit = omit,
        denoising_mode: Literal["no-denoise", "noise-cancellation", "noise-and-background-speech-cancellation"]
        | Omit = omit,
        enable_backchannel: bool | Omit = omit,
        enable_colloquial_model: bool | Omit = omit,
        enable_dnc_detection: bool | Omit = omit,
        enable_dynamic_responsiveness: bool | Omit = omit,
        enable_dynamic_voice_speed: bool | Omit = omit,
        enable_expressive_mode: bool | Omit = omit,
        end_call_after_silence_ms: int | Omit = omit,
        expressive_emotion_tags: List[
            Literal[
                "empathetic",
                "excited",
                "happy",
                "curious",
                "surprised",
                "sigh",
                "clear throat",
                "pause",
                "long pause",
                "emphasis",
            ]
        ]
        | Omit = omit,
        expressive_mode_prompt: Optional[str] | Omit = omit,
        fallback_voice_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        guardrail_config: agent_update_params.GuardrailConfig | Omit = omit,
        handbook_config: agent_update_params.HandbookConfig | Omit = omit,
        interruption_sensitivity: float | Omit = omit,
        ivr_option: Optional[agent_update_params.IvrOption] | Omit = omit,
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
        max_call_duration_ms: int | Omit = omit,
        opt_in_signed_url: bool | Omit = omit,
        pii_config: agent_update_params.PiiConfig | Omit = omit,
        post_call_analysis_data: Optional[Iterable[agent_update_params.PostCallAnalysisData]] | Omit = omit,
        post_call_analysis_model: Optional[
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
        post_session_tools: Optional[Iterable[agent_update_params.PostSessionTool]] | Omit = omit,
        pre_session_tools: Optional[Iterable[agent_update_params.PreSessionTool]] | Omit = omit,
        pronunciation_dictionary: Optional[Iterable[agent_update_params.PronunciationDictionary]] | Omit = omit,
        reminder_max_count: int | Omit = omit,
        reminder_trigger_ms: float | Omit = omit,
        response_engine: agent_update_params.ResponseEngine | Omit = omit,
        responsiveness: float | Omit = omit,
        ring_duration_ms: int | Omit = omit,
        signed_url_expiration_ms: Optional[int] | Omit = omit,
        stt_mode: Literal["fast", "accurate", "custom"] | Omit = omit,
        timezone: Optional[str] | Omit = omit,
        user_dtmf_options: Optional[agent_update_params.UserDtmfOptions] | Omit = omit,
        version_description: Optional[str] | Omit = omit,
        version_title: Optional[str] | Omit = omit,
        vocab_specialization: Literal["general", "medical"] | Omit = omit,
        voice_id: str | Omit = omit,
        voice_model: Optional[
            Literal[
                "eleven_flash_v2",
                "eleven_flash_v2_5",
                "eleven_multilingual_v2",
                "eleven_v3",
                "eleven_v3_conversational",
                "eleven_v4",
                "eleven_v4_turbo",
                "sonic-3",
                "sonic-3-latest",
                "sonic-3.5",
                "sonic-3.6",
                "tts-1",
                "gpt-4o-mini-tts",
                "speech-02-turbo",
                "speech-2.8-turbo",
                "s2-pro",
                "s2.1-pro",
                "drama-3",
                "s3-pro",
                "inworld-tts-2",
                "inworld-tts-2-flash",
            ]
        ]
        | Omit = omit,
        voice_speed: float | Omit = omit,
        voice_temperature: float | Omit = omit,
        voicemail_option: Optional[agent_update_params.VoicemailOption] | Omit = omit,
        volume: float | Omit = omit,
        webhook_events: Optional[
            List[
                Literal[
                    "call_started",
                    "call_ended",
                    "call_analyzed",
                    "transcript_updated",
                    "transfer_started",
                    "transfer_bridged",
                    "transfer_cancelled",
                    "transfer_ended",
                ]
            ]
        ]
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
    ) -> AgentResponse:
        """
        Update a voice agent's own settings, such as voice, language and webhook; for
        chat agents use update-chat-agent. The prompt and the tools used during the
        conversation live on its response engine; change them with update-retell-llm or
        update-conversation-flow. Without `version` it edits the latest version. A
        published version cannot be edited, so create a new draft with
        create-agent-version first. New calls run the latest version unless the call or
        its number names an agent version, so they pick up the change; calls in progress
        keep the old settings.

        Args:
          version: Agent version to update. Defaults to the latest version.

          agent_name: The name of the agent. Only used for your own reference.

          allow_dtmf_interruption: If set to true, DTMF input will interrupt the agent even when
              interruption_sensitivity is 0. Can be overridden per conversation or subagent
              node. Default to false.

          allow_user_dtmf: If set to true, DTMF input will be accepted and processed. If false, any DTMF
              input will be ignored. Default to true.

          ambient_sound: If set, will add ambient environment sound to the call to make experience more
              realistic. Currently supports the following options:

              - `coffee-shop`: Coffee shop ambience with people chatting in background.
                [Listen to Ambience](https://retell-utils-public.s3.us-west-2.amazonaws.com/coffee-shop.wav)
              - `convention-hall`: Convention hall ambience, with some echo and people
                chatting in background.
                [Listen to Ambience](https://retell-utils-public.s3.us-west-2.amazonaws.com/convention-hall.wav)
              - `summer-outdoor`: Summer outdoor ambience with cicada chirping.
                [Listen to Ambience](https://retell-utils-public.s3.us-west-2.amazonaws.com/summer-outdoor.wav)
              - `mountain-outdoor`: Mountain outdoor ambience with birds singing.
                [Listen to Ambience](https://retell-utils-public.s3.us-west-2.amazonaws.com/mountain-outdoor.wav)
              - `static-noise`: Constant static noise.
                [Listen to Ambience](https://retell-utils-public.s3.us-west-2.amazonaws.com/static-noise.wav)
              - `call-center`: Call center work noise.
                [Listen to Ambience](https://retell-utils-public.s3.us-west-2.amazonaws.com/call-center.wav)
              - `custom`: Uploaded audio selected by `custom_ambient_sound_asset_id`, looped
                for the call. Set to `null` to remove ambient sound from this agent.

          ambient_sound_volume: If set, will control the volume of the ambient sound. Value ranging from [0,2].
              Lower value means quieter ambient sound, while higher value means louder ambient
              sound. If unset, default value 1 will apply.

          backchannel_frequency: Only applicable when enable_backchannel is true. Controls how often the agent
              would backchannel when a backchannel is possible. Value ranging from [0,1].
              Lower value means less frequent backchannel, while higher value means more
              frequent backchannel. If unset, default value 0.8 will apply.

          backchannel_words: Only applicable when enable_backchannel is true. A list of words that the agent
              would use as backchannel. If not set, default backchannel words will apply.
              Check out
              [backchannel default words](/agent/interaction-configuration#backchannel) for
              more details. Note that certain voices do not work too well with certain words,
              so it's recommended to experiment before adding any words.

          begin_message_delay_ms: If set, will delay the first message by the specified amount of milliseconds, so
              that it gives user more time to prepare to take the call. Valid range is [0,
              5000]. If not set or set to 0, agent will speak immediately. Only applicable
              when agent speaks first.

          boosted_keywords: Provide a customized list of keywords to bias the transcriber model, so that
              these words are more likely to get transcribed. Commonly used for names, brands,
              street, etc. Entries may reference dynamic variables with `{{variable}}` syntax.

          call_screening_option: If this option is set, the agent prompt will include call screen handling
              instructions for identity and call purpose questions. Set this to null to
              disable call screen prompt instructions.

          contact_memory_config: Contact memory settings for phone calls and SMS chats. Creating an agent
              defaults enable_update to false and enable_read to true. Updates only change the
              supplied flags; omitted flags stay unchanged and an empty object has no effect.
              Set a flag to false to disable it. The configuration cannot be cleared. Existing
              agents without this configuration have both disabled.

          custom_ambient_sound_asset_id: Asset ID of the uploaded background audio. Required when `ambient_sound` is
              `custom`. Must reference an audio asset owned by the organization, uploaded
              through create-asset. Omitted fields preserve the existing selection. Switching
              to a preset or setting `ambient_sound` to null clears this reference.

          custom_stt_config: Custom STT configuration. Only used when stt_mode is set to custom.

          data_storage_retention_days: Number of days to retain call/chat data before automatic deletion. Must be
              between 1 and 730 days. If not set, data is retained forever (no automatic
              deletion).

          data_storage_setting: Granular setting to manage how Retell stores sensitive data (transcripts,
              recordings, logs, etc.). This replaces the deprecated
              `opt_out_sensitive_data_storage` field.

              - `everything`: Store all data including transcripts, recordings, and logs.
              - `everything_except_pii`: Store data without PII when PII is detected.
              - `basic_attributes_only`: Store only basic attributes; no
                transcripts/recordings/logs. If not set, default value of "everything" will
                apply.

          denoising_enhancement_level: Controls the enhancement level for background voice cancellation. Set to 0 to
              bypass background voice cancellation without BVC charges. Value ranging from
              [0,1]. Only applicable when denoising_mode is
              noise-and-background-speech-cancellation. Defaults to 0.8 if no value is
              configured. Set to null to clear the configured value. Omitting this field
              preserves the existing value.

          denoising_mode: If set, determines what denoising mode to use. Use "no-denoise" to bypass all
              audio denoising. Default to noise-cancellation.

          enable_backchannel: Controls whether the agent would backchannel (agent interjects the speaker with
              phrases like "yeah", "uh-huh" to signify interest and engagement). Backchannel
              when enabled tends to show up more in longer user utterances. If not set, agent
              will not backchannel.

          enable_colloquial_model: Whether to rewrite generated responses with the separately billed colloquial
              model. This setting is independent of handbook selection and is not supported
              for speech-to-speech response engines. Defaults to false.

          enable_dnc_detection: If set to true, the agent recognizes requests to stop calling or contacting the
              user, confirms once, and on a clear yes ends the call with disconnection reason
              user_requested_dnc and sets do_not_call to true on the contact for the user's
              phone number. If unset, default value false will apply.

          enable_dynamic_responsiveness: If set to true, the agent will dynamically adjust how quickly it responds based
              on the user's speech rate and past turn-taking behavior in the call. If unset,
              default value false will apply.

          enable_dynamic_voice_speed: If set to true, will enable dynamic voice speed adjustment based on the user's
              speech rate and conversation context. If unset, default value false will apply.

          enable_expressive_mode: Master toggle for expressive mode. When true, the agent may add expressive voice
              tags to the audio it generates. Only applicable for platform voices. If unset,
              defaults to false.

          end_call_after_silence_ms: If users stay silent for a period after agent speech, end the call. The minimum
              value allowed is 10,000 ms (10 s). By default, this is set to 600000 (10 min).

          expressive_emotion_tags: The expressive voice tags Retell pre-teaches the model to use when
              enable_expressive_mode is true. Custom tags defined in the system prompt are
              still allowed. If empty, the agent follows general expressive guidance without a
              fixed tag set.

          expressive_mode_prompt: Custom expressive voice guidance to use instead of the default Retell expressive
              prompt when enable_expressive_mode is true. If omitted or blank, the default
              expressive prompt will be used.

          fallback_voice_ids: When TTS provider for the selected voice is experiencing outages, we would use
              fallback voices listed here for the agent. Voice id and the fallback voice ids
              must be from different TTS providers. The system would go through the list in
              order, if the first one in the list is also having outage, it would use the next
              one. Set to null to remove voice fallback for the agent.

          guardrail_config: Configuration for guardrail checks to detect and prevent prohibited topics in
              agent output and user input.

          handbook_config: Enable and customize handbook prompts. Sending this field replaces the complete
              handbook configuration.

          interruption_sensitivity: Controls how sensitive the agent is to user interruptions. Value ranging from
              [0,1]. Lower value means it will take longer / more words for user to interrupt
              agent, while higher value means it's easier for user to interrupt agent. If
              unset, default value 1 will apply. When this is set to 0, agent would never be
              interrupted.

          ivr_option: If this option is set, the call will try to detect IVR in the first 3 minutes of
              the call. Actions defined will be applied when the IVR is detected. Set this to
              null to disable IVR detection.

          language: Specifies what language(s) the agent will operate in. Accepts either a single
              locale (e.g. `en-US`) or an array of locales for multilingual agents (e.g.
              `["en-US","es-ES"]`). If unset, defaults to `en-US`.

          max_call_duration_ms: Maximum allowed length for the call, will force end the call if reached. The
              minimum value allowed is 60,000 ms (1 min), and maximum value allowed is
              7,200,000 (2 hours). By default, this is set to 3,600,000 (1 hour).

          opt_in_signed_url: Whether this agent opts in for signed URLs for public logs and recordings. When
              enabled, the generated URLs will include security signatures that restrict
              access and automatically expire after 24 hours.

          pii_config: Configuration for PII scrubbing from transcripts and recordings.

          post_call_analysis_data: Post call analysis data to extract from the call. This data will augment the
              pre-defined variables extracted in the call analysis. This will be available
              after the call ends.

          post_call_analysis_model: The model to use for post call analysis. Defaults to tell-1 when the agent is
              created without one.

          post_session_tools: Integration (Agent Functions) tools run as a dependency graph during teardown,
              after post-call analysis. Each tool can be gated by a condition. On calls the
              graph is stopped after five minutes so teardown can finish. Set to null to
              clear.

          pre_session_tools: Integration (Agent Functions) tools run as a dependency graph during session
              setup, before the agent's first message. Outputs are injected as dynamic
              variables. On calls the graph gets one minute unless an outbound caller will be
              dialed after setup, in which case it gets five minutes. Past that session
              initialization continues and any remaining tools finish in the background, so
              their outputs no longer reach the agent's prompt. Set to null to clear.

          pronunciation_dictionary: A list of words / phrases and their pronunciation to be used to guide the audio
              synthesize for consistent pronunciation. Check the dashboard to see what
              provider supports this feature. Set to null to remove pronunciation dictionary
              from this agent.

          reminder_max_count: If set, controls how many times agent would remind user when user is
              unresponsive. Must be a non negative integer. If unset, default value of 1 will
              apply (remind once). Set to 0 to disable agent from reminding.

          reminder_trigger_ms: If set (in milliseconds), will trigger a reminder to the agent to speak if the
              user has been silent for the specified duration after some agent speech. Must be
              a positive number. If unset, default value of 10000 ms (10 s) will apply.

          response_engine: The Response Engine to attach to the agent. It is used to generate responses for
              the agent. You need to create a Response Engine first before attaching it to an
              agent.

          responsiveness: Controls how responsive is the agent. Value ranging from [0,1]. Lower value
              means less responsive agent (wait more, respond slower), while higher value
              means faster exchanges (respond when it can). If unset, default value 1 will
              apply.

          ring_duration_ms: If set, the phone ringing will last for the specified amount of milliseconds.
              This applies for both outbound call ringtime, and call transfer ringtime.
              Default to 30000 (30 s). Valid range is [5000, 300000].

          signed_url_expiration_ms: The expiration time for the signed url in milliseconds. Only applicable when
              opt_in_signed_url is true. If not set, default value of 86400000 (24 hours) will
              apply.

          stt_mode: If set, determines whether speech to text should focus on latency or accuracy.
              Default to fast mode. When set to custom, custom_stt_config must be provided.

          timezone: IANA timezone for the agent (e.g. America/New_York). Defaults to
              America/Los_Angeles if not set.

          version_description: Optional description of the agent version. Used for your own reference and
              documentation.

          version_title: Optional title of the agent version. Used for your own reference.

          vocab_specialization: If set, determines the vocabulary set to use for transcription. This setting
              only applies for English agents, for non English agent, this setting is a no-op.
              Default to general.

          voice_id: Unique voice id used for the agent. Use a `voice_id` from list-voices, or one
              returned by clone-voice or add-community-voice.

          voice_model: Select the voice model used for the selected voice. Each provider has a set of
              available voice models. Set to null to remove voice model selection, and default
              ones will apply. Check out dashboard for more details of each voice model.

          voice_speed: Controls speed of voice. Value ranging from [0.5,2]. Lower value means slower
              speech, while higher value means faster speech rate. If unset, default value 1
              will apply.

          voice_temperature: Controls how stable the voice is. Value ranging from [0,2]. Lower value means
              more stable, and higher value means more variant speech generation. Check the
              dashboard to see what provider supports this feature. If unset, default value 1
              will apply.

          voicemail_option: If this option is set, the call will try to detect voicemail in the first 3
              minutes of the call. Actions defined (hangup, or leave a message) will be
              applied when the voicemail is detected. Set this to null to disable voicemail
              detection.

          volume: If set, will control the volume of the agent. Value ranging from [0,2]. Lower
              value means quieter agent speech, while higher value means louder agent speech.
              If unset, default value 1 will apply.

          webhook_events: Which webhook events this agent should receive. If not set, defaults to
              call_started, call_ended, call_analyzed.

          webhook_timeout_ms: The timeout for the webhook in milliseconds. If not set, default value of 10000
              will apply.

          webhook_url: The webhook for agent to listen to call events. See what events it would get at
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
            path_template("/update-agent/{agent_id}", agent_id=agent_id),
            body=await async_maybe_transform(
                {
                    "agent_name": agent_name,
                    "allow_dtmf_interruption": allow_dtmf_interruption,
                    "allow_user_dtmf": allow_user_dtmf,
                    "ambient_sound": ambient_sound,
                    "ambient_sound_volume": ambient_sound_volume,
                    "backchannel_frequency": backchannel_frequency,
                    "backchannel_words": backchannel_words,
                    "begin_message_delay_ms": begin_message_delay_ms,
                    "boosted_keywords": boosted_keywords,
                    "call_screening_option": call_screening_option,
                    "contact_memory_config": contact_memory_config,
                    "custom_ambient_sound_asset_id": custom_ambient_sound_asset_id,
                    "custom_stt_config": custom_stt_config,
                    "data_storage_retention_days": data_storage_retention_days,
                    "data_storage_setting": data_storage_setting,
                    "denoising_enhancement_level": denoising_enhancement_level,
                    "denoising_mode": denoising_mode,
                    "enable_backchannel": enable_backchannel,
                    "enable_colloquial_model": enable_colloquial_model,
                    "enable_dnc_detection": enable_dnc_detection,
                    "enable_dynamic_responsiveness": enable_dynamic_responsiveness,
                    "enable_dynamic_voice_speed": enable_dynamic_voice_speed,
                    "enable_expressive_mode": enable_expressive_mode,
                    "end_call_after_silence_ms": end_call_after_silence_ms,
                    "expressive_emotion_tags": expressive_emotion_tags,
                    "expressive_mode_prompt": expressive_mode_prompt,
                    "fallback_voice_ids": fallback_voice_ids,
                    "guardrail_config": guardrail_config,
                    "handbook_config": handbook_config,
                    "interruption_sensitivity": interruption_sensitivity,
                    "ivr_option": ivr_option,
                    "language": language,
                    "max_call_duration_ms": max_call_duration_ms,
                    "opt_in_signed_url": opt_in_signed_url,
                    "pii_config": pii_config,
                    "post_call_analysis_data": post_call_analysis_data,
                    "post_call_analysis_model": post_call_analysis_model,
                    "post_session_tools": post_session_tools,
                    "pre_session_tools": pre_session_tools,
                    "pronunciation_dictionary": pronunciation_dictionary,
                    "reminder_max_count": reminder_max_count,
                    "reminder_trigger_ms": reminder_trigger_ms,
                    "response_engine": response_engine,
                    "responsiveness": responsiveness,
                    "ring_duration_ms": ring_duration_ms,
                    "signed_url_expiration_ms": signed_url_expiration_ms,
                    "stt_mode": stt_mode,
                    "timezone": timezone,
                    "user_dtmf_options": user_dtmf_options,
                    "version_description": version_description,
                    "version_title": version_title,
                    "vocab_specialization": vocab_specialization,
                    "voice_id": voice_id,
                    "voice_model": voice_model,
                    "voice_speed": voice_speed,
                    "voice_temperature": voice_temperature,
                    "voicemail_option": voicemail_option,
                    "volume": volume,
                    "webhook_events": webhook_events,
                    "webhook_timeout_ms": webhook_timeout_ms,
                    "webhook_url": webhook_url,
                },
                agent_update_params.AgentUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=await async_maybe_transform({"version": version}, agent_update_params.AgentUpdateParams),
            ),
            cast_to=AgentResponse,
        )

    async def list(
        self,
        *,
        limit: int | Omit = omit,
        pagination_key: str | Omit = omit,
        sort_order: Literal["ascending", "descending"] | Omit = omit,
        filter_criteria: agent_list_params.FilterCriteria | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AgentListResponse:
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
            body=await async_maybe_transform({"filter_criteria": filter_criteria}, agent_list_params.AgentListParams),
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
                    agent_list_params.AgentListParams,
                ),
            ),
            cast_to=AgentListResponse,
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
        Delete an existing agent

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
            path_template("/delete-agent/{agent_id}", agent_id=agent_id),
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
    ) -> AgentCreateVersionResponse:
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
            AgentCreateVersionResponse,
            await self._post(
                path_template("/create-agent-version/{agent_id}", agent_id=agent_id),
                body=await async_maybe_transform(
                    {"base_version": base_version}, agent_create_version_params.AgentCreateVersionParams
                ),
                options=make_request_options(
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    max_retries=max_retries,
                ),
                cast_to=cast(
                    Any, AgentCreateVersionResponse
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
                    {"version": version}, agent_delete_version_params.AgentDeleteVersionParams
                ),
            ),
            cast_to=NoneType,
        )

    async def get_handbook_presets(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AgentGetHandbookPresetsResponse:
        """Retrieve all Retell-provided handbook prompts."""
        return await self._get(
            "/get-handbook-presets",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AgentGetHandbookPresetsResponse,
        )

    async def get_root(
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
    ) -> AgentRootResponse:
        """
        Get the settings and status that apply to all versions of an agent, such as its
        environment tags.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return await self._get(
            path_template("/get-agent-root/{agent_id}", agent_id=agent_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AgentRootResponse,
        )

    async def list_versions(
        self,
        agent_id: str,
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
    ) -> AgentListVersionsResponse:
        """
        List stored versions of a voice or chat agent with pagination.

        Args:
          limit: Maximum number of items to return.

          pagination_key: Pagination key for fetching the next page.

          sort_order: Sort order for results.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return await self._get(
            path_template("/list-agent-versions/{agent_id}", agent_id=agent_id),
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
                    agent_list_versions_params.AgentListVersionsParams,
                ),
            ),
            cast_to=AgentListVersionsResponse,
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
                agent_publish_params.AgentPublishParams,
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

    async def repair(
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
    ) -> AgentRepairResponse:
        """
        Remove references to resources that no longer exist in your workspace from an
        agent draft version and its response engine — tools whose app connection has
        been deleted, unknown knowledge bases, and deleted shared components — and remap
        voices that are no longer accessible to a default voice. If the agent's response
        engine version has been published, the engine is left untouched and only
        agent-level references are repaired. Repairing an agent with nothing to fix is a
        no-op.

        Args:
          version: Optional version of the agent to repair. Default to latest version. Published
              versions are immutable and cannot be repaired.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return cast(
            AgentRepairResponse,
            await self._post(
                path_template("/repair-agent/{agent_id}", agent_id=agent_id),
                options=make_request_options(
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    max_retries=max_retries,
                    query=await async_maybe_transform({"version": version}, agent_repair_params.AgentRepairParams),
                ),
                cast_to=cast(
                    Any, AgentRepairResponse
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    async def update_root(
        self,
        agent_id: str,
        *,
        tags: agent_update_root_params.Tags | Omit = omit,
        if_match: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AgentRootResponse:
        """
        Change settings that apply to all versions of an agent, such as its environment
        tags.

        Args:
          tags: Environment tags to add, change, or delete, keyed by tag name. Set a tag to an
              object to add or change it, or to null to delete it. Tags you leave out stay as
              they are. The prod and staging tags cannot be deleted. An agent can have up to
              10 tags. Tag names must be 1-20 characters, start with a lowercase letter, use
              only lowercase letters, digits, underscores, or hyphens, and cannot be "latest",
              "latest_published", or "v" followed only by digits, such as "v2".

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        extra_headers = {**strip_not_given({"If-Match": if_match}), **(extra_headers or {})}
        return await self._patch(
            path_template("/update-agent-root/{agent_id}", agent_id=agent_id),
            body=await async_maybe_transform({"tags": tags}, agent_update_root_params.AgentUpdateRootParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AgentRootResponse,
        )


class AgentResourceWithRawResponse:
    def __init__(self, agent: AgentResource) -> None:
        self._agent = agent

        self.create = to_raw_response_wrapper(
            agent.create,
        )
        self.retrieve = to_raw_response_wrapper(
            agent.retrieve,
        )
        self.update = to_raw_response_wrapper(
            agent.update,
        )
        self.list = to_raw_response_wrapper(
            agent.list,
        )
        self.delete = to_raw_response_wrapper(
            agent.delete,
        )
        self.create_version = to_raw_response_wrapper(
            agent.create_version,
        )
        self.delete_version = to_raw_response_wrapper(
            agent.delete_version,
        )
        self.get_handbook_presets = to_raw_response_wrapper(
            agent.get_handbook_presets,
        )
        self.get_root = to_raw_response_wrapper(
            agent.get_root,
        )
        self.list_versions = to_raw_response_wrapper(
            agent.list_versions,
        )
        self.publish = to_raw_response_wrapper(
            agent.publish,
        )
        self.repair = to_raw_response_wrapper(
            agent.repair,
        )
        self.update_root = to_raw_response_wrapper(
            agent.update_root,
        )


class AsyncAgentResourceWithRawResponse:
    def __init__(self, agent: AsyncAgentResource) -> None:
        self._agent = agent

        self.create = async_to_raw_response_wrapper(
            agent.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            agent.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            agent.update,
        )
        self.list = async_to_raw_response_wrapper(
            agent.list,
        )
        self.delete = async_to_raw_response_wrapper(
            agent.delete,
        )
        self.create_version = async_to_raw_response_wrapper(
            agent.create_version,
        )
        self.delete_version = async_to_raw_response_wrapper(
            agent.delete_version,
        )
        self.get_handbook_presets = async_to_raw_response_wrapper(
            agent.get_handbook_presets,
        )
        self.get_root = async_to_raw_response_wrapper(
            agent.get_root,
        )
        self.list_versions = async_to_raw_response_wrapper(
            agent.list_versions,
        )
        self.publish = async_to_raw_response_wrapper(
            agent.publish,
        )
        self.repair = async_to_raw_response_wrapper(
            agent.repair,
        )
        self.update_root = async_to_raw_response_wrapper(
            agent.update_root,
        )


class AgentResourceWithStreamingResponse:
    def __init__(self, agent: AgentResource) -> None:
        self._agent = agent

        self.create = to_streamed_response_wrapper(
            agent.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            agent.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            agent.update,
        )
        self.list = to_streamed_response_wrapper(
            agent.list,
        )
        self.delete = to_streamed_response_wrapper(
            agent.delete,
        )
        self.create_version = to_streamed_response_wrapper(
            agent.create_version,
        )
        self.delete_version = to_streamed_response_wrapper(
            agent.delete_version,
        )
        self.get_handbook_presets = to_streamed_response_wrapper(
            agent.get_handbook_presets,
        )
        self.get_root = to_streamed_response_wrapper(
            agent.get_root,
        )
        self.list_versions = to_streamed_response_wrapper(
            agent.list_versions,
        )
        self.publish = to_streamed_response_wrapper(
            agent.publish,
        )
        self.repair = to_streamed_response_wrapper(
            agent.repair,
        )
        self.update_root = to_streamed_response_wrapper(
            agent.update_root,
        )


class AsyncAgentResourceWithStreamingResponse:
    def __init__(self, agent: AsyncAgentResource) -> None:
        self._agent = agent

        self.create = async_to_streamed_response_wrapper(
            agent.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            agent.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            agent.update,
        )
        self.list = async_to_streamed_response_wrapper(
            agent.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            agent.delete,
        )
        self.create_version = async_to_streamed_response_wrapper(
            agent.create_version,
        )
        self.delete_version = async_to_streamed_response_wrapper(
            agent.delete_version,
        )
        self.get_handbook_presets = async_to_streamed_response_wrapper(
            agent.get_handbook_presets,
        )
        self.get_root = async_to_streamed_response_wrapper(
            agent.get_root,
        )
        self.list_versions = async_to_streamed_response_wrapper(
            agent.list_versions,
        )
        self.publish = async_to_streamed_response_wrapper(
            agent.publish,
        )
        self.repair = async_to_streamed_response_wrapper(
            agent.repair,
        )
        self.update_root = async_to_streamed_response_wrapper(
            agent.update_root,
        )
