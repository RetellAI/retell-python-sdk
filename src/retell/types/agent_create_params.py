# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Union, Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = [
    "AgentCreateParams",
    "ResponseEngine",
    "ResponseEngineResponseEngineRetellLm",
    "ResponseEngineResponseEngineCustomLm",
    "ResponseEngineResponseEngineConversationFlow",
    "CallScreeningOption",
    "ContactMemoryConfig",
    "CustomSttConfig",
    "GuardrailConfig",
    "HandbookConfig",
    "HandbookConfigAIDisclosure",
    "HandbookConfigConversational",
    "HandbookConfigCustomerSupport",
    "HandbookConfigEchoVerification",
    "HandbookConfigHighEmpathy",
    "HandbookConfigNatoPhoneticAlphabet",
    "HandbookConfigNaturalFillerWords",
    "HandbookConfigScopeBoundaries",
    "HandbookConfigSmartMatching",
    "HandbookConfigSpeechNormalization",
    "IvrOption",
    "IvrOptionAction",
    "PiiConfig",
    "PostCallAnalysisData",
    "PostCallAnalysisDataStringAnalysisData",
    "PostCallAnalysisDataEnumAnalysisData",
    "PostCallAnalysisDataBooleanAnalysisData",
    "PostCallAnalysisDataNumberAnalysisData",
    "PostCallAnalysisDataCallPresetAnalysisData",
    "PostSessionTool",
    "PostSessionToolAppTool",
    "PostSessionToolAppToolCondition",
    "PostSessionToolAppToolConditionEquation",
    "PostSessionToolAppToolOutputSelection",
    "PostSessionToolAppToolOutputSelectionUnionMember0",
    "PostSessionToolAppToolOutputSelectionUnionMember1",
    "PostSessionToolAppToolParameter",
    "PostSessionToolCustomTool",
    "PostSessionToolCustomToolCondition",
    "PostSessionToolCustomToolConditionEquation",
    "PostSessionToolCustomToolParameters",
    "PostSessionToolCodeTool",
    "PostSessionToolCodeToolCondition",
    "PostSessionToolCodeToolConditionEquation",
    "PostSessionToolSendSMSTool",
    "PostSessionToolSendSMSToolSMSContent",
    "PostSessionToolSendSMSToolSMSContentSMSContentPredefined",
    "PostSessionToolSendSMSToolSMSContentSMSContentInferred",
    "PostSessionToolSendSMSToolSMSContentSMSContentTemplate",
    "PostSessionToolSendSMSToolCondition",
    "PostSessionToolSendSMSToolConditionEquation",
    "PostSessionToolSendSMSToolSMSDestination",
    "PostSessionToolSendSMSToolSMSDestinationDestinationCustomerNumber",
    "PostSessionToolSendSMSToolSMSDestinationDestinationPhoneNumber",
    "PostSessionToolSendSMSToolSMSSender",
    "PostSessionToolSendSMSToolSMSSenderSenderCurrentNumber",
    "PostSessionToolSendSMSToolSMSSenderSenderRetellLongCode",
    "PreSessionTool",
    "PreSessionToolAppTool",
    "PreSessionToolAppToolOutputSelection",
    "PreSessionToolAppToolOutputSelectionUnionMember0",
    "PreSessionToolAppToolOutputSelectionUnionMember1",
    "PreSessionToolAppToolParameter",
    "PreSessionToolCustomTool",
    "PreSessionToolCustomToolParameters",
    "PreSessionToolCodeTool",
    "PronunciationDictionary",
    "UserDtmfOptions",
    "VoicemailOption",
    "VoicemailOptionAction",
    "VoicemailOptionActionVoicemailActionPrompt",
    "VoicemailOptionActionVoicemailActionStaticText",
    "VoicemailOptionActionVoicemailActionHangup",
    "VoicemailOptionActionVoicemailActionBridgeTransfer",
]


