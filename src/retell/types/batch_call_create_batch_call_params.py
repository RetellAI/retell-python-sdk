# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Union, Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = [
    "BatchCallCreateBatchCallParams",
    "Task",
    "TaskAgentOverride",
    "TaskAgentOverrideAgent",
    "TaskAgentOverrideAgentCallScreeningOption",
    "TaskAgentOverrideAgentContactMemoryConfig",
    "TaskAgentOverrideAgentCustomSttConfig",
    "TaskAgentOverrideAgentGuardrailConfig",
    "TaskAgentOverrideAgentHandbookConfig",
    "TaskAgentOverrideAgentHandbookConfigAIDisclosure",
    "TaskAgentOverrideAgentHandbookConfigConversational",
    "TaskAgentOverrideAgentHandbookConfigCustomerSupport",
    "TaskAgentOverrideAgentHandbookConfigEchoVerification",
    "TaskAgentOverrideAgentHandbookConfigHighEmpathy",
    "TaskAgentOverrideAgentHandbookConfigNatoPhoneticAlphabet",
    "TaskAgentOverrideAgentHandbookConfigNaturalFillerWords",
    "TaskAgentOverrideAgentHandbookConfigScopeBoundaries",
    "TaskAgentOverrideAgentHandbookConfigSmartMatching",
    "TaskAgentOverrideAgentHandbookConfigSpeechNormalization",
    "TaskAgentOverrideAgentIvrOption",
    "TaskAgentOverrideAgentIvrOptionAction",
    "TaskAgentOverrideAgentPiiConfig",
    "TaskAgentOverrideAgentPostCallAnalysisData",
    "TaskAgentOverrideAgentPostCallAnalysisDataStringAnalysisData",
    "TaskAgentOverrideAgentPostCallAnalysisDataEnumAnalysisData",
    "TaskAgentOverrideAgentPostCallAnalysisDataBooleanAnalysisData",
    "TaskAgentOverrideAgentPostCallAnalysisDataNumberAnalysisData",
    "TaskAgentOverrideAgentPostCallAnalysisDataCallPresetAnalysisData",
    "TaskAgentOverrideAgentPostSessionTool",
    "TaskAgentOverrideAgentPostSessionToolAppTool",
    "TaskAgentOverrideAgentPostSessionToolAppToolCondition",
    "TaskAgentOverrideAgentPostSessionToolAppToolConditionEquation",
    "TaskAgentOverrideAgentPostSessionToolAppToolOutputSelection",
    "TaskAgentOverrideAgentPostSessionToolAppToolOutputSelectionUnionMember0",
    "TaskAgentOverrideAgentPostSessionToolAppToolOutputSelectionUnionMember1",
    "TaskAgentOverrideAgentPostSessionToolAppToolParameter",
    "TaskAgentOverrideAgentPostSessionToolCustomTool",
    "TaskAgentOverrideAgentPostSessionToolCustomToolCondition",
    "TaskAgentOverrideAgentPostSessionToolCustomToolConditionEquation",
    "TaskAgentOverrideAgentPostSessionToolCustomToolParameters",
    "TaskAgentOverrideAgentPostSessionToolCodeTool",
    "TaskAgentOverrideAgentPostSessionToolCodeToolCondition",
    "TaskAgentOverrideAgentPostSessionToolCodeToolConditionEquation",
    "TaskAgentOverrideAgentPostSessionToolSendSMSTool",
    "TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSContent",
    "TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSContentSMSContentPredefined",
    "TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSContentSMSContentInferred",
    "TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSContentSMSContentTemplate",
    "TaskAgentOverrideAgentPostSessionToolSendSMSToolCondition",
    "TaskAgentOverrideAgentPostSessionToolSendSMSToolConditionEquation",
    "TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSDestination",
    "TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSDestinationDestinationCustomerNumber",
    "TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSDestinationDestinationPhoneNumber",
    "TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSSender",
    "TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSSenderSenderCurrentNumber",
    "TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSSenderSenderRetellLongCode",
    "TaskAgentOverrideAgentPreSessionTool",
    "TaskAgentOverrideAgentPreSessionToolAppTool",
    "TaskAgentOverrideAgentPreSessionToolAppToolOutputSelection",
    "TaskAgentOverrideAgentPreSessionToolAppToolOutputSelectionUnionMember0",
    "TaskAgentOverrideAgentPreSessionToolAppToolOutputSelectionUnionMember1",
    "TaskAgentOverrideAgentPreSessionToolAppToolParameter",
    "TaskAgentOverrideAgentPreSessionToolCustomTool",
    "TaskAgentOverrideAgentPreSessionToolCustomToolParameters",
    "TaskAgentOverrideAgentPreSessionToolCodeTool",
    "TaskAgentOverrideAgentPronunciationDictionary",
    "TaskAgentOverrideAgentResponseEngine",
    "TaskAgentOverrideAgentResponseEngineResponseEngineRetellLm",
    "TaskAgentOverrideAgentResponseEngineResponseEngineCustomLm",
    "TaskAgentOverrideAgentResponseEngineResponseEngineConversationFlow",
    "TaskAgentOverrideAgentUserDtmfOptions",
    "TaskAgentOverrideAgentVoicemailOption",
    "TaskAgentOverrideAgentVoicemailOptionAction",
    "TaskAgentOverrideAgentVoicemailOptionActionVoicemailActionPrompt",
    "TaskAgentOverrideAgentVoicemailOptionActionVoicemailActionStaticText",
    "TaskAgentOverrideAgentVoicemailOptionActionVoicemailActionHangup",
    "TaskAgentOverrideAgentVoicemailOptionActionVoicemailActionBridgeTransfer",
    "TaskAgentOverrideConversationFlow",
    "TaskAgentOverrideConversationFlowAsNeededKBConfig",
    "TaskAgentOverrideConversationFlowKBConfig",
    "TaskAgentOverrideConversationFlowModelConfig",
    "TaskAgentOverrideConversationFlowModelConfigCascadingModelConfig",
    "TaskAgentOverrideConversationFlowModelConfigCascadingModelConfigBackup",
    "TaskAgentOverrideConversationFlowModelConfigCascadingModelConfigBackupBackupModelRef",
    "TaskAgentOverrideConversationFlowModelConfigCascadingModelConfigPrimary",
    "TaskAgentOverrideConversationFlowModelConfigS2SModelConfig",
    "TaskAgentOverrideConversationFlowModelConfigS2SModelConfigPrimary",
    "TaskAgentOverrideConversationFlowModelConfigDuplexModelConfig",
    "TaskAgentOverrideConversationFlowModelConfigDuplexModelConfigBackend",
    "TaskAgentOverrideConversationFlowModelConfigDuplexModelConfigBackup",
    "TaskAgentOverrideConversationFlowModelConfigDuplexModelConfigBackupBackupModelRef",
    "TaskAgentOverrideConversationFlowModelConfigDuplexModelConfigPrimary",
    "TaskAgentOverrideRetellLlm",
    "TaskAgentOverrideRetellLlmAsNeededKBConfig",
    "TaskAgentOverrideRetellLlmGeneralTool",
    "TaskAgentOverrideRetellLlmGeneralToolEscalateChatTool",
    "TaskAgentOverrideRetellLlmGeneralToolEscalateChatToolDestination",
    "TaskAgentOverrideRetellLlmGeneralToolEscalateChatToolDestinationDestination",
    "TaskAgentOverrideRetellLlmGeneralToolEscalateChatToolDestinationDestinationParameters",
    "TaskAgentOverrideRetellLlmGeneralToolEscalateChatToolHandoffMessage",
    "TaskAgentOverrideRetellLlmGeneralToolEscalateChatToolHandoffMessageNodeInstructionPrompt",
    "TaskAgentOverrideRetellLlmGeneralToolEscalateChatToolHandoffMessageNodeInstructionStaticText",
    "TaskAgentOverrideRetellLlmGeneralToolEndCallTool",
    "TaskAgentOverrideRetellLlmGeneralToolTransferCallTool",
    "TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferDestination",
    "TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferDestinationTransferDestinationPredefined",
    "TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferDestinationTransferDestinationInferred",
    "TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOption",
    "TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionColdTransfer",
    "TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionWarmTransfer",
    "TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferIvrOption",
    "TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOption",
    "TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOptionWarmTransferPrompt",
    "TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOptionWarmTransferStaticMessage",
    "TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOption",
    "TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOptionWarmTransferPrompt",
    "TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOptionWarmTransferStaticMessage",
    "TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransfer",
    "TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferAgenticTransferConfig",
    "TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferAgenticTransferConfigTransferAgent",
    "TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOption",
    "TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOptionWarmTransferPrompt",
    "TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOptionWarmTransferStaticMessage",
    "TaskAgentOverrideRetellLlmGeneralToolAgentSwapTool",
    "TaskAgentOverrideRetellLlmGeneralToolPressDigitTool",
    "TaskAgentOverrideRetellLlmGeneralToolSendSMSTool",
    "TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSContent",
    "TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSContentSMSContentPredefined",
    "TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSContentSMSContentInferred",
    "TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSContentSMSContentTemplate",
    "TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSDestination",
    "TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSDestinationDestinationCustomerNumber",
    "TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSDestinationDestinationPhoneNumber",
    "TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSSender",
    "TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSSenderSenderCurrentNumber",
    "TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSSenderSenderRetellLongCode",
    "TaskAgentOverrideRetellLlmGeneralToolCustomTool",
    "TaskAgentOverrideRetellLlmGeneralToolCustomToolParameters",
    "TaskAgentOverrideRetellLlmGeneralToolCodeTool",
    "TaskAgentOverrideRetellLlmGeneralToolExtractDynamicVariableTool",
    "TaskAgentOverrideRetellLlmGeneralToolExtractDynamicVariableToolVariable",
    "TaskAgentOverrideRetellLlmGeneralToolExtractDynamicVariableToolVariableStringAnalysisData",
    "TaskAgentOverrideRetellLlmGeneralToolExtractDynamicVariableToolVariableEnumAnalysisData",
    "TaskAgentOverrideRetellLlmGeneralToolExtractDynamicVariableToolVariableBooleanAnalysisData",
    "TaskAgentOverrideRetellLlmGeneralToolExtractDynamicVariableToolVariableNumberAnalysisData",
    "TaskAgentOverrideRetellLlmGeneralToolBridgeTransferTool",
    "TaskAgentOverrideRetellLlmGeneralToolCancelTransferTool",
    "TaskAgentOverrideRetellLlmGeneralToolMcpTool",
    "TaskAgentOverrideRetellLlmGeneralToolAppTool",
    "TaskAgentOverrideRetellLlmGeneralToolAppToolOutputSelection",
    "TaskAgentOverrideRetellLlmGeneralToolAppToolOutputSelectionUnionMember0",
    "TaskAgentOverrideRetellLlmGeneralToolAppToolOutputSelectionUnionMember1",
    "TaskAgentOverrideRetellLlmGeneralToolAppToolParameter",
    "TaskAgentOverrideRetellLlmKBConfig",
    "TaskAgentOverrideRetellLlmModelConfig",
    "TaskAgentOverrideRetellLlmModelConfigCascadingModelConfig",
    "TaskAgentOverrideRetellLlmModelConfigCascadingModelConfigBackup",
    "TaskAgentOverrideRetellLlmModelConfigCascadingModelConfigBackupBackupModelRef",
    "TaskAgentOverrideRetellLlmModelConfigCascadingModelConfigPrimary",
    "TaskAgentOverrideRetellLlmModelConfigS2SModelConfig",
    "TaskAgentOverrideRetellLlmModelConfigS2SModelConfigPrimary",
    "TaskAgentOverrideRetellLlmModelConfigDuplexModelConfig",
    "TaskAgentOverrideRetellLlmModelConfigDuplexModelConfigBackend",
    "TaskAgentOverrideRetellLlmModelConfigDuplexModelConfigBackup",
    "TaskAgentOverrideRetellLlmModelConfigDuplexModelConfigBackupBackupModelRef",
    "TaskAgentOverrideRetellLlmModelConfigDuplexModelConfigPrimary",
    "CallTimeWindow",
    "CallTimeWindowWindow",
]


