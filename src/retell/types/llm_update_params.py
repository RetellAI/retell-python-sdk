# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = [
    "LlmUpdateParams",
    "GeneralTool",
    "GeneralToolEscalateChatTool",
    "GeneralToolEscalateChatToolDestination",
    "GeneralToolEscalateChatToolDestinationDestination",
    "GeneralToolEscalateChatToolDestinationDestinationParameters",
    "GeneralToolEscalateChatToolHandoffMessage",
    "GeneralToolEscalateChatToolHandoffMessageNodeInstructionPrompt",
    "GeneralToolEscalateChatToolHandoffMessageNodeInstructionStaticText",
    "GeneralToolEndCallTool",
    "GeneralToolTransferCallTool",
    "GeneralToolTransferCallToolTransferDestination",
    "GeneralToolTransferCallToolTransferDestinationTransferDestinationPredefined",
    "GeneralToolTransferCallToolTransferDestinationTransferDestinationInferred",
    "GeneralToolTransferCallToolTransferOption",
    "GeneralToolTransferCallToolTransferOptionTransferOptionColdTransfer",
    "GeneralToolTransferCallToolTransferOptionTransferOptionWarmTransfer",
    "GeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferIvrOption",
    "GeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOption",
    "GeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOptionWarmTransferPrompt",
    "GeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOptionWarmTransferStaticMessage",
    "GeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOption",
    "GeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOptionWarmTransferPrompt",
    "GeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOptionWarmTransferStaticMessage",
    "GeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransfer",
    "GeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferAgenticTransferConfig",
    "GeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferAgenticTransferConfigTransferAgent",
    "GeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOption",
    "GeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOptionWarmTransferPrompt",
    "GeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOptionWarmTransferStaticMessage",
    "GeneralToolAgentSwapTool",
    "GeneralToolPressDigitTool",
    "GeneralToolSendSMSTool",
    "GeneralToolSendSMSToolSMSContent",
    "GeneralToolSendSMSToolSMSContentSMSContentPredefined",
    "GeneralToolSendSMSToolSMSContentSMSContentInferred",
    "GeneralToolSendSMSToolSMSContentSMSContentTemplate",
    "GeneralToolSendSMSToolSMSDestination",
    "GeneralToolSendSMSToolSMSDestinationDestinationCustomerNumber",
    "GeneralToolSendSMSToolSMSDestinationDestinationPhoneNumber",
    "GeneralToolSendSMSToolSMSSender",
    "GeneralToolSendSMSToolSMSSenderSenderCurrentNumber",
    "GeneralToolSendSMSToolSMSSenderSenderRetellLongCode",
    "GeneralToolCustomTool",
    "GeneralToolCustomToolParameters",
    "GeneralToolCodeTool",
    "GeneralToolExtractDynamicVariableTool",
    "GeneralToolExtractDynamicVariableToolVariable",
    "GeneralToolExtractDynamicVariableToolVariableStringAnalysisData",
    "GeneralToolExtractDynamicVariableToolVariableEnumAnalysisData",
    "GeneralToolExtractDynamicVariableToolVariableBooleanAnalysisData",
    "GeneralToolExtractDynamicVariableToolVariableNumberAnalysisData",
    "GeneralToolBridgeTransferTool",
    "GeneralToolCancelTransferTool",
    "GeneralToolMcpTool",
    "GeneralToolAppTool",
    "GeneralToolAppToolOutputSelection",
    "GeneralToolAppToolOutputSelectionUnionMember0",
    "GeneralToolAppToolOutputSelectionUnionMember1",
    "GeneralToolAppToolParameter",
    "KBConfig",
    "Mcp",
    "ModelConfig",
    "ModelConfigCascadingModelConfig",
    "ModelConfigCascadingModelConfigBackup",
    "ModelConfigCascadingModelConfigBackupBackupModelRef",
    "ModelConfigCascadingModelConfigPrimary",
    "ModelConfigS2SModelConfig",
    "ModelConfigS2SModelConfigPrimary",
    "ModelConfigDuplexModelConfig",
    "ModelConfigDuplexModelConfigBackend",
    "ModelConfigDuplexModelConfigBackup",
    "ModelConfigDuplexModelConfigBackupBackupModelRef",
    "ModelConfigDuplexModelConfigPrimary",
    "State",
    "StateEdge",
    "StateEdgeParameters",
    "StateTool",
    "StateToolEscalateChatTool",
    "StateToolEscalateChatToolDestination",
    "StateToolEscalateChatToolDestinationDestination",
    "StateToolEscalateChatToolDestinationDestinationParameters",
    "StateToolEscalateChatToolHandoffMessage",
    "StateToolEscalateChatToolHandoffMessageNodeInstructionPrompt",
    "StateToolEscalateChatToolHandoffMessageNodeInstructionStaticText",
    "StateToolEndCallTool",
    "StateToolTransferCallTool",
    "StateToolTransferCallToolTransferDestination",
    "StateToolTransferCallToolTransferDestinationTransferDestinationPredefined",
    "StateToolTransferCallToolTransferDestinationTransferDestinationInferred",
    "StateToolTransferCallToolTransferOption",
    "StateToolTransferCallToolTransferOptionTransferOptionColdTransfer",
    "StateToolTransferCallToolTransferOptionTransferOptionWarmTransfer",
    "StateToolTransferCallToolTransferOptionTransferOptionWarmTransferIvrOption",
    "StateToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOption",
    "StateToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOptionWarmTransferPrompt",
    "StateToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOptionWarmTransferStaticMessage",
    "StateToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOption",
    "StateToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOptionWarmTransferPrompt",
    "StateToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOptionWarmTransferStaticMessage",
    "StateToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransfer",
    "StateToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferAgenticTransferConfig",
    "StateToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferAgenticTransferConfigTransferAgent",
    "StateToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOption",
    "StateToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOptionWarmTransferPrompt",
    "StateToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOptionWarmTransferStaticMessage",
    "StateToolAgentSwapTool",
    "StateToolPressDigitTool",
    "StateToolSendSMSTool",
    "StateToolSendSMSToolSMSContent",
    "StateToolSendSMSToolSMSContentSMSContentPredefined",
    "StateToolSendSMSToolSMSContentSMSContentInferred",
    "StateToolSendSMSToolSMSContentSMSContentTemplate",
    "StateToolSendSMSToolSMSDestination",
    "StateToolSendSMSToolSMSDestinationDestinationCustomerNumber",
    "StateToolSendSMSToolSMSDestinationDestinationPhoneNumber",
    "StateToolSendSMSToolSMSSender",
    "StateToolSendSMSToolSMSSenderSenderCurrentNumber",
    "StateToolSendSMSToolSMSSenderSenderRetellLongCode",
    "StateToolCustomTool",
    "StateToolCustomToolParameters",
    "StateToolCodeTool",
    "StateToolExtractDynamicVariableTool",
    "StateToolExtractDynamicVariableToolVariable",
    "StateToolExtractDynamicVariableToolVariableStringAnalysisData",
    "StateToolExtractDynamicVariableToolVariableEnumAnalysisData",
    "StateToolExtractDynamicVariableToolVariableBooleanAnalysisData",
    "StateToolExtractDynamicVariableToolVariableNumberAnalysisData",
    "StateToolBridgeTransferTool",
    "StateToolCancelTransferTool",
    "StateToolMcpTool",
    "StateToolAppTool",
    "StateToolAppToolOutputSelection",
    "StateToolAppToolOutputSelectionUnionMember0",
    "StateToolAppToolOutputSelectionUnionMember1",
    "StateToolAppToolParameter",
]


