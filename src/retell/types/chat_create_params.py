# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Union, Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = [
    "ChatCreateParams",
    "AgentOverride",
    "AgentOverrideAgent",
    "AgentOverrideAgentContactMemoryConfig",
    "AgentOverrideAgentGuardrailConfig",
    "AgentOverrideAgentHandbookConfig",
    "AgentOverrideAgentHandbookConfigAIDisclosure",
    "AgentOverrideAgentHandbookConfigConversational",
    "AgentOverrideAgentHandbookConfigCustomerSupport",
    "AgentOverrideAgentHandbookConfigHighEmpathy",
    "AgentOverrideAgentHandbookConfigScopeBoundaries",
    "AgentOverrideAgentPiiConfig",
    "AgentOverrideAgentPostChatAnalysisData",
    "AgentOverrideAgentPostChatAnalysisDataStringAnalysisData",
    "AgentOverrideAgentPostChatAnalysisDataEnumAnalysisData",
    "AgentOverrideAgentPostChatAnalysisDataBooleanAnalysisData",
    "AgentOverrideAgentPostChatAnalysisDataNumberAnalysisData",
    "AgentOverrideAgentPostChatAnalysisDataChatPresetAnalysisData",
    "AgentOverrideAgentPostSessionTool",
    "AgentOverrideAgentPostSessionToolAppTool",
    "AgentOverrideAgentPostSessionToolAppToolCondition",
    "AgentOverrideAgentPostSessionToolAppToolConditionEquation",
    "AgentOverrideAgentPostSessionToolAppToolOutputSelection",
    "AgentOverrideAgentPostSessionToolAppToolOutputSelectionUnionMember0",
    "AgentOverrideAgentPostSessionToolAppToolOutputSelectionUnionMember1",
    "AgentOverrideAgentPostSessionToolAppToolParameter",
    "AgentOverrideAgentPostSessionToolCustomTool",
    "AgentOverrideAgentPostSessionToolCustomToolCondition",
    "AgentOverrideAgentPostSessionToolCustomToolConditionEquation",
    "AgentOverrideAgentPostSessionToolCustomToolParameters",
    "AgentOverrideAgentPostSessionToolCodeTool",
    "AgentOverrideAgentPostSessionToolCodeToolCondition",
    "AgentOverrideAgentPostSessionToolCodeToolConditionEquation",
    "AgentOverrideAgentPostSessionToolSendSMSTool",
    "AgentOverrideAgentPostSessionToolSendSMSToolSMSContent",
    "AgentOverrideAgentPostSessionToolSendSMSToolSMSContentSMSContentPredefined",
    "AgentOverrideAgentPostSessionToolSendSMSToolSMSContentSMSContentInferred",
    "AgentOverrideAgentPostSessionToolSendSMSToolSMSContentSMSContentTemplate",
    "AgentOverrideAgentPostSessionToolSendSMSToolCondition",
    "AgentOverrideAgentPostSessionToolSendSMSToolConditionEquation",
    "AgentOverrideAgentPostSessionToolSendSMSToolSMSDestination",
    "AgentOverrideAgentPostSessionToolSendSMSToolSMSDestinationDestinationCustomerNumber",
    "AgentOverrideAgentPostSessionToolSendSMSToolSMSDestinationDestinationPhoneNumber",
    "AgentOverrideAgentPostSessionToolSendSMSToolSMSSender",
    "AgentOverrideAgentPostSessionToolSendSMSToolSMSSenderSenderCurrentNumber",
    "AgentOverrideAgentPostSessionToolSendSMSToolSMSSenderSenderRetellLongCode",
    "AgentOverrideAgentPreSessionTool",
    "AgentOverrideAgentPreSessionToolAppTool",
    "AgentOverrideAgentPreSessionToolAppToolOutputSelection",
    "AgentOverrideAgentPreSessionToolAppToolOutputSelectionUnionMember0",
    "AgentOverrideAgentPreSessionToolAppToolOutputSelectionUnionMember1",
    "AgentOverrideAgentPreSessionToolAppToolParameter",
    "AgentOverrideAgentPreSessionToolCustomTool",
    "AgentOverrideAgentPreSessionToolCustomToolParameters",
    "AgentOverrideAgentPreSessionToolCodeTool",
    "AgentOverrideAgentResponseEngine",
    "AgentOverrideAgentResponseEngineResponseEngineRetellLm",
    "AgentOverrideAgentResponseEngineResponseEngineCustomLm",
    "AgentOverrideAgentResponseEngineResponseEngineConversationFlow",
    "AgentOverrideConversationFlow",
    "AgentOverrideConversationFlowKBConfig",
    "AgentOverrideConversationFlowKBConfigKBConfig",
    "AgentOverrideConversationFlowModelConfig",
    "AgentOverrideConversationFlowModelConfigPrimary",
    "AgentOverrideRetellLlm",
    "AgentOverrideRetellLlmKBConfig",
    "AgentOverrideRetellLlmKBConfigKBConfig",
    "AgentOverrideRetellLlmModelConfig",
    "AgentOverrideRetellLlmModelConfigPrimary",
]