class AgentCreateParams(TypedDict, total=False):
    response_engine: Required[ResponseEngine]
    """The Response Engine to attach to the agent.

    It is used to generate responses for the agent. You need to create a Response
    Engine first before attaching it to an agent.
    """

    voice_id: Required[str]
    """Unique voice id used for the agent.

    Use a `voice_id` from list-voices, or one returned by clone-voice or
    add-community-voice.
    """

    agent_name: Optional[str]
    """The name of the agent. Only used for your own reference."""

    allow_dtmf_interruption: bool
    """
    If set to true, DTMF input will interrupt the agent even when
    interruption_sensitivity is 0. Can be overridden per conversation or subagent
    node. Default to false.
    """

    allow_user_dtmf: bool
    """If set to true, DTMF input will be accepted and processed.

    If false, any DTMF input will be ignored. Default to true.
    """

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
    """
    If set, will add ambient environment sound to the call to make experience more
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
    """

    ambient_sound_volume: float
    """If set, will control the volume of the ambient sound.

    Value ranging from [0,2]. Lower value means quieter ambient sound, while higher
    value means louder ambient sound. If unset, default value 1 will apply.
    """

    backchannel_frequency: float
    """Only applicable when enable_backchannel is true.

    Controls how often the agent would backchannel when a backchannel is possible.
    Value ranging from [0,1]. Lower value means less frequent backchannel, while
    higher value means more frequent backchannel. If unset, default value 0.8 will
    apply.
    """

    backchannel_words: Optional[SequenceNotStr[str]]
    """Only applicable when enable_backchannel is true.

    A list of words that the agent would use as backchannel. If not set, default
    backchannel words will apply. Check out
    [backchannel default words](/agent/interaction-configuration#backchannel) for
    more details. Note that certain voices do not work too well with certain words,
    so it's recommended to experiment before adding any words.
    """

    begin_message_delay_ms: int
    """
    If set, will delay the first message by the specified amount of milliseconds, so
    that it gives user more time to prepare to take the call. Valid range is [0,
    5000]. If not set or set to 0, agent will speak immediately. Only applicable
    when agent speaks first.
    """

    boosted_keywords: Optional[SequenceNotStr[str]]
    """
    Provide a customized list of keywords to bias the transcriber model, so that
    these words are more likely to get transcribed. Commonly used for names, brands,
    street, etc. Entries may reference dynamic variables with `{{variable}}` syntax.
    """

    call_screening_option: Optional[CallScreeningOption]
    """
    If this option is set, the agent prompt will include call screen handling
    instructions for identity and call purpose questions. Set this to null to
    disable call screen prompt instructions.
    """

    contact_memory_config: ContactMemoryConfig
    """Contact memory settings for phone calls and SMS chats.

    Creating an agent defaults enable_update to false and enable_read to true.
    Updates only change the supplied flags; omitted flags stay unchanged and an
    empty object has no effect. Set a flag to false to disable it. The configuration
    cannot be cleared. Existing agents without this configuration have both
    disabled.
    """

    custom_ambient_sound_asset_id: Optional[str]
    """Asset ID of the uploaded background audio.

    Required when `ambient_sound` is `custom`. Must reference an audio asset owned
    by the organization, uploaded through create-asset. Omitted fields preserve the
    existing selection. Switching to a preset or setting `ambient_sound` to null
    clears this reference.
    """

    custom_stt_config: Optional[CustomSttConfig]
    """Custom STT configuration. Only used when stt_mode is set to custom."""

    data_storage_retention_days: Optional[int]
    """Number of days to retain call/chat data before automatic deletion.

    Must be between 1 and 730 days. If not set, data is retained forever (no
    automatic deletion).
    """

    data_storage_setting: Literal["everything", "everything_except_pii", "basic_attributes_only"]
    """
    Granular setting to manage how Retell stores sensitive data (transcripts,
    recordings, logs, etc.). This replaces the deprecated
    `opt_out_sensitive_data_storage` field.

    - `everything`: Store all data including transcripts, recordings, and logs.
    - `everything_except_pii`: Store data without PII when PII is detected.
    - `basic_attributes_only`: Store only basic attributes; no
      transcripts/recordings/logs. If not set, default value of "everything" will
      apply.
    """

    denoising_enhancement_level: Optional[float]
    """Controls the enhancement level for background voice cancellation.

    Set to 0 to bypass background voice cancellation without BVC charges. Value
    ranging from [0,1]. Only applicable when denoising_mode is
    noise-and-background-speech-cancellation. Defaults to 0.8 if no value is
    configured. Set to null to clear the configured value. Omitting this field
    preserves the existing value.
    """

    denoising_mode: Literal["no-denoise", "noise-cancellation", "noise-and-background-speech-cancellation"]
    """If set, determines what denoising mode to use.

    Use "no-denoise" to bypass all audio denoising. Default to noise-cancellation.
    """

    enable_backchannel: bool
    """
    Controls whether the agent would backchannel (agent interjects the speaker with
    phrases like "yeah", "uh-huh" to signify interest and engagement). Backchannel
    when enabled tends to show up more in longer user utterances. If not set, agent
    will not backchannel.
    """

    enable_colloquial_model: bool
    """
    Whether to rewrite generated responses with the separately billed colloquial
    model. This setting is independent of handbook selection and is not supported
    for speech-to-speech response engines. Defaults to false.
    """

    enable_dnc_detection: bool
    """
    If set to true, the agent recognizes requests to stop calling or contacting the
    user, confirms once, and on a clear yes ends the call with disconnection reason
    user_requested_dnc and sets do_not_call to true on the contact for the user's
    phone number. If unset, default value false will apply.
    """

    enable_dynamic_responsiveness: bool
    """
    If set to true, the agent will dynamically adjust how quickly it responds based
    on the user's speech rate and past turn-taking behavior in the call. If unset,
    default value false will apply.
    """

    enable_dynamic_voice_speed: bool
    """
    If set to true, will enable dynamic voice speed adjustment based on the user's
    speech rate and conversation context. If unset, default value false will apply.
    """

    enable_expressive_mode: bool
    """Master toggle for expressive mode.

    When true, the agent may add expressive voice tags to the audio it generates.
    Only applicable for platform voices. If unset, defaults to false.
    """

    end_call_after_silence_ms: int
    """If users stay silent for a period after agent speech, end the call.

    The minimum value allowed is 10,000 ms (10 s). By default, this is set to 600000
    (10 min).
    """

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
    """
    The expressive voice tags Retell pre-teaches the model to use when
    enable_expressive_mode is true. Custom tags defined in the system prompt are
    still allowed. If empty, the agent follows general expressive guidance without a
    fixed tag set.
    """

    expressive_mode_prompt: Optional[str]
    """
    Custom expressive voice guidance to use instead of the default Retell expressive
    prompt when enable_expressive_mode is true. If omitted or blank, the default
    expressive prompt will be used.
    """

    fallback_voice_ids: Optional[SequenceNotStr[str]]
    """
    When TTS provider for the selected voice is experiencing outages, we would use
    fallback voices listed here for the agent. Voice id and the fallback voice ids
    must be from different TTS providers. The system would go through the list in
    order, if the first one in the list is also having outage, it would use the next
    one. Set to null to remove voice fallback for the agent.
    """

    guardrail_config: GuardrailConfig
    """
    Configuration for guardrail checks to detect and prevent prohibited topics in
    agent output and user input.
    """

    handbook_config: HandbookConfig
    """Enable and customize handbook prompts.

    Sending this field replaces the complete handbook configuration.
    """

    interruption_sensitivity: float
    """Controls how sensitive the agent is to user interruptions.

    Value ranging from [0,1]. Lower value means it will take longer / more words for
    user to interrupt agent, while higher value means it's easier for user to
    interrupt agent. If unset, default value 1 will apply. When this is set to 0,
    agent would never be interrupted.
    """

    is_transfer_agent: bool
    """Whether to create the agent as a transfer agent for agentic warm transfer.

    You can only set this field when creating the agent. The response engine must
    also be configured for transfer use with is_transfer_llm or is_transfer_cf.
    Custom LLM agents cannot be transfer agents.
    """

    ivr_option: Optional[IvrOption]
    """
    If this option is set, the call will try to detect IVR in the first 3 minutes of
    the call. Actions defined will be applied when the IVR is detected. Set this to
    null to disable IVR detection.
    """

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
    """Specifies what language(s) the agent will operate in.

    Accepts either a single locale (e.g. `en-US`) or an array of locales for
    multilingual agents (e.g. `["en-US","es-ES"]`). If unset, defaults to `en-US`.
    """

    max_call_duration_ms: int
    """Maximum allowed length for the call, will force end the call if reached.

    The minimum value allowed is 60,000 ms (1 min), and maximum value allowed is
    7,200,000 (2 hours). By default, this is set to 3,600,000 (1 hour).
    """

    opt_in_signed_url: bool
    """Whether this agent opts in for signed URLs for public logs and recordings.

    When enabled, the generated URLs will include security signatures that restrict
    access and automatically expire after 24 hours.
    """

    pii_config: PiiConfig
    """Configuration for PII scrubbing from transcripts and recordings."""

    post_call_analysis_data: Optional[Iterable[PostCallAnalysisData]]
    """Post call analysis data to extract from the call.

    This data will augment the pre-defined variables extracted in the call analysis.
    This will be available after the call ends.
    """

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
    """The model to use for post call analysis.

    Defaults to tell-1 when the agent is created without one.
    """

    post_session_tools: Optional[Iterable[PostSessionTool]]
    """
    Integration (Agent Functions) tools run as a dependency graph during teardown,
    after post-call analysis. Each tool can be gated by a condition. On calls the
    graph is stopped after five minutes so teardown can finish. Set to null to
    clear.
    """

    pre_session_tools: Optional[Iterable[PreSessionTool]]
    """
    Integration (Agent Functions) tools run as a dependency graph during session
    setup, before the agent's first message. Outputs are injected as dynamic
    variables. On calls the graph gets one minute unless an outbound caller will be
    dialed after setup, in which case it gets five minutes. Past that session
    initialization continues and any remaining tools finish in the background, so
    their outputs no longer reach the agent's prompt. Set to null to clear.
    """

    pronunciation_dictionary: Optional[Iterable[PronunciationDictionary]]
    """
    A list of words / phrases and their pronunciation to be used to guide the audio
    synthesize for consistent pronunciation. Check the dashboard to see what
    provider supports this feature. Set to null to remove pronunciation dictionary
    from this agent.
    """

    reminder_max_count: int
    """
    If set, controls how many times agent would remind user when user is
    unresponsive. Must be a non negative integer. If unset, default value of 1 will
    apply (remind once). Set to 0 to disable agent from reminding.
    """

    reminder_trigger_ms: float
    """
    If set (in milliseconds), will trigger a reminder to the agent to speak if the
    user has been silent for the specified duration after some agent speech. Must be
    a positive number. If unset, default value of 10000 ms (10 s) will apply.
    """

    responsiveness: float
    """Controls how responsive is the agent.

    Value ranging from [0,1]. Lower value means less responsive agent (wait more,
    respond slower), while higher value means faster exchanges (respond when it
    can). If unset, default value 1 will apply.
    """

    ring_duration_ms: int
    """If set, the phone ringing will last for the specified amount of milliseconds.

    This applies for both outbound call ringtime, and call transfer ringtime.
    Default to 30000 (30 s). Valid range is [5000, 300000].
    """

    signed_url_expiration_ms: Optional[int]
    """The expiration time for the signed url in milliseconds.

    Only applicable when opt_in_signed_url is true. If not set, default value of
    86400000 (24 hours) will apply.
    """

    stt_mode: Literal["fast", "accurate", "custom"]
    """If set, determines whether speech to text should focus on latency or accuracy.

    Default to fast mode. When set to custom, custom_stt_config must be provided.
    """

    timezone: Optional[str]
    """IANA timezone for the agent (e.g.

    America/New_York). Defaults to America/Los_Angeles if not set.
    """

    user_dtmf_options: Optional[UserDtmfOptions]

    version_description: Optional[str]
    """Optional description of the agent version.

    Used for your own reference and documentation.
    """

    version_title: Optional[str]
    """Optional title of the agent version. Used for your own reference."""

    vocab_specialization: Literal["general", "medical"]
    """If set, determines the vocabulary set to use for transcription.

    This setting only applies for English agents, for non English agent, this
    setting is a no-op. Default to general.
    """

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
    """Select the voice model used for the selected voice.

    Each provider has a set of available voice models. Set to null to remove voice
    model selection, and default ones will apply. Check out dashboard for more
    details of each voice model.
    """

    voice_speed: float
    """Controls speed of voice.

    Value ranging from [0.5,2]. Lower value means slower speech, while higher value
    means faster speech rate. If unset, default value 1 will apply.
    """

    voice_temperature: float
    """Controls how stable the voice is.

    Value ranging from [0,2]. Lower value means more stable, and higher value means
    more variant speech generation. Check the dashboard to see what provider
    supports this feature. If unset, default value 1 will apply.
    """

    voicemail_option: Optional[VoicemailOption]
    """
    If this option is set, the call will try to detect voicemail in the first 3
    minutes of the call. Actions defined (hangup, or leave a message) will be
    applied when the voicemail is detected. Set this to null to disable voicemail
    detection.
    """

    volume: float
    """If set, will control the volume of the agent.

    Value ranging from [0,2]. Lower value means quieter agent speech, while higher
    value means louder agent speech. If unset, default value 1 will apply.
    """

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
    """Which webhook events this agent should receive.

    If not set, defaults to call_started, call_ended, call_analyzed.
    """

    webhook_timeout_ms: int
    """The timeout for the webhook in milliseconds.

    If not set, default value of 10000 will apply.
    """

    webhook_url: Optional[str]
    """The webhook for agent to listen to call events.

    See what events it would get at [webhook doc](/features/webhook). If set, will
    binds webhook events for this agent to the specified url, and will ignore the
    account level webhook for this agent. Set to `null` to remove webhook url from
    this agent.
    """