class LlmUpdateParams(TypedDict, total=False):
    version: int
    """
    Retell LLM version to update, such as the `version` in an agent's
    `response_engine`. Defaults to the latest version.
    """

    allow_begin_message_interruption: Optional[bool]
    """
    If set to false, the user cannot interrupt the agent's opening message, whether
    it is the begin_message or generated by the LLM. This also covers the opening
    said after begin_after_user_silence_ms. DTMF still interrupts if
    allow_dtmf_interruption is true. Speech said during the opening is still
    transcribed. trigger_response from the update live call API is ignored during
    the opening. Does not apply to duplex models. Default to true.
    """

    begin_after_user_silence_ms: Optional[int]
    """
    If set, the AI will begin the conversation after waiting for the user for the
    duration (in milliseconds) specified by this attribute. This only applies if the
    agent is configured to wait for the user to speak first. If not set, the agent
    will wait indefinitely for the user to speak.
    """

    begin_message: Optional[str]
    """First utterance said by the agent in the call.

    If not set, LLM will dynamically generate a message. If set to "", agent will
    wait for user to speak first.
    """

    default_dynamic_variables: Optional[Dict[str, str]]
    """Default dynamic variables represented as key-value pairs of strings.

    These are injected into your Retell LLM prompt and tool description when
    specific values are not provided in a request. Only applicable for Retell LLM.
    """

    general_prompt: Optional[str]
    """General prompt appended to system prompt no matter what state the agent is in.

    - System prompt (with state) = general prompt + state prompt.
    - System prompt (no state) = general prompt.
    """

    general_tools: Optional[Iterable[GeneralTool]]
    """A list of tools the model may call (to get external knowledge, call API, etc).

    You can select from some common predefined tools like end call, transfer call,
    etc; or you can create your own custom tool for the LLM to use.

    - Tools of LLM (with state) = general tools + state tools + state transitions
    - Tools of LLM (no state) = general tools

    In agent_override.retell_llm, this replaces the saved general tools for that
    call only. Omit to keep the saved tools. Send [] or null to disable all general
    tools. To disable one tool, send the complete list of tools to keep. State tools
    and state transitions are unchanged. This override is not allowed when
    authenticating with a public key.
    """

    is_transfer_llm: Optional[bool]
    """Whether this Retell LLM is used for warm transfer.

    Can only be set at creation, and is ignored on update.
    """

    kb_config: Optional[KBConfig]
    """Knowledge base configuration for RAG retrieval."""

    knowledge_base_ids: Optional[SequenceNotStr[str]]
    """A list of knowledge base ids to use for this resource."""

    mcps: Optional[Iterable[Mcp]]
    """A list of MCPs to use for this LLM."""

    model_config: ModelConfig
    """Model settings for the response engine.

    type decides which models primary and backup accept. On update, each top-level
    key replaces the current one and omitted keys are kept; set backup to null to
    remove it. Changing type requires primary and clears backup, while temperature
    carries over. In agent_override, type is required whenever primary is set;
    setting backup to null disables it for that call only.
    """

    start_speaker: Literal["user", "agent"]
    """The speaker who starts the conversation.

    Required. Must be either 'user' or 'agent'.
    """

    starting_state: Optional[str]
    """Name of the starting state. Required if states is not empty."""

    states: Optional[Iterable[State]]
    """States of the LLM.

    This is to help reduce prompt length and tool choices when the call can be
    broken into distinct states. With shorter prompts and less tools, the LLM can
    better focus and follow the rules, minimizing hallucination. If this field is
    not set, the agent would only have general prompt and general tools (essentially
    one state).
    """

    voice_prompt: Optional[str]
    """
    Prompt for the voice model when model_config.type is duplex: the agent's
    persona, speaking style, and when to hand a request to the backend.
    general_prompt is the backend's prompt, so put procedures, tool rules, and
    business facts there. At most 15,000 tokens. Required for duplex. Kept when you
    switch models.
    """


class GeneralToolEscalateChatToolDestinationDestinationParameters(TypedDict, total=False):
    """
    Customer-defined fields nested in args on chat_transfer_requested events, in the same format as custom function parameters. A property with const is sent as that fixed value, with dynamic variables such as {{customer_id}} resolved. Any other property is inferred by the LLM from its description.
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


class GeneralToolEscalateChatToolDestinationDestination(TypedDict, total=False):
    method: Required[Literal["POST", "PUT"]]

    url: Required[str]
    """Customer webhook URL for transfer requests and forwarded SMS messages."""

    headers: Dict[str, str]

    max_retry: int

    parameters: GeneralToolEscalateChatToolDestinationDestinationParameters
    """
    Customer-defined fields nested in args on chat_transfer_requested events, in the
    same format as custom function parameters. A property with const is sent as that
    fixed value, with dynamic variables such as {{customer_id}} resolved. Any other
    property is inferred by the LLM from its description.
    """

    query_params: Dict[str, str]

    timeout_ms: int


class GeneralToolEscalateChatToolDestination(TypedDict, total=False):
    destination: Required[GeneralToolEscalateChatToolDestinationDestination]

    type: Required[Literal["webhook"]]


class GeneralToolEscalateChatToolHandoffMessageNodeInstructionPrompt(TypedDict, total=False):
    text: Required[str]
    """The prompt text for the instruction"""

    type: Required[Literal["prompt"]]
    """Type of instruction"""


class GeneralToolEscalateChatToolHandoffMessageNodeInstructionStaticText(TypedDict, total=False):
    text: Required[str]
    """The static text for the instruction"""

    type: Required[Literal["static_text"]]
    """Type of instruction"""


GeneralToolEscalateChatToolHandoffMessage: TypeAlias = Union[
    GeneralToolEscalateChatToolHandoffMessageNodeInstructionPrompt,
    GeneralToolEscalateChatToolHandoffMessageNodeInstructionStaticText,
]


class GeneralToolEscalateChatTool(TypedDict, total=False):
    destination: Required[GeneralToolEscalateChatToolDestination]

    handoff_message: Required[GeneralToolEscalateChatToolHandoffMessage]
    """
    What the agent says once the destination webhook returns a 2xx response, right
    before the human takes over.
    """

    name: Required[str]

    type: Required[Literal["escalate_chat"]]

    description: str


class GeneralToolEndCallTool(TypedDict, total=False):
    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state transitions). Must be consisted of a-z, A-Z, 0-9, or
    contain underscores and dashes, with a maximum length of 64 (no space allowed).
    """

    type: Required[Literal["end_call"]]

    custom_sip_headers: Dict[str, str]
    """Custom SIP headers sent on the outgoing BYE when ending the call.

    Header names must start with X- or x-. Supports dynamic variables.
    """

    description: str
    """
    Describes what the tool does, sometimes can also include information about when
    to call the tool.
    """

    execution_message_description: str
    """Describes what to say to user when ending the call.

    Only applicable when speak_during_execution is true.
    """

    execution_message_type: Literal["prompt", "static_text"]
    """Type of execution message.

    "prompt" means the agent will use execution_message_description as a prompt to
    generate the message. "static_text" means the agent will speak the
    execution_message_description directly. Defaults to "prompt".
    """

    speak_during_execution: bool
    """If true, will speak during execution."""


class GeneralToolTransferCallToolTransferDestinationTransferDestinationPredefined(TypedDict, total=False):
    number: Required[str]
    """
    The number to transfer to in E.164 format or a dynamic variable like
    {{transfer_number}}.
    """

    type: Required[Literal["predefined"]]
    """The type of transfer destination."""

    extension: str
    """Extension digits to dial after the main number connects.

    Sent via DTMF. Allow digits, '\\**', '#', or a dynamic variable like
    {{extension}}.
    """


class GeneralToolTransferCallToolTransferDestinationTransferDestinationInferred(TypedDict, total=False):
    prompt: Required[str]
    """The prompt to be used to help infer the transfer destination.

    The model will take the global prompt, the call transcript, and this prompt
    together to deduce the right number to transfer to. Can contain dynamic
    variables.
    """

    type: Required[Literal["inferred"]]
    """The type of transfer destination."""


GeneralToolTransferCallToolTransferDestination: TypeAlias = Union[
    GeneralToolTransferCallToolTransferDestinationTransferDestinationPredefined,
    GeneralToolTransferCallToolTransferDestinationTransferDestinationInferred,
]


class GeneralToolTransferCallToolTransferOptionTransferOptionColdTransfer(TypedDict, total=False):
    type: Required[Literal["cold_transfer"]]
    """The type of the transfer."""

    cold_transfer_mode: Literal["sip_refer", "sip_invite"]
    """The mode of the cold transfer.

    If set to `sip_refer`, will use SIP REFER to transfer the call. If set to
    `sip_invite`, will use SIP INVITE to transfer the call.
    """

    custom_on_hold_music_asset_id: str
    """Asset ID of the uploaded hold music to play.

    Required when `on_hold_music` is `custom`. Must reference an audio asset owned
    by the organization (see create-asset).
    """

    on_hold_music: Literal["none", "relaxing_sound", "uplifting_beats", "ringtone", "custom"]
    """The music to play while the caller is being transferred.

    If omitted, preserves the existing transfer audio behavior. Use `custom`
    together with `custom_on_hold_music_asset_id` to play an uploaded audio asset.
    """

    show_transferee_as_caller: bool
    """
    If set to true, will show transferee (the user, not the AI agent) as caller when
    transferring. Requires the telephony side to support caller id override. Retell
    Twilio numbers support this option. This parameter takes effect only when
    `cold_transfer_mode` is set to `sip_invite`. When using `sip_refer`, this option
    is not available. Retell Twilio numbers always use user's number as the caller
    id when using `sip refer` cold transfer mode.
    """

    transfer_ring_duration_ms: int
    """Override the ring duration for this specific transfer, in milliseconds.

    If not set, falls back to the agent-level `ring_duration_ms`.
    """


class GeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferIvrOption(TypedDict, total=False):
    """IVR navigation option to run when doing human detection.

    This prompt will guide the AI on how to navigate the IVR system.
    """

    prompt: str
    """The prompt to be used for warm handoff. Can contain dynamic variables."""

    type: Literal["prompt"]


class GeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOptionWarmTransferPrompt(
    TypedDict, total=False
):
    prompt: str
    """The prompt to be used for warm handoff. Can contain dynamic variables."""

    type: Literal["prompt"]


class GeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOptionWarmTransferStaticMessage(
    TypedDict, total=False
):
    message: str
    """The static message to be used for warm handoff. Can contain dynamic variables."""

    type: Literal["static_message"]


GeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOption: TypeAlias = Union[
    GeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOptionWarmTransferPrompt,
    GeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOptionWarmTransferStaticMessage,
]


class GeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOptionWarmTransferPrompt(
    TypedDict, total=False
):
    prompt: str
    """The prompt to be used for warm handoff. Can contain dynamic variables."""

    type: Literal["prompt"]


class GeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOptionWarmTransferStaticMessage(
    TypedDict, total=False
):
    message: str
    """The static message to be used for warm handoff. Can contain dynamic variables."""

    type: Literal["static_message"]


GeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOption: TypeAlias = Union[
    GeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOptionWarmTransferPrompt,
    GeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOptionWarmTransferStaticMessage,
]


class GeneralToolTransferCallToolTransferOptionTransferOptionWarmTransfer(TypedDict, total=False):
    type: Required[Literal["warm_transfer"]]
    """The type of the transfer."""

    agent_detection_timeout_ms: float
    """The time to wait before considering transfer fails."""

    custom_on_hold_music_asset_id: str
    """Asset ID of the uploaded hold music to play.

    Required when `on_hold_music` is `custom`. Must reference an audio asset owned
    by the organization (see create-asset).
    """

    enable_bridge_audio_cue: bool
    """Whether to play an audio cue when bridging the call. Defaults to true."""

    ivr_option: GeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferIvrOption
    """IVR navigation option to run when doing human detection.

    This prompt will guide the AI on how to navigate the IVR system.
    """

    on_hold_music: Literal["none", "relaxing_sound", "uplifting_beats", "ringtone", "custom"]
    """The music to play while the caller is being transferred.

    Use `custom` together with `custom_on_hold_music_asset_id` to play an uploaded
    audio asset.
    """

    opt_out_human_detection: bool
    """If true, skips human detection during the transfer. Defaults to false."""

    private_handoff_option: GeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOption
    """
    If set, when transfer is connected, will say the handoff message only to the
    agent receiving the transfer. Can leave either a static message or a dynamic one
    based on prompt. Set to null to disable warm handoff.
    """

    public_handoff_option: GeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOption
    """
    If set, when transfer is successful, will say the handoff message to both the
    transferee and the agent receiving the transfer. Can leave either a static
    message or a dynamic one based on prompt. Set to null to disable warm handoff.
    """

    show_transferee_as_caller: bool
    """
    If set to true, will show transferee (the user, not the AI agent) as caller when
    transferring, requires the telephony side to support caller id override. Retell
    Twilio numbers support this option.
    """

    transfer_ring_duration_ms: int
    """Override the ring duration for this specific transfer, in milliseconds.

    If not set, falls back to the agent-level `ring_duration_ms`.
    """


class GeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferAgenticTransferConfigTransferAgent(
    TypedDict, total=False
):
    """The agent that will mediate the transfer decision."""

    agent_id: Required[str]
    """The agent ID of the transfer agent.

    This agent must have isTransferAgent set to true and should use bridge_transfer
    and cancel_transfer tools (for Retell LLM) or BridgeTransferNode and
    CancelTransferNode (for Conversation Flow).
    """

    agent_version: Required[Union[str, int]]
    """The version of the transfer agent to use."""


class GeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferAgenticTransferConfig(
    TypedDict, total=False
):
    """Configuration for agentic warm transfer. Required for agentic warm transfer."""

    action_on_timeout: Literal["bridge_transfer", "cancel_transfer"]
    """The action to take when the transfer agent times out without making a decision.

    Defaults to cancel_transfer.
    """

    transfer_agent: (
        GeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferAgenticTransferConfigTransferAgent
    )
    """The agent that will mediate the transfer decision."""

    transfer_timeout_ms: float
    """
    The maximum time to wait for the transfer agent to make a decision, in
    milliseconds. Defaults to 30000 (30 seconds).
    """


class GeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOptionWarmTransferPrompt(
    TypedDict, total=False
):
    prompt: str
    """The prompt to be used for warm handoff. Can contain dynamic variables."""

    type: Literal["prompt"]


class GeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOptionWarmTransferStaticMessage(
    TypedDict, total=False
):
    message: str
    """The static message to be used for warm handoff. Can contain dynamic variables."""

    type: Literal["static_message"]


GeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOption: TypeAlias = Union[
    GeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOptionWarmTransferPrompt,
    GeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOptionWarmTransferStaticMessage,
]


class GeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransfer(TypedDict, total=False):
    agentic_transfer_config: Required[
        GeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferAgenticTransferConfig
    ]
    """Configuration for agentic warm transfer. Required for agentic warm transfer."""

    type: Required[Literal["agentic_warm_transfer"]]
    """The type of the transfer."""

    custom_on_hold_music_asset_id: str
    """Asset ID of the uploaded hold music to play.

    Required when `on_hold_music` is `custom`. Must reference an audio asset owned
    by the organization (see create-asset).
    """

    enable_bridge_audio_cue: bool
    """Whether to play an audio cue when bridging the call. Defaults to true."""

    on_hold_music: Literal["none", "relaxing_sound", "uplifting_beats", "ringtone", "custom"]
    """The music to play while the caller is being transferred.

    Use `custom` together with `custom_on_hold_music_asset_id` to play an uploaded
    audio asset.
    """

    public_handoff_option: GeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOption
    """
    If set, when transfer is successful, will say the handoff message to both the
    transferee and the agent receiving the transfer. Can leave either a static
    message or a dynamic one based on prompt. Set to null to disable warm handoff.
    """

    show_transferee_as_caller: bool
    """
    If set to true, will show transferee (the user, not the AI agent) as caller when
    transferring, requires the telephony side to support caller id override. Retell
    Twilio numbers support this option.
    """

    transfer_ring_duration_ms: int
    """Override the ring duration for this specific transfer, in milliseconds.

    If not set, falls back to the agent-level `ring_duration_ms`.
    """


GeneralToolTransferCallToolTransferOption: TypeAlias = Union[
    GeneralToolTransferCallToolTransferOptionTransferOptionColdTransfer,
    GeneralToolTransferCallToolTransferOptionTransferOptionWarmTransfer,
    GeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransfer,
]


class GeneralToolTransferCallTool(TypedDict, total=False):
    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state edges).
    """

    transfer_destination: Required[GeneralToolTransferCallToolTransferDestination]

    transfer_option: Required[GeneralToolTransferCallToolTransferOption]

    type: Required[Literal["transfer_call"]]

    custom_sip_headers: Dict[str, str]
    """Custom SIP headers to be added to the call."""

    description: str
    """
    Describes what the tool does, sometimes can also include information about when
    to call the tool.
    """

    execution_message_description: str
    """Describes what to say to user when transferring the call.

    Only applicable when speak_during_execution is true.
    """

    execution_message_type: Literal["prompt", "static_text"]
    """Type of execution message.

    "prompt" means the agent will use execution_message_description as a prompt to
    generate the message. "static_text" means the agent will speak the
    execution_message_description directly. Defaults to "prompt".
    """

    ignore_e164_validation: bool
    """If true, the e.164 validation will be ignored for the from_number.

    This can be useful when you want to dial to internal pseudo numbers. This only
    applies when you are using custom telephony and does not apply when you are
    using Retell Telephony. If omitted, the default value is false.
    """

    speak_during_execution: bool
    """If true, will speak during execution."""


class GeneralToolAgentSwapTool(TypedDict, total=False):
    agent_id: Required[str]
    """The id of the agent to swap to, or a dynamic variable like {{target_agent_id}}."""

    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state edges).
    """

    post_call_analysis_setting: Required[Literal["both_agents", "only_destination_agent"]]
    """Post call analysis setting for the agent swap."""

    type: Required[Literal["agent_swap"]]

    agent_version: Union[str, int]
    """The version of the agent to swap to.

    If not specified, will use the latest version.
    """

    description: str
    """
    Describes what the tool does, sometimes can also include information about when
    to call the tool.
    """

    execution_message_description: str
    """The message for the agent to speak when executing agent swap."""

    execution_message_type: Literal["prompt", "static_text"]
    """Type of execution message.

    "prompt" means the agent will use execution_message_description as a prompt to
    generate the message. "static_text" means the agent will speak the
    execution_message_description directly. Defaults to "prompt".
    """

    keep_current_language: bool
    """If true, keep the current language when swapping agents. Defaults to false."""

    keep_current_voice: bool
    """If true, keep the current voice and ambient sound settings when swapping agents.

    Otherwise, use the destination agent's voice and ambient sound settings.
    Defaults to false.
    """

    speak_during_execution: bool

    use_swap_agent_max_duration: bool
    """
    If true, restart the max call duration timer at the swap using the destination
    agent's max_call_duration_ms, capped so the whole call never exceeds 2 hours.
    Otherwise, the timer already running is left unchanged. Voice calls only.
    Defaults to false.
    """

    webhook_setting: Literal["both_agents", "only_destination_agent", "only_source_agent"]
    """Webhook setting for the agent swap, defaults to only source."""