class ChatCreateParams(TypedDict, total=False):
    agent_id: Required[str]
    """The chat agent to use for the chat."""

    agent_override: AgentOverride
    """Override settings for this chat session.

    Supplied overrides are saved when the chat is created and do not modify the
    saved agent or response engine. Swapped agents use their own settings.
    """

    agent_version: Union[str, int]
    """The version of the chat agent to use for the chat.

    If not provided, will default to latest version.
    """

    metadata: object
    """An arbitrary object for storage purpose only.

    You can put anything here like your internal customer id associated with the
    chat. Not used for processing. You can later get this field from the chat
    object.
    """

    retell_llm_dynamic_variables: Dict[str, str]
    """
    Add optional dynamic variables in key value pairs of string that injects into
    your Response Engine prompt and tool description. Only applicable for Response
    Engine.
    """


class AgentOverrideAgentContactMemoryConfig(TypedDict, total=False):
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


class AgentOverrideAgentGuardrailConfig(TypedDict, total=False):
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


class AgentOverrideAgentHandbookConfigAIDisclosure(TypedDict, total=False):
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty string intentionally injects no prompt for this handbook.
    """

    custom_prompt: Optional[str]


class AgentOverrideAgentHandbookConfigConversational(TypedDict, total=False):
    """Conversational handbook."""

    custom_prompt: Optional[str]


class AgentOverrideAgentHandbookConfigCustomerSupport(TypedDict, total=False):
    """Customer Support handbook."""

    custom_prompt: Optional[str]


class AgentOverrideAgentHandbookConfigHighEmpathy(TypedDict, total=False):
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty string intentionally injects no prompt for this handbook.
    """

    custom_prompt: Optional[str]


class AgentOverrideAgentHandbookConfigScopeBoundaries(TypedDict, total=False):
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty string intentionally injects no prompt for this handbook.
    """

    custom_prompt: Optional[str]


class AgentOverrideAgentHandbookConfig(TypedDict, total=False):
    """Enable and customize handbook prompts.

    Sending this field replaces the complete handbook configuration. Voice-only handbooks are not available for chat agents.
    """

    ai_disclosure: AgentOverrideAgentHandbookConfigAIDisclosure
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty
    string intentionally injects no prompt for this handbook.
    """

    conversational: AgentOverrideAgentHandbookConfigConversational
    """Conversational handbook."""

    customer_support: AgentOverrideAgentHandbookConfigCustomerSupport
    """Customer Support handbook."""

    high_empathy: AgentOverrideAgentHandbookConfigHighEmpathy
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty
    string intentionally injects no prompt for this handbook.
    """

    scope_boundaries: AgentOverrideAgentHandbookConfigScopeBoundaries
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty
    string intentionally injects no prompt for this handbook.
    """


class AgentOverrideAgentPiiConfig(TypedDict, total=False):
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


class AgentOverrideAgentPostChatAnalysisDataStringAnalysisData(TypedDict, total=False):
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


class AgentOverrideAgentPostChatAnalysisDataEnumAnalysisData(TypedDict, total=False):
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


class AgentOverrideAgentPostChatAnalysisDataBooleanAnalysisData(TypedDict, total=False):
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


class AgentOverrideAgentPostChatAnalysisDataNumberAnalysisData(TypedDict, total=False):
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


class AgentOverrideAgentPostChatAnalysisDataChatPresetAnalysisData(TypedDict, total=False):
    """System preset for post-chat analysis (chat agents).

    Use in post_chat_analysis_data to override prompts or mark fields optional.
    """

    name: Required[Literal["chat_summary", "chat_successful", "user_sentiment"]]
    """Preset identifier for chat agent analysis."""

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