class BatchCallCreateBatchCallParams(TypedDict, total=False):
    from_number: Required[str]
    """The number you own in E.164 format.

    Must be a number purchased from Retell or imported to Retell.
    """

    tasks: Required[Iterable[Task]]
    """A list of individual call tasks to be executed as part of the batch call.

    Each task represents a single outbound call and includes details such as the
    recipient's phone number and optional dynamic variables to personalize the call
    content.
    """

    call_time_window: CallTimeWindow
    """Allowed calling windows in a specific timezone.

    Each window is a half-open interval [startMin, endMin) in minutes since 00:00
    local time. Cross-midnight windows are NOT allowed (must satisfy startMin <
    endMin). `endMin = 1440` (24:00) is valid.
    """

    name: str
    """The name of the batch call. Only used for your own reference."""

    reserved_concurrency: int
    """
    Number of concurrency reserved for all other calls that are not triggered by
    batch calls, such as inbound calls.
    """

    trigger_timestamp: float
    """
    The scheduled time for sending the batch call, represented as a Unix timestamp
    in milliseconds. If omitted, the call will be sent immediately.
    """


class TaskAgentOverrideAgentCallScreeningOption(TypedDict, total=False):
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


class TaskAgentOverrideAgentContactMemoryConfig(TypedDict, total=False):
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


class TaskAgentOverrideAgentCustomSttConfig(TypedDict, total=False):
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


class TaskAgentOverrideAgentGuardrailConfig(TypedDict, total=False):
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


class TaskAgentOverrideAgentHandbookConfigAIDisclosure(TypedDict, total=False):
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty string intentionally injects no prompt for this handbook.
    """

    custom_prompt: Optional[str]


class TaskAgentOverrideAgentHandbookConfigConversational(TypedDict, total=False):
    """Conversational handbook."""

    custom_prompt: Optional[str]


class TaskAgentOverrideAgentHandbookConfigCustomerSupport(TypedDict, total=False):
    """Customer Support handbook."""

    custom_prompt: Optional[str]


class TaskAgentOverrideAgentHandbookConfigEchoVerification(TypedDict, total=False):
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty string intentionally injects no prompt for this handbook.
    """

    custom_prompt: Optional[str]


class TaskAgentOverrideAgentHandbookConfigHighEmpathy(TypedDict, total=False):
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty string intentionally injects no prompt for this handbook.
    """

    custom_prompt: Optional[str]


class TaskAgentOverrideAgentHandbookConfigNatoPhoneticAlphabet(TypedDict, total=False):
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty string intentionally injects no prompt for this handbook.
    """

    custom_prompt: Optional[str]


class TaskAgentOverrideAgentHandbookConfigNaturalFillerWords(TypedDict, total=False):
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty string intentionally injects no prompt for this handbook.
    """

    custom_prompt: Optional[str]


class TaskAgentOverrideAgentHandbookConfigScopeBoundaries(TypedDict, total=False):
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty string intentionally injects no prompt for this handbook.
    """

    custom_prompt: Optional[str]


class TaskAgentOverrideAgentHandbookConfigSmartMatching(TypedDict, total=False):
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty string intentionally injects no prompt for this handbook.
    """

    custom_prompt: Optional[str]


class TaskAgentOverrideAgentHandbookConfigSpeechNormalization(TypedDict, total=False):
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty string intentionally injects no prompt for this handbook.
    """

    custom_prompt: Optional[str]