class GeneralToolPressDigitTool(TypedDict, total=False):
    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state transitions). Must be consisted of a-z, A-Z, 0-9, or
    contain underscores and dashes, with a maximum length of 64 (no space allowed).
    """

    type: Required[Literal["press_digit"]]

    delay_ms: int
    """
    Delay in milliseconds before pressing the digit, because a lot of IVR systems
    speak very slowly, and a delay can make sure the agent hears the full menu.
    Default to 1000 ms (1s). Valid range is 0 to 5000 ms (inclusive).
    """

    description: str
    """
    Describes what the tool does, sometimes can also include information about when
    to call the tool.
    """


class GeneralToolSendSMSToolSMSContentSMSContentPredefined(TypedDict, total=False):
    text: str
    """The static message to be sent in the SMS. Can contain dynamic variables."""

    type: Literal["predefined"]


class GeneralToolSendSMSToolSMSContentSMSContentInferred(TypedDict, total=False):
    prompt: str
    """The prompt to be used to help infer the SMS content.

    The model will take the global prompt, the call transcript, and this prompt
    together to deduce the right message to send. Can contain dynamic variables.
    """

    type: Literal["inferred"]


class GeneralToolSendSMSToolSMSContentSMSContentTemplate(TypedDict, total=False):
    template: Required[Literal["info_collection"]]
    """The template to use for the SMS content.

    "info_collection" sends a predefined message requesting information from the
    user.
    """

    type: Required[Literal["template"]]


GeneralToolSendSMSToolSMSContent: TypeAlias = Union[
    GeneralToolSendSMSToolSMSContentSMSContentPredefined,
    GeneralToolSendSMSToolSMSContentSMSContentInferred,
    GeneralToolSendSMSToolSMSContentSMSContentTemplate,
]


class GeneralToolSendSMSToolSMSDestinationDestinationCustomerNumber(TypedDict, total=False):
    type: Required[Literal["customer_number"]]


class GeneralToolSendSMSToolSMSDestinationDestinationPhoneNumber(TypedDict, total=False):
    phone_number: Required[str]
    """Destination phone number in E.164 format."""

    type: Required[Literal["phone_number"]]

    ignore_e164_validation: bool
    """
    If true, skip E.164 validation for this phone number (same semantics as
    transfer_call ignore_e164_validation).
    """


GeneralToolSendSMSToolSMSDestination: TypeAlias = Union[
    GeneralToolSendSMSToolSMSDestinationDestinationCustomerNumber,
    GeneralToolSendSMSToolSMSDestinationDestinationPhoneNumber,
    Optional[object],
]


class GeneralToolSendSMSToolSMSSenderSenderCurrentNumber(TypedDict, total=False):
    type: Required[Literal["current_number"]]


class GeneralToolSendSMSToolSMSSenderSenderRetellLongCode(TypedDict, total=False):
    type: Required[Literal["retell_long_code"]]


GeneralToolSendSMSToolSMSSender: TypeAlias = Union[
    GeneralToolSendSMSToolSMSSenderSenderCurrentNumber,
    GeneralToolSendSMSToolSMSSenderSenderRetellLongCode,
    Optional[object],
]


class GeneralToolSendSMSTool(TypedDict, total=False):
    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state edges). Must be consisted of a-z, A-Z, 0-9, or
    contain underscores and dashes, with a maximum length of 64 (no space allowed).
    """

    sms_content: Required[GeneralToolSendSMSToolSMSContent]

    type: Required[Literal["send_sms"]]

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

    sms_destination: GeneralToolSendSMSToolSMSDestination
    """SMS destination number configuration.

    If omitted, the message is sent to the customer number on the call.
    """

    sms_sender: GeneralToolSendSMSToolSMSSender
    """SMS sender number configuration.

    If omitted, the message is sent from the agent's phone number.
    """

    speak_after_execution: bool
    """Whether the agent should speak after the SMS tool finishes execution."""

    speak_during_execution: bool
    """If true, the agent will speak a short line before sending the SMS.

    If omitted, defaults to true (same as end_call / transfer_call tools).
    """


class GeneralToolCustomToolParameters(TypedDict, total=False):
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


class GeneralToolCustomTool(TypedDict, total=False):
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

    parameters: GeneralToolCustomToolParameters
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


class GeneralToolCodeTool(TypedDict, total=False):
    code: Required[str]
    """JavaScript code to execute in the sandbox."""

    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state edges). Must be consisted of a-z, A-Z, 0-9, or
    contain underscores and dashes, with a maximum length of 64 (no space allowed).
    """

    type: Required[Literal["code"]]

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


class GeneralToolExtractDynamicVariableToolVariableStringAnalysisData(TypedDict, total=False):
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


class GeneralToolExtractDynamicVariableToolVariableEnumAnalysisData(TypedDict, total=False):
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


class GeneralToolExtractDynamicVariableToolVariableBooleanAnalysisData(TypedDict, total=False):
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


class GeneralToolExtractDynamicVariableToolVariableNumberAnalysisData(TypedDict, total=False):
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


GeneralToolExtractDynamicVariableToolVariable: TypeAlias = Union[
    GeneralToolExtractDynamicVariableToolVariableStringAnalysisData,
    GeneralToolExtractDynamicVariableToolVariableEnumAnalysisData,
    GeneralToolExtractDynamicVariableToolVariableBooleanAnalysisData,
    GeneralToolExtractDynamicVariableToolVariableNumberAnalysisData,
]


class GeneralToolExtractDynamicVariableTool(TypedDict, total=False):
    description: Required[str]
    """
    Describes what the tool does, sometimes can also include information about when
    to call the tool.
    """

    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state edges). Must be consisted of a-z, A-Z, 0-9, or
    contain underscores and dashes, with a maximum length of 64 (no space allowed).
    """

    type: Required[Literal["extract_dynamic_variable"]]

    variables: Required[Iterable[GeneralToolExtractDynamicVariableToolVariable]]
    """The variables to be extracted."""

    enable_typing_sound: bool
    """
    If true, play a typing sound on the agent audio track while this tool is
    executing.
    """


class GeneralToolBridgeTransferTool(TypedDict, total=False):
    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state transitions). Must be consisted of a-z, A-Z, 0-9, or
    contain underscores and dashes, with a maximum length of 64 (no space allowed).
    """

    type: Required[Literal["bridge_transfer"]]

    description: str
    """Describes what the tool does.

    This tool is only available to transfer agents (agents with isTransferAgent set
    to true) in agentic warm transfer mode. When invoked, it bridges the original
    caller to the transfer target and ends the transfer agent call.
    """

    execution_message_description: str
    """Describes what to say to user when bridging the transfer.

    Only applicable when speak_during_execution is true.
    """

    execution_message_type: Literal["prompt", "static_text"]
    """Type of execution message.

    "prompt" means the agent will use execution_message_description as a prompt to
    generate the message. "static_text" means the agent will speak the
    execution_message_description directly. Defaults to "prompt".
    """

    speak_during_execution: bool
    """If true, will speak during execution."""


class GeneralToolCancelTransferTool(TypedDict, total=False):
    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state transitions). Must be consisted of a-z, A-Z, 0-9, or
    contain underscores and dashes, with a maximum length of 64 (no space allowed).
    """

    type: Required[Literal["cancel_transfer"]]

    description: str
    """Describes what the tool does.

    This tool is only available to transfer agents (agents with isTransferAgent set
    to true) in agentic warm transfer mode. When invoked, it cancels the transfer,
    returns the original caller to the main agent, and ends the transfer agent call.
    """

    execution_message_description: str
    """Describes what to say to user when cancelling the transfer.

    Only applicable when speak_during_execution is true.
    """

    execution_message_type: Literal["prompt", "static_text"]
    """Type of execution message.

    "prompt" means the agent will use execution_message_description as a prompt to
    generate the message. "static_text" means the agent will speak the
    execution_message_description directly. Defaults to "prompt".
    """

    speak_during_execution: bool
    """If true, will speak during execution."""