AgentOverrideAgentPostChatAnalysisData: TypeAlias = Union[
    AgentOverrideAgentPostChatAnalysisDataStringAnalysisData,
    AgentOverrideAgentPostChatAnalysisDataEnumAnalysisData,
    AgentOverrideAgentPostChatAnalysisDataBooleanAnalysisData,
    AgentOverrideAgentPostChatAnalysisDataNumberAnalysisData,
    AgentOverrideAgentPostChatAnalysisDataChatPresetAnalysisData,
]


class AgentOverrideAgentPostSessionToolAppToolConditionEquation(TypedDict, total=False):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class AgentOverrideAgentPostSessionToolAppToolCondition(TypedDict, total=False):
    """Optional gate; the step only runs when the condition holds.

    Defaults to always running.
    """

    equations: Required[Iterable[AgentOverrideAgentPostSessionToolAppToolConditionEquation]]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]


class AgentOverrideAgentPostSessionToolAppToolOutputSelectionUnionMember0(TypedDict, total=False):
    mode: Required[Literal["all"]]

    fields: SequenceNotStr[str]
    """Not used at runtime; stored and returned as-is for the UI."""


class AgentOverrideAgentPostSessionToolAppToolOutputSelectionUnionMember1(TypedDict, total=False):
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


AgentOverrideAgentPostSessionToolAppToolOutputSelection: TypeAlias = Union[
    AgentOverrideAgentPostSessionToolAppToolOutputSelectionUnionMember0,
    AgentOverrideAgentPostSessionToolAppToolOutputSelectionUnionMember1,
]


class AgentOverrideAgentPostSessionToolAppToolParameter(TypedDict, total=False):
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


class AgentOverrideAgentPostSessionToolAppTool(TypedDict, total=False):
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

    condition: AgentOverrideAgentPostSessionToolAppToolCondition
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

    output_selection: AgentOverrideAgentPostSessionToolAppToolOutputSelection
    """Which fields of a successful JSON tool response the agent and the transcript
    see.

    Omit to keep all fields. Does not affect response_variables, which are always
    extracted from the raw response. Non-JSON responses and failed tool results are
    not filtered. Response size limits still apply.
    """

    parameters: Iterable[AgentOverrideAgentPostSessionToolAppToolParameter]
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


class AgentOverrideAgentPostSessionToolCustomToolConditionEquation(TypedDict, total=False):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class AgentOverrideAgentPostSessionToolCustomToolCondition(TypedDict, total=False):
    """Optional gate; the step only runs when the condition holds.

    Defaults to always running.
    """

    equations: Required[Iterable[AgentOverrideAgentPostSessionToolCustomToolConditionEquation]]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]


class AgentOverrideAgentPostSessionToolCustomToolParameters(TypedDict, total=False):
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


class AgentOverrideAgentPostSessionToolCustomTool(TypedDict, total=False):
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

    condition: AgentOverrideAgentPostSessionToolCustomToolCondition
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

    parameters: AgentOverrideAgentPostSessionToolCustomToolParameters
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


class AgentOverrideAgentPostSessionToolCodeToolConditionEquation(TypedDict, total=False):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class AgentOverrideAgentPostSessionToolCodeToolCondition(TypedDict, total=False):
    """Optional gate; the step only runs when the condition holds.

    Defaults to always running.
    """

    equations: Required[Iterable[AgentOverrideAgentPostSessionToolCodeToolConditionEquation]]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]