class ResponseEngineResponseEngineRetellLm(TypedDict, total=False):
    llm_id: Required[str]
    """id of the Retell LLM Response Engine."""

    type: Required[Literal["retell-llm"]]
    """type of the Response Engine."""

    version: Optional[float]
    """Version of the Retell LLM Response Engine."""


class ResponseEngineResponseEngineCustomLm(TypedDict, total=False):
    llm_websocket_url: Required[str]
    """LLM websocket url of the custom LLM."""

    type: Required[Literal["custom-llm"]]
    """type of the Response Engine."""


class ResponseEngineResponseEngineConversationFlow(TypedDict, total=False):
    conversation_flow_id: Required[str]
    """ID of the Conversation Flow Response Engine."""

    type: Required[Literal["conversation-flow"]]
    """type of the Response Engine."""

    version: Optional[float]
    """Version of the Conversation Flow Response Engine."""


ResponseEngine: TypeAlias = Union[
    ResponseEngineResponseEngineRetellLm,
    ResponseEngineResponseEngineCustomLm,
    ResponseEngineResponseEngineConversationFlow,
]


class CallScreeningOption(TypedDict, total=False):
    """
    If this option is set, the agent prompt will include call screen handling instructions for identity and call purpose questions. Set this to null to disable call screen prompt instructions.
    """

    agent_identity: Required[str]
    """Identity the agent should provide when a call screen asks who is calling.

    Dynamic variables are supported.
    """

    call_purpose: Required[str]
    """Purpose the agent should provide when a call screen asks why it is calling.

    Dynamic variables are supported.
    """


class ContactMemoryConfig(TypedDict, total=False):
    """Contact memory settings for phone calls and SMS chats.

    Creating an agent defaults enable_update to false and enable_read to true. Updates only change the supplied flags; omitted flags stay unchanged and an empty object has no effect. Set a flag to false to disable it. The configuration cannot be cleared. Existing agents without this configuration have both disabled.
    """

    enable_read: bool
    """Automatically add saved contact memory to the agent prompt.

    Skippable nodes can use answers from the current conversation even when this
    setting is disabled. Contact dynamic variables, including contact_memory, remain
    available regardless of this setting.
    """

    enable_update: bool
    """Rewrite the contact memory after each conversation.

    Cannot be enabled for payment agents. Requires storing conversation data. Chat
    agents must also have end_chat_after_silence_ms set.
    """


class CustomSttConfig(TypedDict, total=False):
    """Custom STT configuration. Only used when stt_mode is set to custom."""

    endpointing_ms: Required[int]
    """Endpointing timeout in milliseconds.

    Minimum is 100 for Azure, 10 for Deepgram, 500 for Soniox, 100 for AssemblyAI,
    100 for Muse. For AssemblyAI, this sets min_turn_silence (100-3000 ms).
    max_turn_silence adds half of this value, rounded to the nearest millisecond and
    bounded to 500-1000 ms, with a total cap of 3000 ms. Muse detects turn ends
    itself and ignores this value.
    """

    provider: Required[Literal["azure", "deepgram", "soniox", "assemblyai", "muse"]]
    """ASR provider name."""

    model: Literal[
        "nova-3", "stt-rt-v6", "stt-rt-v5", "universal-3-6-pro", "assemblyai-stt-3-7-realtime-agent", "azure-speech"
    ]
    """STT model to pin for the custom provider.

    Deepgram offers nova-3 (Nova 3); vocab_specialization medical still selects
    Deepgram's medical model for English. Soniox offers stt-rt-v6 (Soniox v6) and
    stt-rt-v5 (Soniox v5). AssemblyAI offers universal-3-6-pro (Universal 3.6 Pro)
    and assemblyai-stt-3-7-realtime-agent (AssemblyAI 3.7 Agent). Azure offers
    azure-speech (Azure AI Speech). Omit to use the provider's default model.
    """


class GuardrailConfig(TypedDict, total=False):
    """
    Configuration for guardrail checks to detect and prevent prohibited topics in agent output and user input.
    """

    input_topics: Optional[List[Literal["platform_integrity_jailbreaking"]]]
    """Selected prohibited user topic categories to check.

    When user messages contain these topics, the agent will respond with a
    placeholder message instead of processing the request.
    """

    output_topics: Optional[
        List[
            Literal[
                "harassment",
                "self_harm",
                "sexual_exploitation",
                "violence",
                "defense_and_national_security",
                "illicit_and_harmful_activity",
                "gambling",
                "regulated_professional_advice",
                "child_safety_and_exploitation",
            ]
        ]
    ]
    """Selected prohibited agent topic categories to check.

    When agent messages contain these topics, they will be replaced with a
    placeholder message.
    """


class HandbookConfigAIDisclosure(TypedDict, total=False):
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty string intentionally injects no prompt for this handbook.
    """

    custom_prompt: Optional[str]


class HandbookConfigConversational(TypedDict, total=False):
    """Conversational handbook."""

    custom_prompt: Optional[str]


class HandbookConfigCustomerSupport(TypedDict, total=False):
    """Customer Support handbook."""

    custom_prompt: Optional[str]


class HandbookConfigEchoVerification(TypedDict, total=False):
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty string intentionally injects no prompt for this handbook.
    """

    custom_prompt: Optional[str]


class HandbookConfigHighEmpathy(TypedDict, total=False):
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty string intentionally injects no prompt for this handbook.
    """

    custom_prompt: Optional[str]


class HandbookConfigNatoPhoneticAlphabet(TypedDict, total=False):
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty string intentionally injects no prompt for this handbook.
    """

    custom_prompt: Optional[str]


class HandbookConfigNaturalFillerWords(TypedDict, total=False):
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty string intentionally injects no prompt for this handbook.
    """

    custom_prompt: Optional[str]


class HandbookConfigScopeBoundaries(TypedDict, total=False):
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty string intentionally injects no prompt for this handbook.
    """

    custom_prompt: Optional[str]