class GeneralToolMcpTool(TypedDict, total=False):
    description: Required[str]
    """Description of the MCP tool."""

    name: Required[str]
    """Name of the MCP tool."""

    type: Required[Literal["mcp"]]

    enable_typing_sound: bool
    """
    If true, play a typing sound on the agent audio track while this MCP tool is
    executing.
    """

    execution_message_description: str
    """The description for the sentence agent say during execution.

    Only applicable when speak_during_execution is true. Can write what to say or
    even provide examples. The default is "The message you will say to callee when
    calling this tool. Make sure it fits into the conversation smoothly.".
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

    input_schema: Dict[str, str]
    """The input schema of the MCP tool."""

    mcp_id: str
    """Unique id of the MCP."""

    response_variables: Dict[str, str]
    """
    Response variables to add to dynamic variables, key is the variable name, value
    is the path to the variable in the response
    """

    speak_after_execution: bool
    """
    Determines whether the agent would call LLM another time and speak when the
    result of function is obtained. Usually this needs to get turned on so user can
    get update for the function call.
    """

    speak_during_execution: bool
    """
    Determines whether the agent would say sentence like "One moment, let me check
    that." when executing the function. Recommend to turn on if your function call
    takes over 1s (including network) to complete, so that your agent remains
    responsive.
    """


class GeneralToolAppToolOutputSelectionUnionMember0(TypedDict, total=False):
    mode: Required[Literal["all"]]

    fields: SequenceNotStr[str]
    """Not used at runtime; stored and returned as-is for the UI."""


class GeneralToolAppToolOutputSelectionUnionMember1(TypedDict, total=False):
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


GeneralToolAppToolOutputSelection: TypeAlias = Union[
    GeneralToolAppToolOutputSelectionUnionMember0, GeneralToolAppToolOutputSelectionUnionMember1
]


class GeneralToolAppToolParameter(TypedDict, total=False):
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


class GeneralToolAppTool(TypedDict, total=False):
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

    output_selection: GeneralToolAppToolOutputSelection
    """Which fields of a successful JSON tool response the agent and the transcript
    see.

    Omit to keep all fields. Does not affect response_variables, which are always
    extracted from the raw response. Non-JSON responses and failed tool results are
    not filtered. Response size limits still apply.
    """

    parameters: Iterable[GeneralToolAppToolParameter]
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


GeneralTool: TypeAlias = Union[
    GeneralToolEscalateChatTool,
    GeneralToolEndCallTool,
    GeneralToolTransferCallTool,
    GeneralToolAgentSwapTool,
    GeneralToolPressDigitTool,
    GeneralToolSendSMSTool,
    GeneralToolCustomTool,
    GeneralToolCodeTool,
    GeneralToolExtractDynamicVariableTool,
    GeneralToolBridgeTransferTool,
    GeneralToolCancelTransferTool,
    GeneralToolMcpTool,
    GeneralToolAppTool,
]


class KBConfig(TypedDict, total=False):
    """Knowledge base configuration for RAG retrieval."""

    filter_score: float
    """Similarity threshold for filtering search results"""

    top_k: int
    """Max number of knowledge base chunks to retrieve"""


class Mcp(TypedDict, total=False):
    name: Required[str]

    url: Required[str]
    """The URL of the MCP server."""

    headers: Dict[str, str]
    """Headers to add to the MCP connection request."""

    query_params: Dict[str, str]
    """Query parameters to append to the MCP connection request URL."""

    timeout_ms: int
    """Maximum time to wait for an MCP tool call to return (in milliseconds).

    Values below 60,000 are treated as 60,000, and values above 600,000 are treated
    as 600,000. Default to 60,000 ms (1 minute).
    """


class ModelConfigCascadingModelConfigBackupBackupModelRef(TypedDict, total=False):
    """Backup models are supported only for call agents.

    Response engines with a backup model cannot be used by chat agents.
    """

    model: Required[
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
            "gemini-4-hydrogen",
            "gemini-4-carbon",
            "gemini-4-argon",
        ]
    ]
    """Available LLM models for agents."""

    kick_in_timeout_ms: int
    """
    How long to prefer the primary model's output while both models run, in
    milliseconds. Defaults to 1500.
    """

    tier: Literal["standard", "fast", "ultrafast"]
    """Capacity tier for a model.

    standard is always available. fast draws from dedicated capacity for lower,
    steadier latency, and ultrafast is faster still on voice agents; faster tiers
    cost more. Each model offers its own set of tiers, and a tier the model does not
    offer is rejected.
    """


ModelConfigCascadingModelConfigBackup: TypeAlias = Union[
    ModelConfigCascadingModelConfigBackupBackupModelRef, Optional[object]
]


class ModelConfigCascadingModelConfigPrimary(TypedDict, total=False):
    model: Required[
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
            "gemini-4-hydrogen",
            "gemini-4-carbon",
            "gemini-4-argon",
        ]
    ]
    """Available LLM models for agents."""

    tier: Literal["standard", "fast", "ultrafast"]
    """Capacity tier for a model.

    standard is always available. fast draws from dedicated capacity for lower,
    steadier latency, and ultrafast is faster still on voice agents; faster tiers
    cost more. Each model offers its own set of tiers, and a tier the model does not
    offer is rejected.
    """


class ModelConfigCascadingModelConfig(TypedDict, total=False):
    backup: ModelConfigCascadingModelConfigBackup
    """
    A text LLM that runs alongside the primary and takes over when the primary is
    slow.
    """

    primary: ModelConfigCascadingModelConfigPrimary

    temperature: float
    """Randomness of the response, from 0 to 1.

    Defaults to 0; a lower value is recommended for tool calling.
    """

    type: Literal["cascading"]
    """Runs a text LLM with a separate voice. This is the default type."""


class ModelConfigS2SModelConfigPrimary(TypedDict, total=False):
    model: Required[
        Literal[
            "gpt-realtime-2.1",
            "gpt-realtime-2.1-mini",
            "gpt-realtime-2",
            "gpt-realtime-1.5",
            "gpt-realtime",
            "gpt-realtime-mini",
            "grok-voice-3.0",
        ]
    ]
    """The speech-to-speech model to use"""


class ModelConfigS2SModelConfig(TypedDict, total=False):
    primary: ModelConfigS2SModelConfigPrimary

    temperature: float
    """Randomness of the response, from 0 to 1.

    Defaults to 0; a lower value is recommended for tool calling.
    """

    type: Literal["s2s"]
    """Runs a speech-to-speech model."""


class ModelConfigDuplexModelConfigBackend(TypedDict, total=False):
    """The text LLM that answers the voice model's delegations."""

    model: Required[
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
            "gemini-4-hydrogen",
            "gemini-4-carbon",
            "gemini-4-argon",
        ]
    ]
    """Available LLM models for agents."""

    tier: Literal["standard", "fast", "ultrafast"]
    """Capacity tier for a model.

    standard is always available. fast draws from dedicated capacity for lower,
    steadier latency, and ultrafast is faster still on voice agents; faster tiers
    cost more. Each model offers its own set of tiers, and a tier the model does not
    offer is rejected.
    """


class ModelConfigDuplexModelConfigBackupBackupModelRef(TypedDict, total=False):
    """Backup models are supported only for call agents.

    Response engines with a backup model cannot be used by chat agents.
    """

    model: Required[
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
            "gemini-4-hydrogen",
            "gemini-4-carbon",
            "gemini-4-argon",
        ]
    ]
    """Available LLM models for agents."""

    kick_in_timeout_ms: int
    """
    How long to prefer the primary model's output while both models run, in
    milliseconds. Defaults to 1500.
    """

    tier: Literal["standard", "fast", "ultrafast"]
    """Capacity tier for a model.

    standard is always available. fast draws from dedicated capacity for lower,
    steadier latency, and ultrafast is faster still on voice agents; faster tiers
    cost more. Each model offers its own set of tiers, and a tier the model does not
    offer is rejected.
    """


ModelConfigDuplexModelConfigBackup: TypeAlias = Union[
    ModelConfigDuplexModelConfigBackupBackupModelRef, Optional[object]
]


class ModelConfigDuplexModelConfigPrimary(TypedDict, total=False):
    model: Required[Literal["gpt-live-1.1", "gpt-live-1"]]


class ModelConfigDuplexModelConfig(TypedDict, total=False):
    """Retell LLMs only.

    A full-duplex voice model talks to the user and delegates to a cascading backend model, which runs the LLM's prompt, tools and knowledge base. Requires backend, and the Retell LLM's voice_prompt. Tools' speak_during_execution is ignored, since the voice model covers the wait itself, and speak_after_execution is always on.
    """

    backend: ModelConfigDuplexModelConfigBackend
    """The text LLM that answers the voice model's delegations."""

    backup: ModelConfigDuplexModelConfigBackup
    """A backup for the backend model."""

    primary: ModelConfigDuplexModelConfigPrimary

    temperature: float
    """Randomness of the response, from 0 to 1.

    Defaults to 0; a lower value is recommended for tool calling.
    """

    type: Literal["duplex"]
    """Runs a full-duplex voice model with a cascading backend."""


ModelConfig: TypeAlias = Union[ModelConfigCascadingModelConfig, ModelConfigS2SModelConfig, ModelConfigDuplexModelConfig]