class AgentOverrideAgentPostSessionToolCodeTool(TypedDict, total=False):
    code: Required[str]
    """JavaScript code to execute in the sandbox."""

    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state edges). Must be consisted of a-z, A-Z, 0-9, or
    contain underscores and dashes, with a maximum length of 64 (no space allowed).
    """

    type: Required[Literal["code"]]

    condition: AgentOverrideAgentPostSessionToolCodeToolCondition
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


class AgentOverrideAgentPostSessionToolSendSMSToolSMSContentSMSContentPredefined(TypedDict, total=False):
    text: str
    """The static message to be sent in the SMS. Can contain dynamic variables."""

    type: Literal["predefined"]


class AgentOverrideAgentPostSessionToolSendSMSToolSMSContentSMSContentInferred(TypedDict, total=False):
    prompt: str
    """The prompt to be used to help infer the SMS content.

    The model will take the global prompt, the call transcript, and this prompt
    together to deduce the right message to send. Can contain dynamic variables.
    """

    type: Literal["inferred"]


class AgentOverrideAgentPostSessionToolSendSMSToolSMSContentSMSContentTemplate(TypedDict, total=False):
    template: Required[Literal["info_collection"]]
    """The template to use for the SMS content.

    "info_collection" sends a predefined message requesting information from the
    user.
    """

    type: Required[Literal["template"]]


AgentOverrideAgentPostSessionToolSendSMSToolSMSContent: TypeAlias = Union[
    AgentOverrideAgentPostSessionToolSendSMSToolSMSContentSMSContentPredefined,
    AgentOverrideAgentPostSessionToolSendSMSToolSMSContentSMSContentInferred,
    AgentOverrideAgentPostSessionToolSendSMSToolSMSContentSMSContentTemplate,
]


class AgentOverrideAgentPostSessionToolSendSMSToolConditionEquation(TypedDict, total=False):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class AgentOverrideAgentPostSessionToolSendSMSToolCondition(TypedDict, total=False):
    """Optional gate; the step only runs when the condition holds.

    Defaults to always running.
    """

    equations: Required[Iterable[AgentOverrideAgentPostSessionToolSendSMSToolConditionEquation]]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]


class AgentOverrideAgentPostSessionToolSendSMSToolSMSDestinationDestinationCustomerNumber(TypedDict, total=False):
    type: Required[Literal["customer_number"]]


class AgentOverrideAgentPostSessionToolSendSMSToolSMSDestinationDestinationPhoneNumber(TypedDict, total=False):
    phone_number: Required[str]
    """Destination phone number in E.164 format."""

    type: Required[Literal["phone_number"]]

    ignore_e164_validation: bool
    """
    If true, skip E.164 validation for this phone number (same semantics as
    transfer_call ignore_e164_validation).
    """


AgentOverrideAgentPostSessionToolSendSMSToolSMSDestination: TypeAlias = Union[
    AgentOverrideAgentPostSessionToolSendSMSToolSMSDestinationDestinationCustomerNumber,
    AgentOverrideAgentPostSessionToolSendSMSToolSMSDestinationDestinationPhoneNumber,
    Optional[object],
]


class AgentOverrideAgentPostSessionToolSendSMSToolSMSSenderSenderCurrentNumber(TypedDict, total=False):
    type: Required[Literal["current_number"]]


class AgentOverrideAgentPostSessionToolSendSMSToolSMSSenderSenderRetellLongCode(TypedDict, total=False):
    type: Required[Literal["retell_long_code"]]


AgentOverrideAgentPostSessionToolSendSMSToolSMSSender: TypeAlias = Union[
    AgentOverrideAgentPostSessionToolSendSMSToolSMSSenderSenderCurrentNumber,
    AgentOverrideAgentPostSessionToolSendSMSToolSMSSenderSenderRetellLongCode,
    Optional[object],
]


class AgentOverrideAgentPostSessionToolSendSMSTool(TypedDict, total=False):
    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state edges). Must be consisted of a-z, A-Z, 0-9, or
    contain underscores and dashes, with a maximum length of 64 (no space allowed).
    """

    sms_content: Required[AgentOverrideAgentPostSessionToolSendSMSToolSMSContent]

    type: Required[Literal["send_sms"]]

    condition: AgentOverrideAgentPostSessionToolSendSMSToolCondition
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

    sms_destination: AgentOverrideAgentPostSessionToolSendSMSToolSMSDestination
    """SMS destination number configuration.

    If omitted, the message is sent to the customer number on the call.
    """

    sms_sender: AgentOverrideAgentPostSessionToolSendSMSToolSMSSender
    """SMS sender number configuration.

    If omitted, the message is sent from the agent's phone number.
    """

    speak_after_execution: bool
    """Whether the agent should speak after the SMS tool finishes execution."""

    speak_during_execution: bool
    """If true, the agent will speak a short line before sending the SMS.

    If omitted, defaults to true (same as end_call / transfer_call tools).
    """


AgentOverrideAgentPostSessionTool: TypeAlias = Union[
    AgentOverrideAgentPostSessionToolAppTool,
    AgentOverrideAgentPostSessionToolCustomTool,
    AgentOverrideAgentPostSessionToolCodeTool,
    AgentOverrideAgentPostSessionToolSendSMSTool,
]


class AgentOverrideAgentPreSessionToolAppToolOutputSelectionUnionMember0(TypedDict, total=False):
    mode: Required[Literal["all"]]

    fields: SequenceNotStr[str]
    """Not used at runtime; stored and returned as-is for the UI."""