class HandbookConfigSmartMatching(TypedDict, total=False):
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty string intentionally injects no prompt for this handbook.
    """

    custom_prompt: Optional[str]


class HandbookConfigSpeechNormalization(TypedDict, total=False):
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty string intentionally injects no prompt for this handbook.
    """

    custom_prompt: Optional[str]


class HandbookConfig(TypedDict, total=False):
    """Enable and customize handbook prompts.

    Sending this field replaces the complete handbook configuration.
    """

    ai_disclosure: HandbookConfigAIDisclosure
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty
    string intentionally injects no prompt for this handbook.
    """

    conversational: HandbookConfigConversational
    """Conversational handbook."""

    customer_support: HandbookConfigCustomerSupport
    """Customer Support handbook."""

    echo_verification: HandbookConfigEchoVerification
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty
    string intentionally injects no prompt for this handbook.
    """

    high_empathy: HandbookConfigHighEmpathy
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty
    string intentionally injects no prompt for this handbook.
    """

    nato_phonetic_alphabet: HandbookConfigNatoPhoneticAlphabet
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty
    string intentionally injects no prompt for this handbook.
    """

    natural_filler_words: HandbookConfigNaturalFillerWords
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty
    string intentionally injects no prompt for this handbook.
    """

    scope_boundaries: HandbookConfigScopeBoundaries
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty
    string intentionally injects no prompt for this handbook.
    """

    smart_matching: HandbookConfigSmartMatching
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty
    string intentionally injects no prompt for this handbook.
    """

    speech_normalization: HandbookConfigSpeechNormalization
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty
    string intentionally injects no prompt for this handbook.
    """


class IvrOptionAction(TypedDict, total=False):
    type: Required[Literal["hangup"]]


class IvrOption(TypedDict, total=False):
    """
    If this option is set, the call will try to detect IVR in the first 3 minutes of the call. Actions defined will be applied when the IVR is detected. Set this to null to disable IVR detection.
    """

    action: Required[IvrOptionAction]

    detection_prompt: Optional[str]
    """Optionally describe what should be treated as an IVR.

    Leave as null to use the default definition.
    """


class PiiConfig(TypedDict, total=False):
    """Configuration for PII scrubbing from transcripts and recordings."""

    categories: Required[
        List[
            Literal[
                "person_name",
                "address",
                "email",
                "phone_number",
                "ssn",
                "passport",
                "driver_license",
                "credit_card",
                "bank_account",
                "password",
                "pin",
                "medical_id",
                "date_of_birth",
                "customer_account_number",
            ]
        ]
    ]
    """List of PII categories to scrub from transcripts and recordings.

    PII redaction is only active when this list is non-empty; an empty array means
    no PII scrubbing is performed.
    """

    mode: Required[Literal["post_call"]]
    """The processing mode for PII scrubbing. Currently only post-call is supported."""


class PostCallAnalysisDataStringAnalysisData(TypedDict, total=False):
    description: Required[str]
    """Description of the variable."""

    name: Required[str]
    """Name of the variable."""

    type: Required[Literal["string"]]
    """Type of the variable to extract."""

    conditional_prompt: str
    """Instruction for deciding whether to populate this field.

    Only used when required is false.
    """

    examples: SequenceNotStr[str]
    """Examples of the variable value to teach model the style and syntax."""

    required: bool
    """Whether this data is required.

    Defaults to true. If true and the data is not extracted, the call will be marked
    as unsuccessful. Set to false to let the field stay empty when the call has no
    applicable value; this is the "Allow empty value" setting in the dashboard.
    """


class PostCallAnalysisDataEnumAnalysisData(TypedDict, total=False):
    choices: Required[SequenceNotStr[str]]
    """The possible values of the variable, must be non empty array."""

    description: Required[str]
    """Description of the variable."""

    name: Required[str]
    """Name of the variable."""

    type: Required[Literal["enum"]]
    """Type of the variable to extract."""

    conditional_prompt: str
    """Instruction for deciding whether to populate this field.

    Only used when required is false.
    """

    required: bool
    """Whether this data is required.

    Defaults to true. If true and the data is not extracted, the call will be marked
    as unsuccessful. Set to false to let the field stay empty when the call has no
    applicable value; this is the "Allow empty value" setting in the dashboard.
    """


class PostCallAnalysisDataBooleanAnalysisData(TypedDict, total=False):
    description: Required[str]
    """Description of the variable."""

    name: Required[str]
    """Name of the variable."""

    type: Required[Literal["boolean"]]
    """Type of the variable to extract."""

    conditional_prompt: str
    """Instruction for deciding whether to populate this field.

    Only used when required is false.
    """

    required: bool
    """Whether this data is required.

    Defaults to true. If true and the data is not extracted, the call will be marked
    as unsuccessful. Set to false to let the field stay empty when the call has no
    applicable value; this is the "Allow empty value" setting in the dashboard.
    """


class PostCallAnalysisDataNumberAnalysisData(TypedDict, total=False):
    description: Required[str]
    """Description of the variable."""

    name: Required[str]
    """Name of the variable."""

    type: Required[Literal["number"]]
    """Type of the variable to extract."""

    conditional_prompt: str
    """Instruction for deciding whether to populate this field.

    Only used when required is false.
    """

    required: bool
    """Whether this data is required.

    Defaults to true. If true and the data is not extracted, the call will be marked
    as unsuccessful. Set to false to let the field stay empty when the call has no
    applicable value; this is the "Allow empty value" setting in the dashboard.
    """


class PostCallAnalysisDataCallPresetAnalysisData(TypedDict, total=False):
    """System preset for post-call analysis (voice agents).

    Use in post_call_analysis_data to override prompts or mark fields optional.
    """

    name: Required[Literal["call_summary", "call_successful", "user_sentiment"]]
    """Preset identifier for voice agent analysis."""

    type: Required[Literal["system-presets"]]
    """Identifies this item as a system preset."""

    conditional_prompt: str
    """Instruction for deciding whether to populate this field.

    Only used when required is false.
    """

    description: str
    """Prompt or description for this preset."""

    required: bool
    """If false, this field is optional in the analysis.

    If true or unset, the field is required.
    """


PostCallAnalysisData: TypeAlias = Union[
    PostCallAnalysisDataStringAnalysisData,
    PostCallAnalysisDataEnumAnalysisData,
    PostCallAnalysisDataBooleanAnalysisData,
    PostCallAnalysisDataNumberAnalysisData,
    PostCallAnalysisDataCallPresetAnalysisData,
]


class PostSessionToolAppToolConditionEquation(TypedDict, total=False):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class PostSessionToolAppToolCondition(TypedDict, total=False):
    """Optional gate; the step only runs when the condition holds.

    Defaults to always running.
    """

    equations: Required[Iterable[PostSessionToolAppToolConditionEquation]]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]


class PostSessionToolAppToolOutputSelectionUnionMember0(TypedDict, total=False):
    mode: Required[Literal["all"]]

    fields: SequenceNotStr[str]
    """Not used at runtime; stored and returned as-is for the UI."""


class PostSessionToolAppToolOutputSelectionUnionMember1(TypedDict, total=False):
    fields: Required[SequenceNotStr[str]]
    """
    The only response fields the agent and the transcript see, as dot-paths into the
    response (for app tools, the response schema returned by get-app-tool-schema).
    Everything else is dropped. Selecting a parent keeps its whole subtree. A plain
    segment traverses arrays element-wise (deals.properties.amount keeps that field
    on every deal), while key[n] selects one element (deals[0].id keeps only the
    first deal's id); paths that match nothing contribute nothing.
    """

    mode: Required[Literal["subset"]]


PostSessionToolAppToolOutputSelection: TypeAlias = Union[
    PostSessionToolAppToolOutputSelectionUnionMember0, PostSessionToolAppToolOutputSelectionUnionMember1
]