class StateEdgeParameters(TypedDict, total=False):
    """Describes what parameters you want to extract out when the transition changes.

    The parameters extracted here can be referenced in prompts & function descriptions of later states via dynamic variables. The parameters the functions accepts, described as a JSON Schema object. See [JSON Schema reference](https://json-schema.org/understanding-json-schema/) for documentation about the format.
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


class StateEdge(TypedDict, total=False):
    description: Required[str]
    """
    Describes what's the transition and at what time / criteria should this
    transition happen.
    """

    destination_state_name: Required[str]
    """The destination state name when going through transition of state via this edge.

    State transition internally is implemented as a tool call of LLM, and a tool
    call with name "transition*to*{destination_state_name}" will get created. Feel
    free to reference it inside the prompt.
    """

    parameters: StateEdgeParameters
    """Describes what parameters you want to extract out when the transition changes.

    The parameters extracted here can be referenced in prompts & function
    descriptions of later states via dynamic variables. The parameters the functions
    accepts, described as a JSON Schema object. See
    [JSON Schema reference](https://json-schema.org/understanding-json-schema/) for
    documentation about the format.
    """


class StateToolEscalateChatToolDestinationDestinationParameters(TypedDict, total=False):
    """
    Customer-defined fields nested in args on chat_transfer_requested events, in the same format as custom function parameters. A property with const is sent as that fixed value, with dynamic variables such as {{customer_id}} resolved. Any other property is inferred by the LLM from its description.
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


class StateToolEscalateChatToolDestinationDestination(TypedDict, total=False):
    method: Required[Literal["POST", "PUT"]]

    url: Required[str]
    """Customer webhook URL for transfer requests and forwarded SMS messages."""

    headers: Dict[str, str]

    max_retry: int

    parameters: StateToolEscalateChatToolDestinationDestinationParameters
    """
    Customer-defined fields nested in args on chat_transfer_requested events, in the
    same format as custom function parameters. A property with const is sent as that
    fixed value, with dynamic variables such as {{customer_id}} resolved. Any other
    property is inferred by the LLM from its description.
    """

    query_params: Dict[str, str]

    timeout_ms: int


class StateToolEscalateChatToolDestination(TypedDict, total=False):
    destination: Required[StateToolEscalateChatToolDestinationDestination]

    type: Required[Literal["webhook"]]


class StateToolEscalateChatToolHandoffMessageNodeInstructionPrompt(TypedDict, total=False):
    text: Required[str]
    """The prompt text for the instruction"""

    type: Required[Literal["prompt"]]
    """Type of instruction"""


class StateToolEscalateChatToolHandoffMessageNodeInstructionStaticText(TypedDict, total=False):
    text: Required[str]
    """The static text for the instruction"""

    type: Required[Literal["static_text"]]
    """Type of instruction"""


StateToolEscalateChatToolHandoffMessage: TypeAlias = Union[
    StateToolEscalateChatToolHandoffMessageNodeInstructionPrompt,
    StateToolEscalateChatToolHandoffMessageNodeInstructionStaticText,
]


class StateToolEscalateChatTool(TypedDict, total=False):
    destination: Required[StateToolEscalateChatToolDestination]

    handoff_message: Required[StateToolEscalateChatToolHandoffMessage]
    """
    What the agent says once the destination webhook returns a 2xx response, right
    before the human takes over.
    """

    name: Required[str]

    type: Required[Literal["escalate_chat"]]

    description: str


class StateToolEndCallTool(TypedDict, total=False):
    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state transitions). Must be consisted of a-z, A-Z, 0-9, or
    contain underscores and dashes, with a maximum length of 64 (no space allowed).
    """

    type: Required[Literal["end_call"]]

    custom_sip_headers: Dict[str, str]
    """Custom SIP headers sent on the outgoing BYE when ending the call.

    Header names must start with X- or x-. Supports dynamic variables.
    """

    description: str
    """
    Describes what the tool does, sometimes can also include information about when
    to call the tool.
    """

    execution_message_description: str
    """Describes what to say to user when ending the call.

    Only applicable when speak_during_execution is true.
    """

    execution_message_type: Literal["prompt", "static_text"]
    """Type of execution message.

    "prompt" means the agent will use execution_message_description as a prompt to
    generate the message. "static_text" means the agent will speak the
    execution_message_description directly. Defaults to "prompt".
    """

    speak_during_execution: bool
    """If true, will speak during execution."""


class StateToolTransferCallToolTransferDestinationTransferDestinationPredefined(TypedDict, total=False):
    number: Required[str]
    """
    The number to transfer to in E.164 format or a dynamic variable like
    {{transfer_number}}.
    """

    type: Required[Literal["predefined"]]
    """The type of transfer destination."""

    extension: str
    """Extension digits to dial after the main number connects.

    Sent via DTMF. Allow digits, '\\**', '#', or a dynamic variable like
    {{extension}}.
    """


class StateToolTransferCallToolTransferDestinationTransferDestinationInferred(TypedDict, total=False):
    prompt: Required[str]
    """The prompt to be used to help infer the transfer destination.

    The model will take the global prompt, the call transcript, and this prompt
    together to deduce the right number to transfer to. Can contain dynamic
    variables.
    """

    type: Required[Literal["inferred"]]
    """The type of transfer destination."""


StateToolTransferCallToolTransferDestination: TypeAlias = Union[
    StateToolTransferCallToolTransferDestinationTransferDestinationPredefined,
    StateToolTransferCallToolTransferDestinationTransferDestinationInferred,
]


class StateToolTransferCallToolTransferOptionTransferOptionColdTransfer(TypedDict, total=False):
    type: Required[Literal["cold_transfer"]]
    """The type of the transfer."""

    cold_transfer_mode: Literal["sip_refer", "sip_invite"]
    """The mode of the cold transfer.

    If set to `sip_refer`, will use SIP REFER to transfer the call. If set to
    `sip_invite`, will use SIP INVITE to transfer the call.
    """

    custom_on_hold_music_asset_id: str
    """Asset ID of the uploaded hold music to play.

    Required when `on_hold_music` is `custom`. Must reference an audio asset owned
    by the organization (see create-asset).
    """

    on_hold_music: Literal["none", "relaxing_sound", "uplifting_beats", "ringtone", "custom"]
    """The music to play while the caller is being transferred.

    If omitted, preserves the existing transfer audio behavior. Use `custom`
    together with `custom_on_hold_music_asset_id` to play an uploaded audio asset.
    """

    show_transferee_as_caller: bool
    """
    If set to true, will show transferee (the user, not the AI agent) as caller when
    transferring. Requires the telephony side to support caller id override. Retell
    Twilio numbers support this option. This parameter takes effect only when
    `cold_transfer_mode` is set to `sip_invite`. When using `sip_refer`, this option
    is not available. Retell Twilio numbers always use user's number as the caller
    id when using `sip refer` cold transfer mode.
    """

    transfer_ring_duration_ms: int
    """Override the ring duration for this specific transfer, in milliseconds.

    If not set, falls back to the agent-level `ring_duration_ms`.
    """


class StateToolTransferCallToolTransferOptionTransferOptionWarmTransferIvrOption(TypedDict, total=False):
    """IVR navigation option to run when doing human detection.

    This prompt will guide the AI on how to navigate the IVR system.
    """

    prompt: str
    """The prompt to be used for warm handoff. Can contain dynamic variables."""

    type: Literal["prompt"]


class StateToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOptionWarmTransferPrompt(
    TypedDict, total=False
):
    prompt: str
    """The prompt to be used for warm handoff. Can contain dynamic variables."""

    type: Literal["prompt"]


class StateToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOptionWarmTransferStaticMessage(
    TypedDict, total=False
):
    message: str
    """The static message to be used for warm handoff. Can contain dynamic variables."""

    type: Literal["static_message"]


StateToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOption: TypeAlias = Union[
    StateToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOptionWarmTransferPrompt,
    StateToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOptionWarmTransferStaticMessage,
]


class StateToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOptionWarmTransferPrompt(
    TypedDict, total=False
):
    prompt: str
    """The prompt to be used for warm handoff. Can contain dynamic variables."""

    type: Literal["prompt"]


class StateToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOptionWarmTransferStaticMessage(
    TypedDict, total=False
):
    message: str
    """The static message to be used for warm handoff. Can contain dynamic variables."""

    type: Literal["static_message"]


StateToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOption: TypeAlias = Union[
    StateToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOptionWarmTransferPrompt,
    StateToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOptionWarmTransferStaticMessage,
]


class StateToolTransferCallToolTransferOptionTransferOptionWarmTransfer(TypedDict, total=False):
    type: Required[Literal["warm_transfer"]]
    """The type of the transfer."""

    agent_detection_timeout_ms: float
    """The time to wait before considering transfer fails."""

    custom_on_hold_music_asset_id: str
    """Asset ID of the uploaded hold music to play.

    Required when `on_hold_music` is `custom`. Must reference an audio asset owned
    by the organization (see create-asset).
    """

    enable_bridge_audio_cue: bool
    """Whether to play an audio cue when bridging the call. Defaults to true."""

    ivr_option: StateToolTransferCallToolTransferOptionTransferOptionWarmTransferIvrOption
    """IVR navigation option to run when doing human detection.

    This prompt will guide the AI on how to navigate the IVR system.
    """

    on_hold_music: Literal["none", "relaxing_sound", "uplifting_beats", "ringtone", "custom"]
    """The music to play while the caller is being transferred.

    Use `custom` together with `custom_on_hold_music_asset_id` to play an uploaded
    audio asset.
    """

    opt_out_human_detection: bool
    """If true, skips human detection during the transfer. Defaults to false."""

    private_handoff_option: StateToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOption
    """
    If set, when transfer is connected, will say the handoff message only to the
    agent receiving the transfer. Can leave either a static message or a dynamic one
    based on prompt. Set to null to disable warm handoff.
    """

    public_handoff_option: StateToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOption
    """
    If set, when transfer is successful, will say the handoff message to both the
    transferee and the agent receiving the transfer. Can leave either a static
    message or a dynamic one based on prompt. Set to null to disable warm handoff.
    """

    show_transferee_as_caller: bool
    """
    If set to true, will show transferee (the user, not the AI agent) as caller when
    transferring, requires the telephony side to support caller id override. Retell
    Twilio numbers support this option.
    """

    transfer_ring_duration_ms: int
    """Override the ring duration for this specific transfer, in milliseconds.

    If not set, falls back to the agent-level `ring_duration_ms`.
    """


class StateToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferAgenticTransferConfigTransferAgent(
    TypedDict, total=False
):
    """The agent that will mediate the transfer decision."""

    agent_id: Required[str]
    """The agent ID of the transfer agent.

    This agent must have isTransferAgent set to true and should use bridge_transfer
    and cancel_transfer tools (for Retell LLM) or BridgeTransferNode and
    CancelTransferNode (for Conversation Flow).
    """

    agent_version: Required[Union[str, int]]
    """The version of the transfer agent to use."""


class StateToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferAgenticTransferConfig(
    TypedDict, total=False
):
    """Configuration for agentic warm transfer. Required for agentic warm transfer."""

    action_on_timeout: Literal["bridge_transfer", "cancel_transfer"]
    """The action to take when the transfer agent times out without making a decision.

    Defaults to cancel_transfer.
    """

    transfer_agent: (
        StateToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferAgenticTransferConfigTransferAgent
    )
    """The agent that will mediate the transfer decision."""

    transfer_timeout_ms: float
    """
    The maximum time to wait for the transfer agent to make a decision, in
    milliseconds. Defaults to 30000 (30 seconds).
    """


class StateToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOptionWarmTransferPrompt(
    TypedDict, total=False
):
    prompt: str
    """The prompt to be used for warm handoff. Can contain dynamic variables."""

    type: Literal["prompt"]


class StateToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOptionWarmTransferStaticMessage(
    TypedDict, total=False
):
    message: str
    """The static message to be used for warm handoff. Can contain dynamic variables."""

    type: Literal["static_message"]


StateToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOption: TypeAlias = Union[
    StateToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOptionWarmTransferPrompt,
    StateToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOptionWarmTransferStaticMessage,
]


class StateToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransfer(TypedDict, total=False):
    agentic_transfer_config: Required[
        StateToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferAgenticTransferConfig
    ]
    """Configuration for agentic warm transfer. Required for agentic warm transfer."""

    type: Required[Literal["agentic_warm_transfer"]]
    """The type of the transfer."""

    custom_on_hold_music_asset_id: str
    """Asset ID of the uploaded hold music to play.

    Required when `on_hold_music` is `custom`. Must reference an audio asset owned
    by the organization (see create-asset).
    """

    enable_bridge_audio_cue: bool
    """Whether to play an audio cue when bridging the call. Defaults to true."""

    on_hold_music: Literal["none", "relaxing_sound", "uplifting_beats", "ringtone", "custom"]
    """The music to play while the caller is being transferred.

    Use `custom` together with `custom_on_hold_music_asset_id` to play an uploaded
    audio asset.
    """

    public_handoff_option: StateToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOption
    """
    If set, when transfer is successful, will say the handoff message to both the
    transferee and the agent receiving the transfer. Can leave either a static
    message or a dynamic one based on prompt. Set to null to disable warm handoff.
    """

    show_transferee_as_caller: bool
    """
    If set to true, will show transferee (the user, not the AI agent) as caller when
    transferring, requires the telephony side to support caller id override. Retell
    Twilio numbers support this option.
    """

    transfer_ring_duration_ms: int
    """Override the ring duration for this specific transfer, in milliseconds.

    If not set, falls back to the agent-level `ring_duration_ms`.
    """


StateToolTransferCallToolTransferOption: TypeAlias = Union[
    StateToolTransferCallToolTransferOptionTransferOptionColdTransfer,
    StateToolTransferCallToolTransferOptionTransferOptionWarmTransfer,
    StateToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransfer,
]


class StateToolTransferCallTool(TypedDict, total=False):
    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state edges).
    """

    transfer_destination: Required[StateToolTransferCallToolTransferDestination]

    transfer_option: Required[StateToolTransferCallToolTransferOption]

    type: Required[Literal["transfer_call"]]

    custom_sip_headers: Dict[str, str]
    """Custom SIP headers to be added to the call."""

    description: str
    """
    Describes what the tool does, sometimes can also include information about when
    to call the tool.
    """

    execution_message_description: str
    """Describes what to say to user when transferring the call.

    Only applicable when speak_during_execution is true.
    """

    execution_message_type: Literal["prompt", "static_text"]
    """Type of execution message.

    "prompt" means the agent will use execution_message_description as a prompt to
    generate the message. "static_text" means the agent will speak the
    execution_message_description directly. Defaults to "prompt".
    """

    ignore_e164_validation: bool
    """If true, the e.164 validation will be ignored for the from_number.

    This can be useful when you want to dial to internal pseudo numbers. This only
    applies when you are using custom telephony and does not apply when you are
    using Retell Telephony. If omitted, the default value is false.
    """

    speak_during_execution: bool
    """If true, will speak during execution."""