class AgentOverrideAgentPreSessionToolAppToolOutputSelectionUnionMember1(TypedDict, total=False):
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


AgentOverrideAgentPreSessionToolAppToolOutputSelection: TypeAlias = Union[
    AgentOverrideAgentPreSessionToolAppToolOutputSelectionUnionMember0,
    AgentOverrideAgentPreSessionToolAppToolOutputSelectionUnionMember1,
]


class AgentOverrideAgentPreSessionToolAppToolParameter(TypedDict, total=False):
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


class AgentOverrideAgentPreSessionToolAppTool(TypedDict, total=False):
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

    output_selection: AgentOverrideAgentPreSessionToolAppToolOutputSelection
    """Which fields of a successful JSON tool response the agent and the transcript
    see.

    Omit to keep all fields. Does not affect response_variables, which are always
    extracted from the raw response. Non-JSON responses and failed tool results are
    not filtered. Response size limits still apply.
    """

    parameters: Iterable[AgentOverrideAgentPreSessionToolAppToolParameter]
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


class AgentOverrideAgentPreSessionToolCustomToolParameters(TypedDict, total=False):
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


class AgentOverrideAgentPreSessionToolCustomTool(TypedDict, total=False):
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

    parameters: AgentOverrideAgentPreSessionToolCustomToolParameters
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


class AgentOverrideAgentPreSessionToolCodeTool(TypedDict, total=False):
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


AgentOverrideAgentPreSessionTool: TypeAlias = Union[
    AgentOverrideAgentPreSessionToolAppTool,
    AgentOverrideAgentPreSessionToolCustomTool,
    AgentOverrideAgentPreSessionToolCodeTool,
]


class AgentOverrideAgentResponseEngineResponseEngineRetellLm(TypedDict, total=False):
    llm_id: Required[str]
    """id of the Retell LLM Response Engine."""

    type: Required[Literal["retell-llm"]]
    """type of the Response Engine."""

    version: Optional[float]
    """Version of the Retell LLM Response Engine."""


class AgentOverrideAgentResponseEngineResponseEngineCustomLm(TypedDict, total=False):
    llm_websocket_url: Required[str]
    """LLM websocket url of the custom LLM."""

    type: Required[Literal["custom-llm"]]
    """type of the Response Engine."""


class AgentOverrideAgentResponseEngineResponseEngineConversationFlow(TypedDict, total=False):
    conversation_flow_id: Required[str]
    """ID of the Conversation Flow Response Engine."""

    type: Required[Literal["conversation-flow"]]
    """type of the Response Engine."""

    version: Optional[float]
    """Version of the Conversation Flow Response Engine."""


AgentOverrideAgentResponseEngine: TypeAlias = Union[
    AgentOverrideAgentResponseEngineResponseEngineRetellLm,
    AgentOverrideAgentResponseEngineResponseEngineCustomLm,
    AgentOverrideAgentResponseEngineResponseEngineConversationFlow,
]