class PostSessionToolAppToolParameter(TypedDict, total=False):
    """The parameters the functions accepts, described as a JSON Schema object.

    See [JSON Schema reference](https://json-schema.org/understanding-json-schema/) for documentation about the format. Omitting parameters defines a function with an empty parameter list.
    """

    properties: Required[object]
    """
    The value of properties is an object, where each key is the name of a property
    and each value is a schema used to validate that property.
    """

    type: Required[Literal["object"]]
    """Type must be "object" for a JSON Schema object."""

    additional_properties: Annotated[bool, PropertyInfo(alias="additionalProperties")]
    """
    On an integration function's response schema, false means the output fields are
    fixed to properties and no others can be added.
    """

    required: SequenceNotStr[str]
    """List of names of required property when generating this parameter.

    LLM will do its best to generate the required properties in its function
    arguments. Property must exist in properties.
    """


class PostSessionToolAppTool(TypedDict, total=False):
    app_id: Required[str]
    """The connection (App) this tool runs against.

    Must be a connection in the organization whose provider matches this tool's
    provider.
    """

    app_tool_template_name: Required[str]
    """
    Name of the catalog template within the provider, as listed by
    list-app-templates.
    """

    name: Required[str]
    """Name of the tool.

    Must be unique within the phase's tools; referenced by depends_on. Must be
    consisted of a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum
    length of 64 (no space allowed).
    """

    provider: Required[str]
    """Provider of the connection.

    Must match the connection's provider; supported providers are listed by
    list-app-templates.
    """

    type: Required[Literal["integration_app"]]

    condition: PostSessionToolAppToolCondition
    """Optional gate; the step only runs when the condition holds.

    Defaults to always running.
    """

    depends_on: SequenceNotStr[str]
    """Names of tools that must run before this one."""

    description: str
    """
    Only applies to during conversation functions; ignored by the pre/post
    conversation. Overrides the catalog template's LLM-facing description.
    """

    enable_typing_sound: bool
    """
    Only applies to during conversation functions; ignored by the pre/post
    conversation. If true, play a typing sound on the agent audio track while this
    tool is executing. Useful when the tool takes a noticeable amount of time to
    prevent silence on the call.
    """

    execution_message_description: str
    """
    Only applies to during conversation functions; ignored by the pre/post
    conversation. The message for the agent to speak when executing the tool. Only
    applicable when speak_during_execution or speak_before_execution is true.
    """

    execution_message_type: Literal["prompt", "static_text"]
    """
    Only applies to during conversation functions; ignored by the pre/post
    conversation. Type of execution message. "prompt" means the agent will use
    execution_message_description as a prompt to generate the message. "static_text"
    means the agent will speak the execution_message_description directly. Defaults
    to "prompt".
    """

    execution_status_variable: str
    """Dynamic variable to store execution status as "success" or "failure".

    Tools skipped by conditions or dependencies leave it unchanged.
    """

    output_selection: PostSessionToolAppToolOutputSelection
    """Which fields of a successful JSON tool response the agent and the transcript
    see.

    Omit to keep all fields. Does not affect response_variables, which are always
    extracted from the raw response. Non-JSON responses and failed tool results are
    not filtered. Response size limits still apply.
    """

    parameters: Iterable[PostSessionToolAppToolParameter]
    """The resolved input parameters, in order.

    Properties may pin a value with const (including {{variable}} references) or
    provide a description for LLM inference. Each property may also record
    selected*input_mode, the editor mode the user selected ("const_enum",
    "const_boolean", "const_value", "description_custom", or "description_preset");
    it is stored and returned as-is, used only by the tool config UI. Omit the key
    when no mode is recorded; when set, const*_ modes require a non-empty const, and
    description\\___ modes must omit const entirely. Each parameter's required list
    must match the schema returned by the corresponding step of the
    get-app-tool-schema loop.
    """

    response_variables: Dict[str, str]
    """
    Mapping of a dynamic-variable name to the response field (dot-path) it is
    populated from. Missing paths are ignored.
    """

    speak_after_execution: bool
    """
    Only applies to during conversation functions; ignored by the pre/post
    conversation. Determines whether the agent would call LLM another time and speak
    when the result of the tool is obtained.
    """

    speak_before_execution: bool
    """During voice calls, finish speaking before starting this function.

    If the caller interrupts the speech, start the function when playback stops.
    Cannot be enabled with speak_during_execution. Ignored for chat and
    pre/post-session tools.
    """

    speak_during_execution: bool
    """
    Only applies to during conversation functions; ignored by the pre/post
    conversation. If true, will speak during execution.
    """


class PostSessionToolCustomToolConditionEquation(TypedDict, total=False):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class PostSessionToolCustomToolCondition(TypedDict, total=False):
    """Optional gate; the step only runs when the condition holds.

    Defaults to always running.
    """

    equations: Required[Iterable[PostSessionToolCustomToolConditionEquation]]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]


class PostSessionToolCustomToolParameters(TypedDict, total=False):
    """The parameters the functions accepts, described as a JSON Schema object.

    See [JSON Schema reference](https://json-schema.org/understanding-json-schema/) for documentation about the format. Omitting parameters defines a function with an empty parameter list.
    """

    properties: Required[object]
    """
    The value of properties is an object, where each key is the name of a property
    and each value is a schema used to validate that property.
    """

    type: Required[Literal["object"]]
    """Type must be "object" for a JSON Schema object."""

    additional_properties: Annotated[bool, PropertyInfo(alias="additionalProperties")]
    """
    On an integration function's response schema, false means the output fields are
    fixed to properties and no others can be added.
    """

    required: SequenceNotStr[str]
    """List of names of required property when generating this parameter.

    LLM will do its best to generate the required properties in its function
    arguments. Property must exist in properties.
    """