class TaskAgentOverrideAgentHandbookConfig(TypedDict, total=False):
    """Enable and customize handbook prompts.

    Sending this field replaces the complete handbook configuration.
    """

    ai_disclosure: TaskAgentOverrideAgentHandbookConfigAIDisclosure
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty
    string intentionally injects no prompt for this handbook.
    """

    conversational: TaskAgentOverrideAgentHandbookConfigConversational
    """Conversational handbook."""

    customer_support: TaskAgentOverrideAgentHandbookConfigCustomerSupport
    """Customer Support handbook."""

    echo_verification: TaskAgentOverrideAgentHandbookConfigEchoVerification
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty
    string intentionally injects no prompt for this handbook.
    """

    high_empathy: TaskAgentOverrideAgentHandbookConfigHighEmpathy
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty
    string intentionally injects no prompt for this handbook.
    """

    nato_phonetic_alphabet: TaskAgentOverrideAgentHandbookConfigNatoPhoneticAlphabet
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty
    string intentionally injects no prompt for this handbook.
    """

    natural_filler_words: TaskAgentOverrideAgentHandbookConfigNaturalFillerWords
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty
    string intentionally injects no prompt for this handbook.
    """

    scope_boundaries: TaskAgentOverrideAgentHandbookConfigScopeBoundaries
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty
    string intentionally injects no prompt for this handbook.
    """

    smart_matching: TaskAgentOverrideAgentHandbookConfigSmartMatching
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty
    string intentionally injects no prompt for this handbook.
    """

    speech_normalization: TaskAgentOverrideAgentHandbookConfigSpeechNormalization
    """Configuration for an enabled handbook.

    Omit custom_prompt or set it to null to use the Retell-provided prompt. An empty
    string intentionally injects no prompt for this handbook.
    """


class TaskAgentOverrideAgentIvrOptionAction(TypedDict, total=False):
    type: Required[Literal["hangup"]]


class TaskAgentOverrideAgentIvrOption(TypedDict, total=False):
    """
    If this option is set, the call will try to detect IVR in the first 3 minutes of the call. Actions defined will be applied when the IVR is detected. Set this to null to disable IVR detection.
    """

    action: Required[TaskAgentOverrideAgentIvrOptionAction]

    detection_prompt: Optional[str]
    """Optionally describe what should be treated as an IVR.

    Leave as null to use the default definition.
    """


class TaskAgentOverrideAgentPiiConfig(TypedDict, total=False):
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


class TaskAgentOverrideAgentPostCallAnalysisDataStringAnalysisData(TypedDict, total=False):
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


class TaskAgentOverrideAgentPostCallAnalysisDataEnumAnalysisData(TypedDict, total=False):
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


class TaskAgentOverrideAgentPostCallAnalysisDataBooleanAnalysisData(TypedDict, total=False):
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


class TaskAgentOverrideAgentPostCallAnalysisDataNumberAnalysisData(TypedDict, total=False):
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


class TaskAgentOverrideAgentPostCallAnalysisDataCallPresetAnalysisData(TypedDict, total=False):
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


TaskAgentOverrideAgentPostCallAnalysisData: TypeAlias = Union[
    TaskAgentOverrideAgentPostCallAnalysisDataStringAnalysisData,
    TaskAgentOverrideAgentPostCallAnalysisDataEnumAnalysisData,
    TaskAgentOverrideAgentPostCallAnalysisDataBooleanAnalysisData,
    TaskAgentOverrideAgentPostCallAnalysisDataNumberAnalysisData,
    TaskAgentOverrideAgentPostCallAnalysisDataCallPresetAnalysisData,
]


class TaskAgentOverrideAgentPostSessionToolAppToolConditionEquation(TypedDict, total=False):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class TaskAgentOverrideAgentPostSessionToolAppToolCondition(TypedDict, total=False):
    """Optional gate; the step only runs when the condition holds.

    Defaults to always running.
    """

    equations: Required[Iterable[TaskAgentOverrideAgentPostSessionToolAppToolConditionEquation]]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]


class TaskAgentOverrideAgentPostSessionToolAppToolOutputSelectionUnionMember0(TypedDict, total=False):
    mode: Required[Literal["all"]]

    fields: SequenceNotStr[str]
    """Not used at runtime; stored and returned as-is for the UI."""


class TaskAgentOverrideAgentPostSessionToolAppToolOutputSelectionUnionMember1(TypedDict, total=False):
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


TaskAgentOverrideAgentPostSessionToolAppToolOutputSelection: TypeAlias = Union[
    TaskAgentOverrideAgentPostSessionToolAppToolOutputSelectionUnionMember0,
    TaskAgentOverrideAgentPostSessionToolAppToolOutputSelectionUnionMember1,
]


class TaskAgentOverrideAgentPostSessionToolAppToolParameter(TypedDict, total=False):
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


class TaskAgentOverrideAgentPostSessionToolAppTool(TypedDict, total=False):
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

    condition: TaskAgentOverrideAgentPostSessionToolAppToolCondition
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

    output_selection: TaskAgentOverrideAgentPostSessionToolAppToolOutputSelection
    """Which fields of a successful JSON tool response the agent and the transcript
    see.

    Omit to keep all fields. Does not affect response_variables, which are always
    extracted from the raw response. Non-JSON responses and failed tool results are
    not filtered. Response size limits still apply.
    """

    parameters: Iterable[TaskAgentOverrideAgentPostSessionToolAppToolParameter]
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


class TaskAgentOverrideAgentPostSessionToolCustomToolConditionEquation(TypedDict, total=False):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class TaskAgentOverrideAgentPostSessionToolCustomToolCondition(TypedDict, total=False):
    """Optional gate; the step only runs when the condition holds.

    Defaults to always running.
    """

    equations: Required[Iterable[TaskAgentOverrideAgentPostSessionToolCustomToolConditionEquation]]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]


class TaskAgentOverrideAgentPostSessionToolCustomToolParameters(TypedDict, total=False):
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


class TaskAgentOverrideAgentPostSessionToolCustomTool(TypedDict, total=False):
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

    condition: TaskAgentOverrideAgentPostSessionToolCustomToolCondition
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

    parameters: TaskAgentOverrideAgentPostSessionToolCustomToolParameters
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


class TaskAgentOverrideAgentPostSessionToolCodeToolConditionEquation(TypedDict, total=False):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class TaskAgentOverrideAgentPostSessionToolCodeToolCondition(TypedDict, total=False):
    """Optional gate; the step only runs when the condition holds.

    Defaults to always running.
    """

    equations: Required[Iterable[TaskAgentOverrideAgentPostSessionToolCodeToolConditionEquation]]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]


class TaskAgentOverrideAgentPostSessionToolCodeTool(TypedDict, total=False):
    code: Required[str]
    """JavaScript code to execute in the sandbox."""

    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state edges). Must be consisted of a-z, A-Z, 0-9, or
    contain underscores and dashes, with a maximum length of 64 (no space allowed).
    """

    type: Required[Literal["code"]]

    condition: TaskAgentOverrideAgentPostSessionToolCodeToolCondition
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


class TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSContentSMSContentPredefined(TypedDict, total=False):
    text: str
    """The static message to be sent in the SMS. Can contain dynamic variables."""

    type: Literal["predefined"]


class TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSContentSMSContentInferred(TypedDict, total=False):
    prompt: str
    """The prompt to be used to help infer the SMS content.

    The model will take the global prompt, the call transcript, and this prompt
    together to deduce the right message to send. Can contain dynamic variables.
    """

    type: Literal["inferred"]


class TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSContentSMSContentTemplate(TypedDict, total=False):
    template: Required[Literal["info_collection"]]
    """The template to use for the SMS content.

    "info_collection" sends a predefined message requesting information from the
    user.
    """

    type: Required[Literal["template"]]


TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSContent: TypeAlias = Union[
    TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSContentSMSContentPredefined,
    TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSContentSMSContentInferred,
    TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSContentSMSContentTemplate,
]


class TaskAgentOverrideAgentPostSessionToolSendSMSToolConditionEquation(TypedDict, total=False):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class TaskAgentOverrideAgentPostSessionToolSendSMSToolCondition(TypedDict, total=False):
    """Optional gate; the step only runs when the condition holds.

    Defaults to always running.
    """

    equations: Required[Iterable[TaskAgentOverrideAgentPostSessionToolSendSMSToolConditionEquation]]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]


class TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSDestinationDestinationCustomerNumber(TypedDict, total=False):
    type: Required[Literal["customer_number"]]


class TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSDestinationDestinationPhoneNumber(TypedDict, total=False):
    phone_number: Required[str]
    """Destination phone number in E.164 format."""

    type: Required[Literal["phone_number"]]

    ignore_e164_validation: bool
    """
    If true, skip E.164 validation for this phone number (same semantics as
    transfer_call ignore_e164_validation).
    """


TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSDestination: TypeAlias = Union[
    TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSDestinationDestinationCustomerNumber,
    TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSDestinationDestinationPhoneNumber,
    Optional[object],
]


class TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSSenderSenderCurrentNumber(TypedDict, total=False):
    type: Required[Literal["current_number"]]


class TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSSenderSenderRetellLongCode(TypedDict, total=False):
    type: Required[Literal["retell_long_code"]]


TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSSender: TypeAlias = Union[
    TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSSenderSenderCurrentNumber,
    TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSSenderSenderRetellLongCode,
    Optional[object],
]


class TaskAgentOverrideAgentPostSessionToolSendSMSTool(TypedDict, total=False):
    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state edges). Must be consisted of a-z, A-Z, 0-9, or
    contain underscores and dashes, with a maximum length of 64 (no space allowed).
    """

    sms_content: Required[TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSContent]

    type: Required[Literal["send_sms"]]

    condition: TaskAgentOverrideAgentPostSessionToolSendSMSToolCondition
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

    sms_destination: TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSDestination
    """SMS destination number configuration.

    If omitted, the message is sent to the customer number on the call.
    """

    sms_sender: TaskAgentOverrideAgentPostSessionToolSendSMSToolSMSSender
    """SMS sender number configuration.

    If omitted, the message is sent from the agent's phone number.
    """

    speak_after_execution: bool
    """Whether the agent should speak after the SMS tool finishes execution."""

    speak_during_execution: bool
    """If true, the agent will speak a short line before sending the SMS.

    If omitted, defaults to true (same as end_call / transfer_call tools).
    """


TaskAgentOverrideAgentPostSessionTool: TypeAlias = Union[
    TaskAgentOverrideAgentPostSessionToolAppTool,
    TaskAgentOverrideAgentPostSessionToolCustomTool,
    TaskAgentOverrideAgentPostSessionToolCodeTool,
    TaskAgentOverrideAgentPostSessionToolSendSMSTool,
]


class TaskAgentOverrideAgentPreSessionToolAppToolOutputSelectionUnionMember0(TypedDict, total=False):
    mode: Required[Literal["all"]]

    fields: SequenceNotStr[str]
    """Not used at runtime; stored and returned as-is for the UI."""


class TaskAgentOverrideAgentPreSessionToolAppToolOutputSelectionUnionMember1(TypedDict, total=False):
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


TaskAgentOverrideAgentPreSessionToolAppToolOutputSelection: TypeAlias = Union[
    TaskAgentOverrideAgentPreSessionToolAppToolOutputSelectionUnionMember0,
    TaskAgentOverrideAgentPreSessionToolAppToolOutputSelectionUnionMember1,
]


class TaskAgentOverrideAgentPreSessionToolAppToolParameter(TypedDict, total=False):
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


class TaskAgentOverrideAgentPreSessionToolAppTool(TypedDict, total=False):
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

    output_selection: TaskAgentOverrideAgentPreSessionToolAppToolOutputSelection
    """Which fields of a successful JSON tool response the agent and the transcript
    see.

    Omit to keep all fields. Does not affect response_variables, which are always
    extracted from the raw response. Non-JSON responses and failed tool results are
    not filtered. Response size limits still apply.
    """

    parameters: Iterable[TaskAgentOverrideAgentPreSessionToolAppToolParameter]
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


class TaskAgentOverrideAgentPreSessionToolCustomToolParameters(TypedDict, total=False):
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


class TaskAgentOverrideAgentPreSessionToolCustomTool(TypedDict, total=False):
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

    parameters: TaskAgentOverrideAgentPreSessionToolCustomToolParameters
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


class TaskAgentOverrideAgentPreSessionToolCodeTool(TypedDict, total=False):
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


TaskAgentOverrideAgentPreSessionTool: TypeAlias = Union[
    TaskAgentOverrideAgentPreSessionToolAppTool,
    TaskAgentOverrideAgentPreSessionToolCustomTool,
    TaskAgentOverrideAgentPreSessionToolCodeTool,
]


class TaskAgentOverrideAgentPronunciationDictionary(TypedDict, total=False):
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


class TaskAgentOverrideAgentResponseEngineResponseEngineRetellLm(TypedDict, total=False):
    llm_id: Required[str]
    """id of the Retell LLM Response Engine."""

    type: Required[Literal["retell-llm"]]
    """type of the Response Engine."""

    version: Optional[float]
    """Version of the Retell LLM Response Engine."""


class TaskAgentOverrideAgentResponseEngineResponseEngineCustomLm(TypedDict, total=False):
    llm_websocket_url: Required[str]
    """LLM websocket url of the custom LLM."""

    type: Required[Literal["custom-llm"]]
    """type of the Response Engine."""


class TaskAgentOverrideAgentResponseEngineResponseEngineConversationFlow(TypedDict, total=False):
    conversation_flow_id: Required[str]
    """ID of the Conversation Flow Response Engine."""

    type: Required[Literal["conversation-flow"]]
    """type of the Response Engine."""

    version: Optional[float]
    """Version of the Conversation Flow Response Engine."""


TaskAgentOverrideAgentResponseEngine: TypeAlias = Union[
    TaskAgentOverrideAgentResponseEngineResponseEngineRetellLm,
    TaskAgentOverrideAgentResponseEngineResponseEngineCustomLm,
    TaskAgentOverrideAgentResponseEngineResponseEngineConversationFlow,
]


class TaskAgentOverrideAgentUserDtmfOptions(TypedDict, total=False):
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


class TaskAgentOverrideAgentVoicemailOptionActionVoicemailActionPrompt(TypedDict, total=False):
    text: Required[str]
    """
    The prompt used to generate the text to be spoken when the call is detected to
    be in voicemail.
    """

    type: Required[Literal["prompt"]]


class TaskAgentOverrideAgentVoicemailOptionActionVoicemailActionStaticText(TypedDict, total=False):
    text: Required[str]
    """The text to be spoken when the call is detected to be in voicemail."""

    type: Required[Literal["static_text"]]


class TaskAgentOverrideAgentVoicemailOptionActionVoicemailActionHangup(TypedDict, total=False):
    type: Required[Literal["hangup"]]


class TaskAgentOverrideAgentVoicemailOptionActionVoicemailActionBridgeTransfer(TypedDict, total=False):
    type: Required[Literal["bridge_transfer"]]


TaskAgentOverrideAgentVoicemailOptionAction: TypeAlias = Union[
    TaskAgentOverrideAgentVoicemailOptionActionVoicemailActionPrompt,
    TaskAgentOverrideAgentVoicemailOptionActionVoicemailActionStaticText,
    TaskAgentOverrideAgentVoicemailOptionActionVoicemailActionHangup,
    TaskAgentOverrideAgentVoicemailOptionActionVoicemailActionBridgeTransfer,
]


class TaskAgentOverrideAgentVoicemailOption(TypedDict, total=False):
    """
    If this option is set, the call will try to detect voicemail in the first 3 minutes of the call. Actions defined (hangup, or leave a message) will be applied when the voicemail is detected. Set this to null to disable voicemail detection.
    """

    action: Required[TaskAgentOverrideAgentVoicemailOptionAction]

    detection_prompt: Optional[str]
    """Optionally describe what should be treated as voicemail.

    Leave as null to use the default definition.
    """


class TaskAgentOverrideAgent(TypedDict, total=False):
    """Override agent configuration settings.

    Any properties specified here will override the base agent configuration for this call. If a Retell LLM or Conversation Flow response engine is specified without a version, it uses the latest version.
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

    call_screening_option: Optional[TaskAgentOverrideAgentCallScreeningOption]
    """
    If this option is set, the agent prompt will include call screen handling
    instructions for identity and call purpose questions. Set this to null to
    disable call screen prompt instructions.
    """

    contact_memory_config: TaskAgentOverrideAgentContactMemoryConfig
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

    custom_stt_config: Optional[TaskAgentOverrideAgentCustomSttConfig]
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

    guardrail_config: TaskAgentOverrideAgentGuardrailConfig
    """
    Configuration for guardrail checks to detect and prevent prohibited topics in
    agent output and user input.
    """

    handbook_config: TaskAgentOverrideAgentHandbookConfig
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

    ivr_option: Optional[TaskAgentOverrideAgentIvrOption]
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

    pii_config: TaskAgentOverrideAgentPiiConfig
    """Configuration for PII scrubbing from transcripts and recordings."""

    post_call_analysis_data: Optional[Iterable[TaskAgentOverrideAgentPostCallAnalysisData]]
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

    post_session_tools: Optional[Iterable[TaskAgentOverrideAgentPostSessionTool]]
    """
    Integration (Agent Functions) tools run as a dependency graph during teardown,
    after post-call analysis. Each tool can be gated by a condition. On calls the
    graph is stopped after five minutes so teardown can finish. Set to null to
    clear.
    """

    pre_session_tools: Optional[Iterable[TaskAgentOverrideAgentPreSessionTool]]
    """
    Integration (Agent Functions) tools run as a dependency graph during session
    setup, before the agent's first message. Outputs are injected as dynamic
    variables. On calls the graph gets one minute unless an outbound caller will be
    dialed after setup, in which case it gets five minutes. Past that session
    initialization continues and any remaining tools finish in the background, so
    their outputs no longer reach the agent's prompt. Set to null to clear.
    """

    pronunciation_dictionary: Optional[Iterable[TaskAgentOverrideAgentPronunciationDictionary]]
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

    response_engine: TaskAgentOverrideAgentResponseEngine
    """The Response Engine to attach to the agent.

    It is used to generate responses for the agent. You need to create a Response
    Engine first before attaching it to an agent.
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

    user_dtmf_options: Optional[TaskAgentOverrideAgentUserDtmfOptions]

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

    voice_id: str
    """Unique voice id used for the agent.

    Use a `voice_id` from list-voices, or one returned by clone-voice or
    add-community-voice.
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

    voicemail_option: Optional[TaskAgentOverrideAgentVoicemailOption]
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