class AgentOverrideAgent(TypedDict, total=False):
    """Override chat agent settings for this session.

    Only Retell LLM and conversation flow response engines are supported. An overridden response engine without a version uses its latest version, resolved when the chat is created.
    """

    agent_name: Optional[str]
    """The name of the chat agent. Only used for your own reference."""

    auto_close_message: Optional[str]
    """Message to display when the chat is automatically closed."""

    contact_memory_config: AgentOverrideAgentContactMemoryConfig
    """Contact memory settings for phone calls and SMS chats.

    Creating an agent defaults enable_update to false and enable_read to true.
    Updates only change the supplied flags; omitted flags stay unchanged and an
    empty object has no effect. Set a flag to false to disable it. The configuration
    cannot be cleared. Existing agents without this configuration have both
    disabled.
    """

    data_storage_retention_days: Optional[int]
    """Number of days to retain call/chat data before automatic deletion.

    Must be between 1 and 730 days. If not set, data is retained forever (no
    automatic deletion).
    """

    data_storage_setting: Optional[Literal["everything", "everything_except_pii", "basic_attributes_only"]]
    """Controls what data is stored for this agent.

    "everything" stores all data including transcripts and recordings.
    "everything_except_pii" stores data but excludes PII when possible based on PII
    configuration. "basic_attributes_only" stores only basic metadata. If not set,
    defaults to "everything".
    """

    end_chat_after_silence_ms: Optional[int]
    """If users stay silent for a period after agent speech, end the chat.

    The minimum value allowed is 120,000 ms (2 minutes). The maximum value allowed
    is 259,200,000 ms (72 hours). By default, this is set to 3,600,000 (1 hour).
    """

    guardrail_config: AgentOverrideAgentGuardrailConfig
    """
    Configuration for guardrail checks to detect and prevent prohibited topics in
    agent output and user input.
    """

    handbook_config: AgentOverrideAgentHandbookConfig
    """Enable and customize handbook prompts.

    Sending this field replaces the complete handbook configuration. Voice-only
    handbooks are not available for chat agents.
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

    opt_in_signed_url: bool
    """Whether this agent opts in to signed url for public log.

    If not set, default value of false will apply.
    """

    pii_config: AgentOverrideAgentPiiConfig
    """Configuration for PII scrubbing from transcripts and recordings."""

    post_chat_analysis_data: Optional[Iterable[AgentOverrideAgentPostChatAnalysisData]]
    """Post chat analysis data to extract from the chat.

    This data will augment the pre-defined variables extracted in the chat analysis.
    This will be available after the chat ends.
    """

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
    """The model to use for post chat analysis.

    Defaults to tell-1 when the agent is created without one.
    """

    post_session_tools: Optional[Iterable[AgentOverrideAgentPostSessionTool]]
    """
    Integration (Agent Functions) tools run as a dependency graph at chat end, after
    post-chat analysis. Each tool can be gated by a condition. Set to null to clear.
    """

    pre_session_tools: Optional[Iterable[AgentOverrideAgentPreSessionTool]]
    """
    Integration (Agent Functions) tools run as a dependency graph before the chat's
    first message. Outputs are injected as dynamic variables. Set to null to clear.
    """

    response_engine: AgentOverrideAgentResponseEngine
    """The Response Engine to attach to the agent.

    It is used to generate responses for the agent. You need to create a Response
    Engine first before attaching it to an agent.
    """

    signed_url_expiration_ms: Optional[int]
    """The expiration time for the signed url in milliseconds.

    Only applicable when opt_in_signed_url is true. If not set, default value of
    86400000 (24 hours) will apply.
    """

    timezone: Optional[str]
    """IANA timezone for the agent (e.g.

    America/New_York). Defaults to America/Los_Angeles if not set.
    """

    version_title: Optional[str]
    """Optional title of the chat agent version. Used for your own reference."""

    webhook_events: Optional[List[Literal["chat_started", "chat_ended", "chat_analyzed", "transcript_updated"]]]
    """Which webhook events this agent should receive.

    If not set, defaults to chat_started, chat_ended, chat_analyzed.
    """

    webhook_timeout_ms: int
    """The timeout for the webhook in milliseconds.

    If not set, default value of 10000 will apply.
    """

    webhook_url: Optional[str]
    """The webhook for agent to listen to chat events.

    See what events it would get at [webhook doc](/features/webhook). If set, will
    binds webhook events for this agent to the specified url, and will ignore the
    account level webhook for this agent. Set to `null` to remove webhook url from
    this agent.
    """


class AgentOverrideConversationFlowKBConfigKBConfig(TypedDict, total=False):
    filter_score: float
    """Similarity threshold for filtering search results"""

    top_k: int
    """Max number of chunks to retrieve for always-on search.

    As-needed search uses an adaptive limit.
    """


AgentOverrideConversationFlowKBConfig: TypeAlias = Union[
    AgentOverrideConversationFlowKBConfigKBConfig, Optional[object]
]


class AgentOverrideConversationFlowModelConfigPrimary(TypedDict, total=False):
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
    """Available LLM models for agents."""

    tier: Literal["standard", "fast", "ultrafast"]
    """Capacity tier for a model.

    standard is always available. fast draws from dedicated capacity for lower,
    steadier latency, and ultrafast is faster still on voice agents; faster tiers
    cost more. Each model offers its own set of tiers, and a tier the model does not
    offer is rejected.
    """


class AgentOverrideConversationFlowModelConfig(TypedDict, total=False):
    """Model settings for this chat.

    Omitted settings are inherited. type is required when primary is supplied. Chat supports cascading text models without a backup model.
    """

    backup: Optional[object]
    """Set to null to remove an inherited backup model."""

    primary: AgentOverrideConversationFlowModelConfigPrimary

    temperature: float
    """Randomness of the response, from 0 to 1.

    Defaults to 0; a lower value is recommended for tool calling.
    """

    type: Literal["cascading"]


class AgentOverrideConversationFlow(TypedDict, total=False):
    """Settings for this chat's conversation flow response engine.

    Nodes, prompts, and tools cannot be overridden. Node knowledge bases remain additive, and node retrieval settings take precedence.
    """

    kb_config: AgentOverrideConversationFlowKBConfig
    """Replaces the flow's retrieval settings.

    Omitted keys use defaults of 3 for top_k and 0.6 for filter_score. Null resets
    to these defaults.
    """

    knowledge_base_ids: Optional[SequenceNotStr[str]]
    """Replaces the flow's knowledge base IDs.

    Omit to inherit them, or set to null or an empty array to clear them. Node
    knowledge bases are unaffected.
    """

    model_config: AgentOverrideConversationFlowModelConfig
    """Model settings for this chat.

    Omitted settings are inherited. type is required when primary is supplied. Chat
    supports cascading text models without a backup model.
    """

    start_speaker: Literal["user", "agent"]
    """Who starts the chat."""


class AgentOverrideRetellLlmKBConfigKBConfig(TypedDict, total=False):
    filter_score: float
    """Similarity threshold for filtering search results"""

    top_k: int
    """Max number of chunks to retrieve for always-on search.

    As-needed search uses an adaptive limit.
    """


AgentOverrideRetellLlmKBConfig: TypeAlias = Union[AgentOverrideRetellLlmKBConfigKBConfig, Optional[object]]


class AgentOverrideRetellLlmModelConfigPrimary(TypedDict, total=False):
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
    """Available LLM models for agents."""

    tier: Literal["standard", "fast", "ultrafast"]
    """Capacity tier for a model.

    standard is always available. fast draws from dedicated capacity for lower,
    steadier latency, and ultrafast is faster still on voice agents; faster tiers
    cost more. Each model offers its own set of tiers, and a tier the model does not
    offer is rejected.
    """


class AgentOverrideRetellLlmModelConfig(TypedDict, total=False):
    """Model settings for this chat.

    Omitted settings are inherited. type is required when primary is supplied. Chat supports cascading text models without a backup model.
    """

    backup: Optional[object]
    """Set to null to remove an inherited backup model."""

    primary: AgentOverrideRetellLlmModelConfigPrimary

    temperature: float
    """Randomness of the response, from 0 to 1.

    Defaults to 0; a lower value is recommended for tool calling.
    """

    type: Literal["cascading"]


class AgentOverrideRetellLlm(TypedDict, total=False):
    """Settings for this chat's Retell LLM response engine.

    Prompts and tools cannot be overridden.
    """

    begin_message: Optional[str]
    """First message from the agent.

    Null generates the opening message dynamically; an empty string waits for the
    user to speak first.
    """

    kb_config: AgentOverrideRetellLlmKBConfig
    """Replaces the retrieval settings.

    Omitted keys use defaults of 3 for top_k and 0.6 for filter_score. Null resets
    to these defaults.
    """

    knowledge_base_ids: Optional[SequenceNotStr[str]]
    """Replaces the engine's knowledge base IDs.

    Omit to inherit them, or set to null or an empty array to clear them.
    """

    model_config: AgentOverrideRetellLlmModelConfig
    """Model settings for this chat.

    Omitted settings are inherited. type is required when primary is supplied. Chat
    supports cascading text models without a backup model.
    """

    start_speaker: Literal["user", "agent"]
    """Who starts the chat."""


class AgentOverride(TypedDict, total=False):
    """Override settings for this chat session.

    Supplied overrides are saved when the chat is created and do not modify the saved agent or response engine. Swapped agents use their own settings.
    """

    agent: AgentOverrideAgent
    """Override chat agent settings for this session.

    Only Retell LLM and conversation flow response engines are supported. An
    overridden response engine without a version uses its latest version, resolved
    when the chat is created.
    """

    conversation_flow: AgentOverrideConversationFlow
    """Settings for this chat's conversation flow response engine.

    Nodes, prompts, and tools cannot be overridden. Node knowledge bases remain
    additive, and node retrieval settings take precedence.
    """

    retell_llm: AgentOverrideRetellLlm
    """Settings for this chat's Retell LLM response engine.

    Prompts and tools cannot be overridden.
    """