class StateToolAgentSwapTool(TypedDict, total=False):
    agent_id: Required[str]
    """The id of the agent to swap to, or a dynamic variable like {{target_agent_id}}."""

    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state edges).
    """

    post_call_analysis_setting: Required[Literal["both_agents", "only_destination_agent"]]
    """Post call analysis setting for the agent swap."""

    type: Required[Literal["agent_swap"]]

    agent_version: Union[str, int]
    """The version of the agent to swap to.

    If not specified, will use the latest version.
    """

    description: str
    """
    Describes what the tool does, sometimes can also include information about when
    to call the tool.
    """

    execution_message_description: str
    """The message for the agent to speak when executing agent swap."""

    execution_message_type: Literal["prompt", "static_text"]
    """Type of execution message.

    "prompt" means the agent will use execution_message_description as a prompt to
    generate the message. "static_text" means the agent will speak the
    execution_message_description directly. Defaults to "prompt".
    """

    keep_current_language: bool
    """If true, keep the current language when swapping agents. Defaults to false."""

    keep_current_voice: bool
    """If true, keep the current voice and ambient sound settings when swapping agents.

    Otherwise, use the destination agent's voice and ambient sound settings.
    Defaults to false.
    """

    speak_during_execution: bool

    use_swap_agent_max_duration: bool
    """
    If true, restart the max call duration timer at the swap using the destination
    agent's max_call_duration_ms, capped so the whole call never exceeds 2 hours.
    Otherwise, the timer already running is left unchanged. Voice calls only.
    Defaults to false.
    """

    webhook_setting: Literal["both_agents", "only_destination_agent", "only_source_agent"]
    """Webhook setting for the agent swap, defaults to only source."""


class StateToolPressDigitTool(TypedDict, total=False):
    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state transitions). Must be consisted of a-z, A-Z, 0-9, or
    contain underscores and dashes, with a maximum length of 64 (no space allowed).
    """

    type: Required[Literal["press_digit"]]

    delay_ms: int
    """
    Delay in milliseconds before pressing the digit, because a lot of IVR systems
    speak very slowly, and a delay can make sure the agent hears the full menu.
    Default to 1000 ms (1s). Valid range is 0 to 5000 ms (inclusive).
    """

    description: str
    """
    Describes what the tool does, sometimes can also include information about when
    to call the tool.
    """


class StateToolSendSMSToolSMSContentSMSContentPredefined(TypedDict, total=False):
    text: str
    """The static message to be sent in the SMS. Can contain dynamic variables."""

    type: Literal["predefined"]


class StateToolSendSMSToolSMSContentSMSContentInferred(TypedDict, total=False):
    prompt: str
    """The prompt to be used to help infer the SMS content.

    The model will take the global prompt, the call transcript, and this prompt
    together to deduce the right message to send. Can contain dynamic variables.
    """

    type: Literal["inferred"]


class StateToolSendSMSToolSMSContentSMSContentTemplate(TypedDict, total=False):
    template: Required[Literal["info_collection"]]
    """The template to use for the SMS content.

    "info_collection" sends a predefined message requesting information from the
    user.
    """

    type: Required[Literal["template"]]


StateToolSendSMSToolSMSContent: TypeAlias = Union[
    StateToolSendSMSToolSMSContentSMSContentPredefined,
    StateToolSendSMSToolSMSContentSMSContentInferred,
    StateToolSendSMSToolSMSContentSMSContentTemplate,
]


class StateToolSendSMSToolSMSDestinationDestinationCustomerNumber(TypedDict, total=False):
    type: Required[Literal["customer_number"]]


class StateToolSendSMSToolSMSDestinationDestinationPhoneNumber(TypedDict, total=False):
    phone_number: Required[str]
    """Destination phone number in E.164 format."""

    type: Required[Literal["phone_number"]]

    ignore_e164_validation: bool
    """
    If true, skip E.164 validation for this phone number (same semantics as
    transfer_call ignore_e164_validation).
    """