class TaskAgentOverrideConversationFlowAsNeededKBConfig(TypedDict, total=False):
    """Settings for the shared as-needed knowledge base search tool."""

    execution_message_description: str
    """The message for the agent to speak while the search runs."""

    execution_message_type: Literal["prompt", "static_text"]
    """Type of execution message.

    "prompt" means the agent will use execution_message_description as a prompt to
    generate the message. "static_text" means the agent will speak the
    execution_message_description directly. Defaults to "prompt".
    """

    speak_during_execution: bool
    """If true, the agent speaks while the search runs."""

    when_to_search: str
    """When the agent should search the as-needed knowledge bases.

    Added to the search tool description.
    """


class TaskAgentOverrideConversationFlowKBConfig(TypedDict, total=False):
    """Knowledge base configuration for RAG retrieval."""

    filter_score: float
    """Similarity threshold for filtering search results"""

    top_k: int
    """Max number of chunks to retrieve for always-on search.

    As-needed search uses an adaptive limit.
    """


class TaskAgentOverrideConversationFlowModelConfigCascadingModelConfigBackupBackupModelRef(TypedDict, total=False):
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


TaskAgentOverrideConversationFlowModelConfigCascadingModelConfigBackup: TypeAlias = Union[
    TaskAgentOverrideConversationFlowModelConfigCascadingModelConfigBackupBackupModelRef, Optional[object]
]


class TaskAgentOverrideConversationFlowModelConfigCascadingModelConfigPrimary(TypedDict, total=False):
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


class TaskAgentOverrideConversationFlowModelConfigCascadingModelConfig(TypedDict, total=False):
    backup: TaskAgentOverrideConversationFlowModelConfigCascadingModelConfigBackup
    """
    A text LLM that runs alongside the primary and takes over when the primary is
    slow.
    """

    primary: TaskAgentOverrideConversationFlowModelConfigCascadingModelConfigPrimary

    temperature: float
    """Randomness of the response, from 0 to 1.

    Defaults to 0; a lower value is recommended for tool calling.
    """

    type: Literal["cascading"]
    """Runs a text LLM with a separate voice. This is the default type."""


class TaskAgentOverrideConversationFlowModelConfigS2SModelConfigPrimary(TypedDict, total=False):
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


class TaskAgentOverrideConversationFlowModelConfigS2SModelConfig(TypedDict, total=False):
    primary: TaskAgentOverrideConversationFlowModelConfigS2SModelConfigPrimary

    temperature: float
    """Randomness of the response, from 0 to 1.

    Defaults to 0; a lower value is recommended for tool calling.
    """

    type: Literal["s2s"]
    """Runs a speech-to-speech model."""


class TaskAgentOverrideConversationFlowModelConfigDuplexModelConfigBackend(TypedDict, total=False):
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


class TaskAgentOverrideConversationFlowModelConfigDuplexModelConfigBackupBackupModelRef(TypedDict, total=False):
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


TaskAgentOverrideConversationFlowModelConfigDuplexModelConfigBackup: TypeAlias = Union[
    TaskAgentOverrideConversationFlowModelConfigDuplexModelConfigBackupBackupModelRef, Optional[object]
]


class TaskAgentOverrideConversationFlowModelConfigDuplexModelConfigPrimary(TypedDict, total=False):
    model: Required[Literal["gpt-live-1.2", "gpt-live-1.1", "gpt-live-1"]]


class TaskAgentOverrideConversationFlowModelConfigDuplexModelConfig(TypedDict, total=False):
    """Retell LLMs only.

    A full-duplex voice model talks to the user and delegates to a cascading backend model, which runs the LLM's prompt, tools and knowledge base. Requires backend, and the Retell LLM's voice_prompt. Tools' speak_during_execution is ignored, since the voice model covers the wait itself, and speak_after_execution is always on.
    """

    backend: TaskAgentOverrideConversationFlowModelConfigDuplexModelConfigBackend
    """The text LLM that answers the voice model's delegations."""

    backup: TaskAgentOverrideConversationFlowModelConfigDuplexModelConfigBackup
    """A backup for the backend model."""

    primary: TaskAgentOverrideConversationFlowModelConfigDuplexModelConfigPrimary

    temperature: float
    """Randomness of the response, from 0 to 1.

    Defaults to 0; a lower value is recommended for tool calling.
    """

    type: Literal["duplex"]
    """Runs a full-duplex voice model with a cascading backend."""


TaskAgentOverrideConversationFlowModelConfig: TypeAlias = Union[
    TaskAgentOverrideConversationFlowModelConfigCascadingModelConfig,
    TaskAgentOverrideConversationFlowModelConfigS2SModelConfig,
    TaskAgentOverrideConversationFlowModelConfigDuplexModelConfig,
]


class TaskAgentOverrideConversationFlow(TypedDict, total=False):
    """Override conversation flow configuration settings.

    Only applicable when using conversation flow as the response engine. Supported attributes - model_config, knowledge_base_ids, kb_config, start_speaker, begin_after_user_silence_ms. A model_config override can set backup to null to remove it for this call.
    """

    as_needed_kb_config: TaskAgentOverrideConversationFlowAsNeededKBConfig
    """Settings for the shared as-needed knowledge base search tool."""

    as_needed_knowledge_base_ids: SequenceNotStr[str]
    """Knowledge base IDs available to the shared as-needed search tool."""

    begin_after_user_silence_ms: Optional[int]
    """
    If set, the AI will begin the conversation after waiting for the user for the
    duration (in milliseconds) specified by this attribute. This only applies if the
    agent is configured to wait for the user to speak first. If not set, the agent
    will wait indefinitely for the user to speak.
    """

    kb_config: TaskAgentOverrideConversationFlowKBConfig
    """Knowledge base configuration for RAG retrieval."""

    knowledge_base_ids: Optional[SequenceNotStr[str]]
    """Knowledge base IDs for RAG (Retrieval-Augmented Generation)."""

    model_config: TaskAgentOverrideConversationFlowModelConfig
    """Model settings for the response engine.

    type decides which models primary and backup accept. On update, each top-level
    key replaces the current one and omitted keys are kept; set backup to null to
    remove it. Changing type requires primary and clears backup, while temperature
    carries over. In agent_override, type is required whenever primary is set;
    setting backup to null disables it for that call only.
    """

    start_speaker: Literal["user", "agent"]
    """Who starts the conversation - user or agent."""