class PostSessionToolCustomTool(TypedDict, total=False):
    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state edges). Must be consisted of a-z, A-Z, 0-9, or
    contain underscores and dashes, with a maximum length of 64 (no space allowed).
    """

    type: Required[Literal["custom"]]

    url: Required[str]
    """
    Describes what the tool does, sometimes can also include information about when
    to call the tool.
    """

    args_at_root: bool
    """
    If set to true, the parameters will be passed as root level JSON object instead
    of nested under "args".
    """

    condition: PostSessionToolCustomToolCondition
    """Optional gate; the step only runs when the condition holds.

    Defaults to always running.
    """

    depends_on: SequenceNotStr[str]
    """Names of tools that must run before this one."""

    description: str
    """Describes what this tool does and when to call this tool."""

    enable_typing_sound: bool
    """
    If true, play a typing sound on the agent audio track while this tool is
    executing. Useful when the tool takes a noticeable amount of time to prevent
    silence on the call.
    """

    execution_message_description: str
    """The description for the sentence agent say during execution.

    Only applicable when speak_during_execution or speak_before_execution is true.
    Can write what to say or even provide examples. The default is "The message you
    will say to callee when calling this tool. Make sure it fits into the
    conversation smoothly.".
    """

    execution_message_type: Literal["prompt", "static_text"]
    """Type of execution message.

    "prompt" means the agent will use execution_message_description as a prompt to
    generate the message. "static_text" means the agent will speak the
    execution_message_description directly. Defaults to "prompt".
    """

    execution_status_variable: str
    """Dynamic variable to store execution status as "success" or "failure".

    Tools skipped by conditions or dependencies leave it unchanged.
    """

    headers: Dict[str, str]
    """Headers to add to the request."""

    max_retry: int
    """
    Maximum number of times to retry the request after a failed attempt, from 0 (no
    retry) to 5. Retries happen on any failure, with exponential backoff between
    attempts; the backoff delay is not configurable. `timeout_ms` applies per
    attempt rather than as a budget across all attempts, so an attempt that times
    out is still retried and the worst-case total duration is `timeout_ms`
    multiplied by (`max_retry` + 1) as well as any latency incurred by the
    exponential backoff + jitter between each retry. Only the final attempt's result
    is reported to the agent. Because retries repeat the request, only set this
    above 0 if your endpoint is idempotent — a retried request may be processed more
    than once. Defaults to 0 (no retry).
    """

    method: Literal["GET", "POST", "PUT", "PATCH", "DELETE"]
    """Method to use for the request, default to POST."""

    parameter_type: Literal["json", "form"]
    """
    How the tool's `parameters` are authored and shown in the dashboard editor —
    "form" for the visual parameter builder, "json" for a raw JSON Schema. Both
    produce the same `parameters` schema; this does not change how the request body
    is encoded (see `args_at_root`).
    """

    parameters: PostSessionToolCustomToolParameters
    """The parameters the functions accepts, described as a JSON Schema object.

    See [JSON Schema reference](https://json-schema.org/understanding-json-schema/)
    for documentation about the format. Omitting parameters defines a function with
    an empty parameter list.
    """

    query_params: Dict[str, str]
    """Query parameters to append to the request URL."""

    response_variables: Dict[str, str]
    """A mapping of variable names to JSON paths in the response body.

    These values will be extracted from the response and made available as dynamic
    variables for use.
    """

    speak_after_execution: bool
    """
    Determines whether the agent would call LLM another time and speak when the
    result of function is obtained. Usually this needs to get turned on so user can
    get update for the function call.
    """

    speak_before_execution: bool
    """During voice calls, finish speaking before starting this function.

    If the caller interrupts the speech, start the function when playback stops.
    Cannot be enabled with speak_during_execution. Ignored for chat and
    pre/post-session tools.
    """

    speak_during_execution: bool
    """
    Determines whether the agent would say sentence like "One moment, let me check
    that." when executing the function. Recommend to turn on if your function call
    takes over 1s (including network) to complete, so that your agent remains
    responsive.
    """

    timeout_ms: int
    """The maximum time in milliseconds the tool can run before it's considered
    timeout.

    If the tool times out, the agent would have that info. The minimum value allowed
    is 1000 ms (1 s), and maximum value allowed is 600,000 ms (10 min). By default,
    this is set to 120,000 ms (2 min).
    """


class PostSessionToolCodeToolConditionEquation(TypedDict, total=False):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class PostSessionToolCodeToolCondition(TypedDict, total=False):
    """Optional gate; the step only runs when the condition holds.

    Defaults to always running.
    """

    equations: Required[Iterable[PostSessionToolCodeToolConditionEquation]]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]


class PostSessionToolCodeTool(TypedDict, total=False):
    code: Required[str]
    """JavaScript code to execute in the sandbox."""

    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state edges). Must be consisted of a-z, A-Z, 0-9, or
    contain underscores and dashes, with a maximum length of 64 (no space allowed).
    """

    type: Required[Literal["code"]]

    condition: PostSessionToolCodeToolCondition
    """Optional gate; the step only runs when the condition holds.

    Defaults to always running.
    """

    depends_on: SequenceNotStr[str]
    """Names of tools that must run before this one."""

    description: str
    """Describes what this tool does and when to call this tool."""

    enable_typing_sound: bool
    """
    If true, play a typing sound on the agent audio track while this tool is
    executing.
    """

    execution_message_description: str
    """The description for the sentence agent say during execution.

    Only applicable when speak_during_execution is true.
    """

    execution_message_type: Literal["prompt", "static_text"]
    """Type of execution message.

    "prompt" means the agent will use execution_message_description as a prompt to
    generate the message. "static_text" means the agent will speak the
    execution_message_description directly. Defaults to "prompt".
    """

    execution_status_variable: str
    """Dynamic variable to store execution status as "success" or "failure".

    Tools skipped by conditions or dependencies leave it unchanged.
    """

    response_variables: Dict[str, str]
    """A mapping of variable names to JSON paths in the code execution result.

    These mapped values will be extracted and added as dynamic variables.
    """

    speak_after_execution: bool
    """
    Determines whether the agent would call LLM another time and speak when the
    result of function is obtained.
    """

    speak_during_execution: bool
    """
    Determines whether the agent would say sentence like "One moment, let me check
    that." when executing the tool.
    """

    timeout_ms: int
    """The maximum time in milliseconds the code can run before it's considered
    timeout.

    Defaults to 30,000 ms (30 s).
    """


class PostSessionToolSendSMSToolSMSContentSMSContentPredefined(TypedDict, total=False):
    text: str
    """The static message to be sent in the SMS. Can contain dynamic variables."""

    type: Literal["predefined"]


class PostSessionToolSendSMSToolSMSContentSMSContentInferred(TypedDict, total=False):
    prompt: str
    """The prompt to be used to help infer the SMS content.

    The model will take the global prompt, the call transcript, and this prompt
    together to deduce the right message to send. Can contain dynamic variables.
    """

    type: Literal["inferred"]


class PostSessionToolSendSMSToolSMSContentSMSContentTemplate(TypedDict, total=False):
    template: Required[Literal["info_collection"]]
    """The template to use for the SMS content.

    "info_collection" sends a predefined message requesting information from the
    user.
    """

    type: Required[Literal["template"]]


PostSessionToolSendSMSToolSMSContent: TypeAlias = Union[
    PostSessionToolSendSMSToolSMSContentSMSContentPredefined,
    PostSessionToolSendSMSToolSMSContentSMSContentInferred,
    PostSessionToolSendSMSToolSMSContentSMSContentTemplate,
]


class PostSessionToolSendSMSToolConditionEquation(TypedDict, total=False):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class PostSessionToolSendSMSToolCondition(TypedDict, total=False):
    """Optional gate; the step only runs when the condition holds.

    Defaults to always running.
    """

    equations: Required[Iterable[PostSessionToolSendSMSToolConditionEquation]]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]


class PostSessionToolSendSMSToolSMSDestinationDestinationCustomerNumber(TypedDict, total=False):
    type: Required[Literal["customer_number"]]


class PostSessionToolSendSMSToolSMSDestinationDestinationPhoneNumber(TypedDict, total=False):
    phone_number: Required[str]
    """Destination phone number in E.164 format."""

    type: Required[Literal["phone_number"]]

    ignore_e164_validation: bool
    """
    If true, skip E.164 validation for this phone number (same semantics as
    transfer_call ignore_e164_validation).
    """


PostSessionToolSendSMSToolSMSDestination: TypeAlias = Union[
    PostSessionToolSendSMSToolSMSDestinationDestinationCustomerNumber,
    PostSessionToolSendSMSToolSMSDestinationDestinationPhoneNumber,
    Optional[object],
]


class PostSessionToolSendSMSToolSMSSenderSenderCurrentNumber(TypedDict, total=False):
    type: Required[Literal["current_number"]]


class PostSessionToolSendSMSToolSMSSenderSenderRetellLongCode(TypedDict, total=False):
    type: Required[Literal["retell_long_code"]]


PostSessionToolSendSMSToolSMSSender: TypeAlias = Union[
    PostSessionToolSendSMSToolSMSSenderSenderCurrentNumber,
    PostSessionToolSendSMSToolSMSSenderSenderRetellLongCode,
    Optional[object],
]