StateToolSendSMSToolSMSDestination: TypeAlias = Union[
    StateToolSendSMSToolSMSDestinationDestinationCustomerNumber,
    StateToolSendSMSToolSMSDestinationDestinationPhoneNumber,
    Optional[object],
]


class StateToolSendSMSToolSMSSenderSenderCurrentNumber(TypedDict, total=False):
    type: Required[Literal["current_number"]]


class StateToolSendSMSToolSMSSenderSenderRetellLongCode(TypedDict, total=False):
    type: Required[Literal["retell_long_code"]]


StateToolSendSMSToolSMSSender: TypeAlias = Union[
    StateToolSendSMSToolSMSSenderSenderCurrentNumber,
    StateToolSendSMSToolSMSSenderSenderRetellLongCode,
    Optional[object],
]


class StateToolSendSMSTool(TypedDict, total=False):
    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state edges). Must be consisted of a-z, A-Z, 0-9, or
    contain underscores and dashes, with a maximum length of 64 (no space allowed).
    """

    sms_content: Required[StateToolSendSMSToolSMSContent]

    type: Required[Literal["send_sms"]]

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

    sms_destination: StateToolSendSMSToolSMSDestination
    """SMS destination number configuration.

    If omitted, the message is sent to the customer number on the call.
    """

    sms_sender: StateToolSendSMSToolSMSSender
    """SMS sender number configuration.

    If omitted, the message is sent from the agent's phone number.
    """

    speak_after_execution: bool
    """Whether the agent should speak after the SMS tool finishes execution."""

    speak_during_execution: bool
    """If true, the agent will speak a short line before sending the SMS.

    If omitted, defaults to true (same as end_call / transfer_call tools).
    """


class StateToolCustomToolParameters(TypedDict, total=False):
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


class StateToolCustomTool(TypedDict, total=False):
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

    parameters: StateToolCustomToolParameters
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


class StateToolCodeTool(TypedDict, total=False):
    code: Required[str]
    """JavaScript code to execute in the sandbox."""

    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state edges). Must be consisted of a-z, A-Z, 0-9, or
    contain underscores and dashes, with a maximum length of 64 (no space allowed).
    """

    type: Required[Literal["code"]]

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


class StateToolExtractDynamicVariableToolVariableStringAnalysisData(TypedDict, total=False):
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


class StateToolExtractDynamicVariableToolVariableEnumAnalysisData(TypedDict, total=False):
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


class StateToolExtractDynamicVariableToolVariableBooleanAnalysisData(TypedDict, total=False):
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


class StateToolExtractDynamicVariableToolVariableNumberAnalysisData(TypedDict, total=False):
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


StateToolExtractDynamicVariableToolVariable: TypeAlias = Union[
    StateToolExtractDynamicVariableToolVariableStringAnalysisData,
    StateToolExtractDynamicVariableToolVariableEnumAnalysisData,
    StateToolExtractDynamicVariableToolVariableBooleanAnalysisData,
    StateToolExtractDynamicVariableToolVariableNumberAnalysisData,
]


class StateToolExtractDynamicVariableTool(TypedDict, total=False):
    description: Required[str]
    """
    Describes what the tool does, sometimes can also include information about when
    to call the tool.
    """

    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state edges). Must be consisted of a-z, A-Z, 0-9, or
    contain underscores and dashes, with a maximum length of 64 (no space allowed).
    """

    type: Required[Literal["extract_dynamic_variable"]]

    variables: Required[Iterable[StateToolExtractDynamicVariableToolVariable]]
    """The variables to be extracted."""

    enable_typing_sound: bool
    """
    If true, play a typing sound on the agent audio track while this tool is
    executing.
    """


class StateToolBridgeTransferTool(TypedDict, total=False):
    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state transitions). Must be consisted of a-z, A-Z, 0-9, or
    contain underscores and dashes, with a maximum length of 64 (no space allowed).
    """

    type: Required[Literal["bridge_transfer"]]

    description: str
    """Describes what the tool does.

    This tool is only available to transfer agents (agents with isTransferAgent set
    to true) in agentic warm transfer mode. When invoked, it bridges the original
    caller to the transfer target and ends the transfer agent call.
    """

    execution_message_description: str
    """Describes what to say to user when bridging the transfer.

    Only applicable when speak_during_execution is true.
    """

    execution_message_type: Literal["prompt", "static_text"]
    """Type of execution message.

    "prompt" means the agent will use execution_message_description as a prompt to
    generate the message. "static_text" means the agent will speak the
    execution_message_description directly. Defaults to "prompt".
    """

    speak_during_execution: bool
    """If true, will speak during execution."""


class StateToolCancelTransferTool(TypedDict, total=False):
    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state transitions). Must be consisted of a-z, A-Z, 0-9, or
    contain underscores and dashes, with a maximum length of 64 (no space allowed).
    """

    type: Required[Literal["cancel_transfer"]]

    description: str
    """Describes what the tool does.

    This tool is only available to transfer agents (agents with isTransferAgent set
    to true) in agentic warm transfer mode. When invoked, it cancels the transfer,
    returns the original caller to the main agent, and ends the transfer agent call.
    """

    execution_message_description: str
    """Describes what to say to user when cancelling the transfer.

    Only applicable when speak_during_execution is true.
    """

    execution_message_type: Literal["prompt", "static_text"]
    """Type of execution message.

    "prompt" means the agent will use execution_message_description as a prompt to
    generate the message. "static_text" means the agent will speak the
    execution_message_description directly. Defaults to "prompt".
    """

    speak_during_execution: bool
    """If true, will speak during execution."""


class StateToolMcpTool(TypedDict, total=False):
    description: Required[str]
    """Description of the MCP tool."""

    name: Required[str]
    """Name of the MCP tool."""

    type: Required[Literal["mcp"]]

    enable_typing_sound: bool
    """
    If true, play a typing sound on the agent audio track while this MCP tool is
    executing.
    """

    execution_message_description: str
    """The description for the sentence agent say during execution.

    Only applicable when speak_during_execution is true. Can write what to say or
    even provide examples. The default is "The message you will say to callee when
    calling this tool. Make sure it fits into the conversation smoothly.".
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

    input_schema: Dict[str, str]
    """The input schema of the MCP tool."""

    mcp_id: str
    """Unique id of the MCP."""

    response_variables: Dict[str, str]
    """
    Response variables to add to dynamic variables, key is the variable name, value
    is the path to the variable in the response
    """

    speak_after_execution: bool
    """
    Determines whether the agent would call LLM another time and speak when the
    result of function is obtained. Usually this needs to get turned on so user can
    get update for the function call.
    """

    speak_during_execution: bool
    """
    Determines whether the agent would say sentence like "One moment, let me check
    that." when executing the function. Recommend to turn on if your function call
    takes over 1s (including network) to complete, so that your agent remains
    responsive.
    """


class StateToolAppToolOutputSelectionUnionMember0(TypedDict, total=False):
    mode: Required[Literal["all"]]

    fields: SequenceNotStr[str]
    """Not used at runtime; stored and returned as-is for the UI."""


class StateToolAppToolOutputSelectionUnionMember1(TypedDict, total=False):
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


StateToolAppToolOutputSelection: TypeAlias = Union[
    StateToolAppToolOutputSelectionUnionMember0, StateToolAppToolOutputSelectionUnionMember1
]


class StateToolAppToolParameter(TypedDict, total=False):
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


class StateToolAppTool(TypedDict, total=False):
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

    output_selection: StateToolAppToolOutputSelection
    """Which fields of a successful JSON tool response the agent and the transcript
    see.

    Omit to keep all fields. Does not affect response_variables, which are always
    extracted from the raw response. Non-JSON responses and failed tool results are
    not filtered. Response size limits still apply.
    """

    parameters: Iterable[StateToolAppToolParameter]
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


StateTool: TypeAlias = Union[
    StateToolEscalateChatTool,
    StateToolEndCallTool,
    StateToolTransferCallTool,
    StateToolAgentSwapTool,
    StateToolPressDigitTool,
    StateToolSendSMSTool,
    StateToolCustomTool,
    StateToolCodeTool,
    StateToolExtractDynamicVariableTool,
    StateToolBridgeTransferTool,
    StateToolCancelTransferTool,
    StateToolMcpTool,
    StateToolAppTool,
]


class State(TypedDict, total=False):
    name: Required[str]
    """Name of the state, must be unique for each state.

    Must be consisted of a-z, A-Z, 0-9, or contain underscores and dashes, with a
    maximum length of 64 (no space allowed).
    """

    edges: Iterable[StateEdge]
    """Edges of the state define how and what state can be reached from this state."""

    state_prompt: str
    """Prompt of the state, will be appended to the system prompt of LLM.

    - System prompt = general prompt + state prompt.
    """

    tools: Iterable[StateTool]
    """
    A list of tools specific to this state the model may call (to get external
    knowledge, call API, etc). You can select from some common predefined tools like
    end call, transfer call, etc; or you can create your own custom tool for the LLM
    to use.

    - Tools of LLM = general tools + state tools + state transitions
    """