class TaskAgentOverrideRetellLlmAsNeededKBConfig(TypedDict, total=False):
    """Settings for the shared as-needed knowledge base search tool."""

    execution_message_description: str
    """The message for the agent to speak while the search runs."""

    execution_message_type: Literal["prompt", "static_text"]
    """Type of execution message.

    "prompt" means the agent will use execution_message_description as a prompt to
    generate the message. "static_text" means the agent will speak the
    execution_message_description directly. Defaults to "prompt".
    """

    speak_during_execution: bool
    """If true, the agent speaks while the search runs."""

    when_to_search: str
    """When the agent should search the as-needed knowledge bases.

    Added to the search tool description.
    """


class TaskAgentOverrideRetellLlmGeneralToolEscalateChatToolDestinationDestinationParameters(TypedDict, total=False):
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


class TaskAgentOverrideRetellLlmGeneralToolEscalateChatToolDestinationDestination(TypedDict, total=False):
    method: Required[Literal["POST", "PUT"]]

    url: Required[str]
    """Customer webhook URL for transfer requests and forwarded SMS messages."""

    headers: Dict[str, str]

    max_retry: int

    parameters: TaskAgentOverrideRetellLlmGeneralToolEscalateChatToolDestinationDestinationParameters
    """
    Customer-defined fields nested in args on chat_transfer_requested events, in the
    same format as custom function parameters. A property with const is sent as that
    fixed value, with dynamic variables such as {{customer_id}} resolved. Any other
    property is inferred by the LLM from its description.
    """

    query_params: Dict[str, str]

    timeout_ms: int


class TaskAgentOverrideRetellLlmGeneralToolEscalateChatToolDestination(TypedDict, total=False):
    destination: Required[TaskAgentOverrideRetellLlmGeneralToolEscalateChatToolDestinationDestination]

    type: Required[Literal["webhook"]]


class TaskAgentOverrideRetellLlmGeneralToolEscalateChatToolHandoffMessageNodeInstructionPrompt(TypedDict, total=False):
    text: Required[str]
    """The prompt text for the instruction"""

    type: Required[Literal["prompt"]]
    """Type of instruction"""


class TaskAgentOverrideRetellLlmGeneralToolEscalateChatToolHandoffMessageNodeInstructionStaticText(
    TypedDict, total=False
):
    text: Required[str]
    """The static text for the instruction"""

    type: Required[Literal["static_text"]]
    """Type of instruction"""


TaskAgentOverrideRetellLlmGeneralToolEscalateChatToolHandoffMessage: TypeAlias = Union[
    TaskAgentOverrideRetellLlmGeneralToolEscalateChatToolHandoffMessageNodeInstructionPrompt,
    TaskAgentOverrideRetellLlmGeneralToolEscalateChatToolHandoffMessageNodeInstructionStaticText,
]


class TaskAgentOverrideRetellLlmGeneralToolEscalateChatTool(TypedDict, total=False):
    destination: Required[TaskAgentOverrideRetellLlmGeneralToolEscalateChatToolDestination]

    handoff_message: Required[TaskAgentOverrideRetellLlmGeneralToolEscalateChatToolHandoffMessage]
    """
    What the agent says once the destination webhook returns a 2xx response, right
    before the human takes over.
    """

    name: Required[str]

    type: Required[Literal["escalate_chat"]]

    description: str


class TaskAgentOverrideRetellLlmGeneralToolEndCallTool(TypedDict, total=False):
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


class TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferDestinationTransferDestinationPredefined(
    TypedDict, total=False
):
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


class TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferDestinationTransferDestinationInferred(
    TypedDict, total=False
):
    prompt: Required[str]
    """The prompt to be used to help infer the transfer destination.

    The model will take the global prompt, the call transcript, and this prompt
    together to deduce the right number to transfer to. Can contain dynamic
    variables.
    """

    type: Required[Literal["inferred"]]
    """The type of transfer destination."""


TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferDestination: TypeAlias = Union[
    TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferDestinationTransferDestinationPredefined,
    TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferDestinationTransferDestinationInferred,
]


class TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionColdTransfer(
    TypedDict, total=False
):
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


class TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferIvrOption(
    TypedDict, total=False
):
    """IVR navigation option to run when doing human detection.

    This prompt will guide the AI on how to navigate the IVR system.
    """

    prompt: str
    """The prompt to be used for warm handoff. Can contain dynamic variables."""

    type: Literal["prompt"]


class TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOptionWarmTransferPrompt(
    TypedDict, total=False
):
    prompt: str
    """The prompt to be used for warm handoff. Can contain dynamic variables."""

    type: Literal["prompt"]


class TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOptionWarmTransferStaticMessage(
    TypedDict, total=False
):
    message: str
    """The static message to be used for warm handoff. Can contain dynamic variables."""

    type: Literal["static_message"]


TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOption: TypeAlias = Union[
    TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOptionWarmTransferPrompt,
    TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOptionWarmTransferStaticMessage,
]


class TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOptionWarmTransferPrompt(
    TypedDict, total=False
):
    prompt: str
    """The prompt to be used for warm handoff. Can contain dynamic variables."""

    type: Literal["prompt"]


class TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOptionWarmTransferStaticMessage(
    TypedDict, total=False
):
    message: str
    """The static message to be used for warm handoff. Can contain dynamic variables."""

    type: Literal["static_message"]


TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOption: TypeAlias = Union[
    TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOptionWarmTransferPrompt,
    TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOptionWarmTransferStaticMessage,
]


class TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionWarmTransfer(
    TypedDict, total=False
):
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

    ivr_option: TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferIvrOption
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

    private_handoff_option: TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPrivateHandoffOption
    """
    If set, when transfer is connected, will say the handoff message only to the
    agent receiving the transfer. Can leave either a static message or a dynamic one
    based on prompt. Set to null to disable warm handoff.
    """

    public_handoff_option: (
        TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionWarmTransferPublicHandoffOption
    )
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


class TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferAgenticTransferConfigTransferAgent(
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


class TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferAgenticTransferConfig(
    TypedDict, total=False
):
    """Configuration for agentic warm transfer. Required for agentic warm transfer."""

    action_on_timeout: Literal["bridge_transfer", "cancel_transfer"]
    """The action to take when the transfer agent times out without making a decision.

    Defaults to cancel_transfer.
    """

    transfer_agent: TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferAgenticTransferConfigTransferAgent
    """The agent that will mediate the transfer decision."""

    transfer_timeout_ms: float
    """
    The maximum time to wait for the transfer agent to make a decision, in
    milliseconds. Defaults to 30000 (30 seconds).
    """


class TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOptionWarmTransferPrompt(
    TypedDict, total=False
):
    prompt: str
    """The prompt to be used for warm handoff. Can contain dynamic variables."""

    type: Literal["prompt"]


class TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOptionWarmTransferStaticMessage(
    TypedDict, total=False
):
    message: str
    """The static message to be used for warm handoff. Can contain dynamic variables."""

    type: Literal["static_message"]


TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOption: TypeAlias = Union[
    TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOptionWarmTransferPrompt,
    TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOptionWarmTransferStaticMessage,
]


class TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransfer(
    TypedDict, total=False
):
    agentic_transfer_config: Required[
        TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferAgenticTransferConfig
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

    public_handoff_option: TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransferPublicHandoffOption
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


TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOption: TypeAlias = Union[
    TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionColdTransfer,
    TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionWarmTransfer,
    TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOptionTransferOptionAgenticWarmTransfer,
]


class TaskAgentOverrideRetellLlmGeneralToolTransferCallTool(TypedDict, total=False):
    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state edges).
    """

    transfer_destination: Required[TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferDestination]

    transfer_option: Required[TaskAgentOverrideRetellLlmGeneralToolTransferCallToolTransferOption]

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


class TaskAgentOverrideRetellLlmGeneralToolAgentSwapTool(TypedDict, total=False):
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


class TaskAgentOverrideRetellLlmGeneralToolPressDigitTool(TypedDict, total=False):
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


class TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSContentSMSContentPredefined(TypedDict, total=False):
    text: str
    """The static message to be sent in the SMS. Can contain dynamic variables."""

    type: Literal["predefined"]


class TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSContentSMSContentInferred(TypedDict, total=False):
    prompt: str
    """The prompt to be used to help infer the SMS content.

    The model will take the global prompt, the call transcript, and this prompt
    together to deduce the right message to send. Can contain dynamic variables.
    """

    type: Literal["inferred"]


class TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSContentSMSContentTemplate(TypedDict, total=False):
    template: Required[Literal["info_collection"]]
    """The template to use for the SMS content.

    "info_collection" sends a predefined message requesting information from the
    user.
    """

    type: Required[Literal["template"]]


TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSContent: TypeAlias = Union[
    TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSContentSMSContentPredefined,
    TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSContentSMSContentInferred,
    TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSContentSMSContentTemplate,
]


class TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSDestinationDestinationCustomerNumber(TypedDict, total=False):
    type: Required[Literal["customer_number"]]


class TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSDestinationDestinationPhoneNumber(TypedDict, total=False):
    phone_number: Required[str]
    """Destination phone number in E.164 format."""

    type: Required[Literal["phone_number"]]

    ignore_e164_validation: bool
    """
    If true, skip E.164 validation for this phone number (same semantics as
    transfer_call ignore_e164_validation).
    """


TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSDestination: TypeAlias = Union[
    TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSDestinationDestinationCustomerNumber,
    TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSDestinationDestinationPhoneNumber,
    Optional[object],
]


class TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSSenderSenderCurrentNumber(TypedDict, total=False):
    type: Required[Literal["current_number"]]


class TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSSenderSenderRetellLongCode(TypedDict, total=False):
    type: Required[Literal["retell_long_code"]]


TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSSender: TypeAlias = Union[
    TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSSenderSenderCurrentNumber,
    TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSSenderSenderRetellLongCode,
    Optional[object],
]


class TaskAgentOverrideRetellLlmGeneralToolSendSMSTool(TypedDict, total=False):
    name: Required[str]
    """Name of the tool.

    Must be unique within all tools available to LLM at any given time (general
    tools + state tools + state edges). Must be consisted of a-z, A-Z, 0-9, or
    contain underscores and dashes, with a maximum length of 64 (no space allowed).
    """

    sms_content: Required[TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSContent]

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

    sms_destination: TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSDestination
    """SMS destination number configuration.

    If omitted, the message is sent to the customer number on the call.
    """

    sms_sender: TaskAgentOverrideRetellLlmGeneralToolSendSMSToolSMSSender
    """SMS sender number configuration.

    If omitted, the message is sent from the agent's phone number.
    """

    speak_after_execution: bool
    """Whether the agent should speak after the SMS tool finishes execution."""

    speak_during_execution: bool
    """If true, the agent will speak a short line before sending the SMS.

    If omitted, defaults to true (same as end_call / transfer_call tools).
    """


class TaskAgentOverrideRetellLlmGeneralToolCustomToolParameters(TypedDict, total=False):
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


class TaskAgentOverrideRetellLlmGeneralToolCustomTool(TypedDict, total=False):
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

    parameters: TaskAgentOverrideRetellLlmGeneralToolCustomToolParameters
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


class TaskAgentOverrideRetellLlmGeneralToolCodeTool(TypedDict, total=False):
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


class TaskAgentOverrideRetellLlmGeneralToolExtractDynamicVariableToolVariableStringAnalysisData(TypedDict, total=False):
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


class TaskAgentOverrideRetellLlmGeneralToolExtractDynamicVariableToolVariableEnumAnalysisData(TypedDict, total=False):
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


class TaskAgentOverrideRetellLlmGeneralToolExtractDynamicVariableToolVariableBooleanAnalysisData(
    TypedDict, total=False
):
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


class TaskAgentOverrideRetellLlmGeneralToolExtractDynamicVariableToolVariableNumberAnalysisData(TypedDict, total=False):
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


TaskAgentOverrideRetellLlmGeneralToolExtractDynamicVariableToolVariable: TypeAlias = Union[
    TaskAgentOverrideRetellLlmGeneralToolExtractDynamicVariableToolVariableStringAnalysisData,
    TaskAgentOverrideRetellLlmGeneralToolExtractDynamicVariableToolVariableEnumAnalysisData,
    TaskAgentOverrideRetellLlmGeneralToolExtractDynamicVariableToolVariableBooleanAnalysisData,
    TaskAgentOverrideRetellLlmGeneralToolExtractDynamicVariableToolVariableNumberAnalysisData,
]


class TaskAgentOverrideRetellLlmGeneralToolExtractDynamicVariableTool(TypedDict, total=False):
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

    variables: Required[Iterable[TaskAgentOverrideRetellLlmGeneralToolExtractDynamicVariableToolVariable]]
    """The variables to be extracted."""

    enable_typing_sound: bool
    """
    If true, play a typing sound on the agent audio track while this tool is
    executing.
    """


class TaskAgentOverrideRetellLlmGeneralToolBridgeTransferTool(TypedDict, total=False):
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


class TaskAgentOverrideRetellLlmGeneralToolCancelTransferTool(TypedDict, total=False):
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


class TaskAgentOverrideRetellLlmGeneralToolMcpTool(TypedDict, total=False):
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


class TaskAgentOverrideRetellLlmGeneralToolAppToolOutputSelectionUnionMember0(TypedDict, total=False):
    mode: Required[Literal["all"]]

    fields: SequenceNotStr[str]
    """Not used at runtime; stored and returned as-is for the UI."""


class TaskAgentOverrideRetellLlmGeneralToolAppToolOutputSelectionUnionMember1(TypedDict, total=False):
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


TaskAgentOverrideRetellLlmGeneralToolAppToolOutputSelection: TypeAlias = Union[
    TaskAgentOverrideRetellLlmGeneralToolAppToolOutputSelectionUnionMember0,
    TaskAgentOverrideRetellLlmGeneralToolAppToolOutputSelectionUnionMember1,
]


class TaskAgentOverrideRetellLlmGeneralToolAppToolParameter(TypedDict, total=False):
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


class TaskAgentOverrideRetellLlmGeneralToolAppTool(TypedDict, total=False):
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

    output_selection: TaskAgentOverrideRetellLlmGeneralToolAppToolOutputSelection
    """Which fields of a successful JSON tool response the agent and the transcript
    see.

    Omit to keep all fields. Does not affect response_variables, which are always
    extracted from the raw response. Non-JSON responses and failed tool results are
    not filtered. Response size limits still apply.
    """

    parameters: Iterable[TaskAgentOverrideRetellLlmGeneralToolAppToolParameter]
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


TaskAgentOverrideRetellLlmGeneralTool: TypeAlias = Union[
    TaskAgentOverrideRetellLlmGeneralToolEscalateChatTool,
    TaskAgentOverrideRetellLlmGeneralToolEndCallTool,
    TaskAgentOverrideRetellLlmGeneralToolTransferCallTool,
    TaskAgentOverrideRetellLlmGeneralToolAgentSwapTool,
    TaskAgentOverrideRetellLlmGeneralToolPressDigitTool,
    TaskAgentOverrideRetellLlmGeneralToolSendSMSTool,
    TaskAgentOverrideRetellLlmGeneralToolCustomTool,
    TaskAgentOverrideRetellLlmGeneralToolCodeTool,
    TaskAgentOverrideRetellLlmGeneralToolExtractDynamicVariableTool,
    TaskAgentOverrideRetellLlmGeneralToolBridgeTransferTool,
    TaskAgentOverrideRetellLlmGeneralToolCancelTransferTool,
    TaskAgentOverrideRetellLlmGeneralToolMcpTool,
    TaskAgentOverrideRetellLlmGeneralToolAppTool,
]


class TaskAgentOverrideRetellLlmKBConfig(TypedDict, total=False):
    """Knowledge base configuration for RAG retrieval."""

    filter_score: float
    """Similarity threshold for filtering search results"""

    top_k: int
    """Max number of chunks to retrieve for always-on search.

    As-needed search uses an adaptive limit.
    """


class TaskAgentOverrideRetellLlmModelConfigCascadingModelConfigBackupBackupModelRef(TypedDict, total=False):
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


TaskAgentOverrideRetellLlmModelConfigCascadingModelConfigBackup: TypeAlias = Union[
    TaskAgentOverrideRetellLlmModelConfigCascadingModelConfigBackupBackupModelRef, Optional[object]
]


class TaskAgentOverrideRetellLlmModelConfigCascadingModelConfigPrimary(TypedDict, total=False):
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


class TaskAgentOverrideRetellLlmModelConfigCascadingModelConfig(TypedDict, total=False):
    backup: TaskAgentOverrideRetellLlmModelConfigCascadingModelConfigBackup
    """
    A text LLM that runs alongside the primary and takes over when the primary is
    slow.
    """

    primary: TaskAgentOverrideRetellLlmModelConfigCascadingModelConfigPrimary

    temperature: float
    """Randomness of the response, from 0 to 1.

    Defaults to 0; a lower value is recommended for tool calling.
    """

    type: Literal["cascading"]
    """Runs a text LLM with a separate voice. This is the default type."""


class TaskAgentOverrideRetellLlmModelConfigS2SModelConfigPrimary(TypedDict, total=False):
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


class TaskAgentOverrideRetellLlmModelConfigS2SModelConfig(TypedDict, total=False):
    primary: TaskAgentOverrideRetellLlmModelConfigS2SModelConfigPrimary

    temperature: float
    """Randomness of the response, from 0 to 1.

    Defaults to 0; a lower value is recommended for tool calling.
    """

    type: Literal["s2s"]
    """Runs a speech-to-speech model."""


class TaskAgentOverrideRetellLlmModelConfigDuplexModelConfigBackend(TypedDict, total=False):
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


class TaskAgentOverrideRetellLlmModelConfigDuplexModelConfigBackupBackupModelRef(TypedDict, total=False):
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


TaskAgentOverrideRetellLlmModelConfigDuplexModelConfigBackup: TypeAlias = Union[
    TaskAgentOverrideRetellLlmModelConfigDuplexModelConfigBackupBackupModelRef, Optional[object]
]


class TaskAgentOverrideRetellLlmModelConfigDuplexModelConfigPrimary(TypedDict, total=False):
    model: Required[Literal["gpt-live-1.2", "gpt-live-1.1", "gpt-live-1"]]


class TaskAgentOverrideRetellLlmModelConfigDuplexModelConfig(TypedDict, total=False):
    """Retell LLMs only.

    A full-duplex voice model talks to the user and delegates to a cascading backend model, which runs the LLM's prompt, tools and knowledge base. Requires backend, and the Retell LLM's voice_prompt. Tools' speak_during_execution is ignored, since the voice model covers the wait itself, and speak_after_execution is always on.
    """

    backend: TaskAgentOverrideRetellLlmModelConfigDuplexModelConfigBackend
    """The text LLM that answers the voice model's delegations."""

    backup: TaskAgentOverrideRetellLlmModelConfigDuplexModelConfigBackup
    """A backup for the backend model."""

    primary: TaskAgentOverrideRetellLlmModelConfigDuplexModelConfigPrimary

    temperature: float
    """Randomness of the response, from 0 to 1.

    Defaults to 0; a lower value is recommended for tool calling.
    """

    type: Literal["duplex"]
    """Runs a full-duplex voice model with a cascading backend."""


TaskAgentOverrideRetellLlmModelConfig: TypeAlias = Union[
    TaskAgentOverrideRetellLlmModelConfigCascadingModelConfig,
    TaskAgentOverrideRetellLlmModelConfigS2SModelConfig,
    TaskAgentOverrideRetellLlmModelConfigDuplexModelConfig,
]


class TaskAgentOverrideRetellLlm(TypedDict, total=False):
    """Override Retell LLM configuration settings.

    Only applicable when using Retell LLM as the response engine. Supported attributes - model_config, knowledge_base_ids, kb_config, start_speaker, begin_after_user_silence_ms, begin_message, allow_begin_message_interruption, general_tools. A model_config override can set backup to null to remove it for this call, but cannot switch a speech-to-speech LLM to a cascading model.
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

    as_needed_kb_config: Optional[TaskAgentOverrideRetellLlmAsNeededKBConfig]
    """Settings for the shared as-needed knowledge base search tool."""

    as_needed_knowledge_base_ids: SequenceNotStr[str]
    """Knowledge base IDs available to the shared as-needed search tool."""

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

    general_tools: Optional[Iterable[TaskAgentOverrideRetellLlmGeneralTool]]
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

    kb_config: Optional[TaskAgentOverrideRetellLlmKBConfig]
    """Knowledge base configuration for RAG retrieval."""

    knowledge_base_ids: Optional[SequenceNotStr[str]]
    """A list of knowledge base ids to use for this resource."""

    model_config: TaskAgentOverrideRetellLlmModelConfig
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


class TaskAgentOverride(TypedDict, total=False):
    """For this particular call, override agent configuration with these settings.

    This allows you to customize agent behavior for individual calls without modifying the base agent.
    """

    agent: TaskAgentOverrideAgent
    """Override agent configuration settings.

    Any properties specified here will override the base agent configuration for
    this call. If a Retell LLM or Conversation Flow response engine is specified
    without a version, it uses the latest version.
    """

    conversation_flow: TaskAgentOverrideConversationFlow
    """Override conversation flow configuration settings.

    Only applicable when using conversation flow as the response engine. Supported
    attributes - model_config, knowledge_base_ids, kb_config, start_speaker,
    begin_after_user_silence_ms. A model_config override can set backup to null to
    remove it for this call.
    """

    retell_llm: TaskAgentOverrideRetellLlm
    """Override Retell LLM configuration settings.

    Only applicable when using Retell LLM as the response engine. Supported
    attributes - model_config, knowledge_base_ids, kb_config, start_speaker,
    begin_after_user_silence_ms, begin_message, allow_begin_message_interruption,
    general_tools. A model_config override can set backup to null to remove it for
    this call, but cannot switch a speech-to-speech LLM to a cascading model.
    """


class Task(TypedDict, total=False):
    to_number: Required[str]
    """The number you want to call, in E.164 format.

    If using a number purchased from Retell, only US numbers are supported as
    destination.
    """

    agent_override: TaskAgentOverride
    """For this particular call, override agent configuration with these settings.

    This allows you to customize agent behavior for individual calls without
    modifying the base agent.
    """

    custom_sip_headers: Dict[str, str]
    """Add optional custom SIP headers to the call."""

    ignore_e164_validation: bool
    """If true, the e.164 validation will be ignored for the from_number.

    This can be useful when you want to dial to internal pseudo numbers. This only
    applies when you are using custom telephony and does not apply when you are
    using Retell Telephony. If omitted, the default value is false.
    """

    metadata: object
    """An arbitrary object for storage purpose only.

    You can put anything here like your internal customer id associated with the
    call. Not used for processing. You can later get this field from the call
    object.
    """

    override_agent_id: str
    """For this particular call, override the agent used with this agent id.

    This does not bind the agent to this number, this is for one time override.
    """

    override_agent_version: Union[str, int]
    """For this particular call, override the agent version used with this version.

    This does not bind the agent to this number, this is for one time override.
    """

    retell_llm_dynamic_variables: Dict[str, str]
    """
    Add optional dynamic variables in key value pairs of string that injects into
    your Response Engine prompt and tool description. Only applicable for Response
    Engine.
    """


class CallTimeWindowWindow(TypedDict, total=False):
    end: Required[float]
    """End time in minutes since local midnight."""

    start: Required[float]
    """Start time in minutes since local midnight."""


class CallTimeWindow(TypedDict, total=False):
    """Allowed calling windows in a specific timezone.

    Each window is a half-open interval [startMin, endMin) in minutes since 00:00 local time. Cross-midnight windows are NOT allowed (must satisfy startMin < endMin). `endMin = 1440` (24:00) is valid.
    """

    windows: Required[Iterable[CallTimeWindowWindow]]
    """List of TimeWindow (start/end in minutes since local midnight)."""

    day: List[Literal["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]]
    """Optional list of days to which the windows apply.

    If omitted or empty, windows apply to every day.
    """

    timezone: str
    """IANA timezone (e.g.

    America/Los_Angeles). Defaults to America/Los_Angeles if omitted.
    """