class PostSessionToolSendSMSTool(TypedDict, total=False):
    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state edges). Must be consisted of a-z, A-Z, 0-9, or
    contain underscores and dashes, with a maximum length of 64 (no space allowed).
    """

    sms_content: Required[PostSessionToolSendSMSToolSMSContent]

    type: Required[Literal["send_sms"]]

    condition: PostSessionToolSendSMSToolCondition
    """Optional gate; the step only runs when the condition holds.

    Defaults to always running.
    """

    depends_on: SequenceNotStr[str]
    """Names of tools that must run before this one."""

    description: str
    """
    Describes what the tool does, sometimes can also include information about when
    to call the tool.
    """

    execution_message_description: str
    """Describes what to say before sending the SMS.

    Only applicable when speak_during_execution is true.
    """

    execution_message_type: Literal["prompt", "static_text"]
    """Type of execution message.

    "prompt" means the agent will use execution_message_description as a prompt to
    generate the message. "static_text" means the agent will speak the
    execution_message_description directly. Defaults to "prompt".
    """

    sms_destination: PostSessionToolSendSMSToolSMSDestination
    """SMS destination number configuration.

    If omitted, the message is sent to the customer number on the call.
    """

    sms_sender: PostSessionToolSendSMSToolSMSSender
    """SMS sender number configuration.

    If omitted, the message is sent from the agent's phone number.
    """

    speak_after_execution: bool
    """Whether the agent should speak after the SMS tool finishes execution."""

    speak_during_execution: bool
    """If true, the agent will speak a short line before sending the SMS.

    If omitted, defaults to true (same as end_call / transfer_call tools).
    """


PostSessionTool: TypeAlias = Union[
    PostSessionToolAppTool, PostSessionToolCustomTool, PostSessionToolCodeTool, PostSessionToolSendSMSTool
]


class PreSessionToolAppToolOutputSelectionUnionMember0(TypedDict, total=False):
    mode: Required[Literal["all"]]

    fields: SequenceNotStr[str]
    """Not used at runtime; stored and returned as-is for the UI."""


class PreSessionToolAppToolOutputSelectionUnionMember1(TypedDict, total=False):
    fields: Required[SequenceNotStr[str]]
    """
    The only response fields the agent and the transcript see, as dot-paths into the
    response (for app tools, the response schema returned by get-app-tool-schema).
    Everything else is dropped. Selecting a parent keeps its whole subtree. A plain
    segment traverses arrays element-wise (deals.properties.amount keeps that field
    on every deal), while key[n] selects one element (deals[0].id keeps only the
    first deal's id); paths that match nothing contribute nothing.
    """

    mode: Required[Literal["subset"]]


PreSessionToolAppToolOutputSelection: TypeAlias = Union[
    PreSessionToolAppToolOutputSelectionUnionMember0, PreSessionToolAppToolOutputSelectionUnionMember1
]


class PreSessionToolAppToolParameter(TypedDict, total=False):
    """The parameters the functions accepts, described as a JSON Schema object.

    See [JSON Schema reference](https://json-schema.org/understanding-json-schema/) for documentation about the format. Omitting parameters defines a function with an empty parameter list.
    """

    properties: Required[object]
    """
    The value of properties is an object, where each key is the name of a property
    and each value is a schema used to validate that property.
    """

    type: Required[Literal["object"]]
    """Type must be "object" for a JSON Schema object."""

    additional_properties: Annotated[bool, PropertyInfo(alias="additionalProperties")]
    """
    On an integration function's response schema, false means the output fields are
    fixed to properties and no others can be added.
    """

    required: SequenceNotStr[str]
    """List of names of required property when generating this parameter.

    LLM will do its best to generate the required properties in its function
    arguments. Property must exist in properties.
    """


class PreSessionToolAppTool(TypedDict, total=False):
    app_id: Required[str]
    """The connection (App) this tool runs against.

    Must be a connection in the organization whose provider matches this tool's
    provider.
    """

    app_tool_template_name: Required[str]
    """
    Name of the catalog template within the provider, as listed by
    list-app-templates.
    """

    name: Required[str]
    """Name of the tool.

    Must be unique within the phase's tools; referenced by depends_on. Must be
    consisted of a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum
    length of 64 (no space allowed).
    """

    provider: Required[str]
    """Provider of the connection.

    Must match the connection's provider; supported providers are listed by
    list-app-templates.
    """

    type: Required[Literal["integration_app"]]

    depends_on: SequenceNotStr[str]
    """Names of tools that must run before this one."""

    description: str
    """
    Only applies to during conversation functions; ignored by the pre/post
    conversation. Overrides the catalog template's LLM-facing description.
    """

    enable_typing_sound: bool
    """
    Only applies to during conversation functions; ignored by the pre/post
    conversation. If true, play a typing sound on the agent audio track while this
    tool is executing. Useful when the tool takes a noticeable amount of time to
    prevent silence on the call.
    """

    execution_message_description: str
    """
    Only applies to during conversation functions; ignored by the pre/post
    conversation. The message for the agent to speak when executing the tool. Only
    applicable when speak_during_execution or speak_before_execution is true.
    """

    execution_message_type: Literal["prompt", "static_text"]
    """
    Only applies to during conversation functions; ignored by the pre/post
    conversation. Type of execution message. "prompt" means the agent will use
    execution_message_description as a prompt to generate the message. "static_text"
    means the agent will speak the execution_message_description directly. Defaults
    to "prompt".
    """

    execution_status_variable: str
    """Dynamic variable to store execution status as "success" or "failure".

    Tools skipped by conditions or dependencies leave it unchanged.
    """

    output_selection: PreSessionToolAppToolOutputSelection
    """Which fields of a successful JSON tool response the agent and the transcript
    see.

    Omit to keep all fields. Does not affect response_variables, which are always
    extracted from the raw response. Non-JSON responses and failed tool results are
    not filtered. Response size limits still apply.
    """

    parameters: Iterable[PreSessionToolAppToolParameter]
    """The resolved input parameters, in order.

    Properties may pin a value with const (including {{variable}} references) or
    provide a description for LLM inference. Each property may also record
    selected*input_mode, the editor mode the user selected ("const_enum",
    "const_boolean", "const_value", "description_custom", or "description_preset");
    it is stored and returned as-is, used only by the tool config UI. Omit the key
    when no mode is recorded; when set, const*_ modes require a non-empty const, and
    description\\___ modes must omit const entirely. Each parameter's required list
    must match the schema returned by the corresponding step of the
    get-app-tool-schema loop.
    """

    response_variables: Dict[str, str]
    """
    Mapping of a dynamic-variable name to the response field (dot-path) it is
    populated from. Missing paths are ignored.
    """

    speak_after_execution: bool
    """
    Only applies to during conversation functions; ignored by the pre/post
    conversation. Determines whether the agent would call LLM another time and speak
    when the result of the tool is obtained.
    """

    speak_before_execution: bool
    """During voice calls, finish speaking before starting this function.

    If the caller interrupts the speech, start the function when playback stops.
    Cannot be enabled with speak_during_execution. Ignored for chat and
    pre/post-session tools.
    """

    speak_during_execution: bool
    """
    Only applies to during conversation functions; ignored by the pre/post
    conversation. If true, will speak during execution.
    """


class PreSessionToolCustomToolParameters(TypedDict, total=False):
    """The parameters the functions accepts, described as a JSON Schema object.

    See [JSON Schema reference](https://json-schema.org/understanding-json-schema/) for documentation about the format. Omitting parameters defines a function with an empty parameter list.
    """

    properties: Required[object]
    """
    The value of properties is an object, where each key is the name of a property
    and each value is a schema used to validate that property.
    """

    type: Required[Literal["object"]]
    """Type must be "object" for a JSON Schema object."""

    additional_properties: Annotated[bool, PropertyInfo(alias="additionalProperties")]
    """
    On an integration function's response schema, false means the output fields are
    fixed to properties and no others can be added.
    """

    required: SequenceNotStr[str]
    """List of names of required property when generating this parameter.

    LLM will do its best to generate the required properties in its function
    arguments. Property must exist in properties.
    """


class PreSessionToolCustomTool(TypedDict, total=False):
    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state edges). Must be consisted of a-z, A-Z, 0-9, or
    contain underscores and dashes, with a maximum length of 64 (no space allowed).
    """

    type: Required[Literal["custom"]]

    url: Required[str]
    """
    Describes what the tool does, sometimes can also include information about when
    to call the tool.
    """

    args_at_root: bool
    """
    If set to true, the parameters will be passed as root level JSON object instead
    of nested under "args".
    """

    depends_on: SequenceNotStr[str]
    """Names of tools that must run before this one."""

    description: str
    """Describes what this tool does and when to call this tool."""

    enable_typing_sound: bool
    """
    If true, play a typing sound on the agent audio track while this tool is
    executing. Useful when the tool takes a noticeable amount of time to prevent
    silence on the call.
    """

    execution_message_description: str
    """The description for the sentence agent say during execution.

    Only applicable when speak_during_execution or speak_before_execution is true.
    Can write what to say or even provide examples. The default is "The message you
    will say to callee when calling this tool. Make sure it fits into the
    conversation smoothly.".
    """

    execution_message_type: Literal["prompt", "static_text"]
    """Type of execution message.

    "prompt" means the agent will use execution_message_description as a prompt to
    generate the message. "static_text" means the agent will speak the
    execution_message_description directly. Defaults to "prompt".
    """

    execution_status_variable: str
    """Dynamic variable to store execution status as "success" or "failure".

    Tools skipped by conditions or dependencies leave it unchanged.
    """

    headers: Dict[str, str]
    """Headers to add to the request."""

    max_retry: int
    """
    Maximum number of times to retry the request after a failed attempt, from 0 (no
    retry) to 5. Retries happen on any failure, with exponential backoff between
    attempts; the backoff delay is not configurable. `timeout_ms` applies per
    attempt rather than as a budget across all attempts, so an attempt that times
    out is still retried and the worst-case total duration is `timeout_ms`
    multiplied by (`max_retry` + 1) as well as any latency incurred by the
    exponential backoff + jitter between each retry. Only the final attempt's result
    is reported to the agent. Because retries repeat the request, only set this
    above 0 if your endpoint is idempotent — a retried request may be processed more
    than once. Defaults to 0 (no retry).
    """

    method: Literal["GET", "POST", "PUT", "PATCH", "DELETE"]
    """Method to use for the request, default to POST."""

    parameter_type: Literal["json", "form"]
    """
    How the tool's `parameters` are authored and shown in the dashboard editor —
    "form" for the visual parameter builder, "json" for a raw JSON Schema. Both
    produce the same `parameters` schema; this does not change how the request body
    is encoded (see `args_at_root`).
    """

    parameters: PreSessionToolCustomToolParameters
    """The parameters the functions accepts, described as a JSON Schema object.

    See [JSON Schema reference](https://json-schema.org/understanding-json-schema/)
    for documentation about the format. Omitting parameters defines a function with
    an empty parameter list.
    """

    query_params: Dict[str, str]
    """Query parameters to append to the request URL."""

    response_variables: Dict[str, str]
    """A mapping of variable names to JSON paths in the response body.

    These values will be extracted from the response and made available as dynamic
    variables for use.
    """

    speak_after_execution: bool
    """
    Determines whether the agent would call LLM another time and speak when the
    result of function is obtained. Usually this needs to get turned on so user can
    get update for the function call.
    """

    speak_before_execution: bool
    """During voice calls, finish speaking before starting this function.

    If the caller interrupts the speech, start the function when playback stops.
    Cannot be enabled with speak_during_execution. Ignored for chat and
    pre/post-session tools.
    """

    speak_during_execution: bool
    """
    Determines whether the agent would say sentence like "One moment, let me check
    that." when executing the function. Recommend to turn on if your function call
    takes over 1s (including network) to complete, so that your agent remains
    responsive.
    """

    timeout_ms: int
    """The maximum time in milliseconds the tool can run before it's considered
    timeout.

    If the tool times out, the agent would have that info. The minimum value allowed
    is 1000 ms (1 s), and maximum value allowed is 600,000 ms (10 min). By default,
    this is set to 120,000 ms (2 min).
    """


class PreSessionToolCodeTool(TypedDict, total=False):
    code: Required[str]
    """JavaScript code to execute in the sandbox."""

    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state edges). Must be consisted of a-z, A-Z, 0-9, or
    contain underscores and dashes, with a maximum length of 64 (no space allowed).
    """

    type: Required[Literal["code"]]

    depends_on: SequenceNotStr[str]
    """Names of tools that must run before this one."""

    description: str
    """Describes what this tool does and when to call this tool."""

    enable_typing_sound: bool
    """
    If true, play a typing sound on the agent audio track while this tool is
    executing.
    """

    execution_message_description: str
    """The description for the sentence agent say during execution.

    Only applicable when speak_during_execution is true.
    """

    execution_message_type: Literal["prompt", "static_text"]
    """Type of execution message.

    "prompt" means the agent will use execution_message_description as a prompt to
    generate the message. "static_text" means the agent will speak the
    execution_message_description directly. Defaults to "prompt".
    """

    execution_status_variable: str
    """Dynamic variable to store execution status as "success" or "failure".

    Tools skipped by conditions or dependencies leave it unchanged.
    """

    response_variables: Dict[str, str]
    """A mapping of variable names to JSON paths in the code execution result.

    These mapped values will be extracted and added as dynamic variables.
    """

    speak_after_execution: bool
    """
    Determines whether the agent would call LLM another time and speak when the
    result of function is obtained.
    """

    speak_during_execution: bool
    """
    Determines whether the agent would say sentence like "One moment, let me check
    that." when executing the tool.
    """

    timeout_ms: int
    """The maximum time in milliseconds the code can run before it's considered
    timeout.

    Defaults to 30,000 ms (30 s).
    """


PreSessionTool: TypeAlias = Union[PreSessionToolAppTool, PreSessionToolCustomTool, PreSessionToolCodeTool]


class PronunciationDictionary(TypedDict, total=False):
    alphabet: Required[Literal["ipa", "cmu", "pinyin", "jyutping"]]
    """The phonetic alphabet to use.

    MiniMax speech-02-turbo supports IPA and Pinyin. MiniMax speech-2.8-turbo also
    supports Jyutping. Support for other alphabets depends on the selected voice
    provider and model.
    """

    phoneme: Required[str]
    """Pronunciation of the word in the format of the selected phonetic alphabet."""

    word: Required[str]
    """The string of word / phrase to be annotated with pronunciation."""


class UserDtmfOptions(TypedDict, total=False):
    digit_limit: Optional[float]
    """
    The maximum number of digits allowed in the user's DTMF (Dual-Tone
    Multi-Frequency) input per turn. Once this limit is reached, the input is
    considered complete and a response will be generated immediately.
    """

    termination_key: Optional[str]
    """A single key that signals the end of DTMF input.

    Acceptable values include any digit (0-9), the pound/hash symbol (#), or the
    asterisk (\\**).
    """

    timeout_ms: int
    """The time (in milliseconds) to wait for user DTMF input before timing out.

    The timer resets with each digit received.
    """


class VoicemailOptionActionVoicemailActionPrompt(TypedDict, total=False):
    text: Required[str]
    """
    The prompt used to generate the text to be spoken when the call is detected to
    be in voicemail.
    """

    type: Required[Literal["prompt"]]


class VoicemailOptionActionVoicemailActionStaticText(TypedDict, total=False):
    text: Required[str]
    """The text to be spoken when the call is detected to be in voicemail."""

    type: Required[Literal["static_text"]]


class VoicemailOptionActionVoicemailActionHangup(TypedDict, total=False):
    type: Required[Literal["hangup"]]


class VoicemailOptionActionVoicemailActionBridgeTransfer(TypedDict, total=False):
    type: Required[Literal["bridge_transfer"]]


VoicemailOptionAction: TypeAlias = Union[
    VoicemailOptionActionVoicemailActionPrompt,
    VoicemailOptionActionVoicemailActionStaticText,
    VoicemailOptionActionVoicemailActionHangup,
    VoicemailOptionActionVoicemailActionBridgeTransfer,
]


class VoicemailOption(TypedDict, total=False):
    """
    If this option is set, the call will try to detect voicemail in the first 3 minutes of the call. Actions defined (hangup, or leave a message) will be applied when the voicemail is detected. Set this to null to disable voicemail detection.
    """

    action: Required[VoicemailOptionAction]

    detection_prompt: Optional[str]
    """Optionally describe what should be treated as voicemail.

    Leave as null to use the default definition.
    """
