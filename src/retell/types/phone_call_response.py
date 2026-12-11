# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from typing_extensions import Literal, TypeAlias

from .._models import BaseModel

__all__ = [
    "PhoneCallResponse",
    "CallAnalysis",
    "CallCost",
    "CallCostProductCost",
    "Latency",
    "LatencyAsr",
    "LatencyE2E",
    "LatencyKnowledgeBase",
    "LatencyLlm",
    "LatencyLlmWebsocketNetworkRtt",
    "LatencyS2s",
    "LatencyTts",
    "LlmTokenUsage",
    "PostSessionTranscriptWithToolCall",
    "PostSessionTranscriptWithToolCallUtterance",
    "PostSessionTranscriptWithToolCallUtteranceWord",
    "PostSessionTranscriptWithToolCallUtteranceMetadata",
    "PostSessionTranscriptWithToolCallUtteranceMetadataBackupModelUsed",
    "PostSessionTranscriptWithToolCallToolCallInvocationUtterance",
    "PostSessionTranscriptWithToolCallToolCallInvocationUtteranceMetadata",
    "PostSessionTranscriptWithToolCallToolCallInvocationUtteranceMetadataBackupModelUsed",
    "PostSessionTranscriptWithToolCallToolCallResultUtterance",
    "PostSessionTranscriptWithToolCallNodeTransitionUtterance",
    "PostSessionTranscriptWithToolCallDtmfUtterance",
    "PostSessionTranscriptWithToolCallSMSUtterance",
    "PostSessionTranscriptWithToolCallSMSUtteranceMultimedia",
    "PostSessionTranscriptWithToolCallInjectedUtterance",
    "PreSessionTranscriptWithToolCall",
    "PreSessionTranscriptWithToolCallUtterance",
    "PreSessionTranscriptWithToolCallUtteranceWord",
    "PreSessionTranscriptWithToolCallUtteranceMetadata",
    "PreSessionTranscriptWithToolCallUtteranceMetadataBackupModelUsed",
    "PreSessionTranscriptWithToolCallToolCallInvocationUtterance",
    "PreSessionTranscriptWithToolCallToolCallInvocationUtteranceMetadata",
    "PreSessionTranscriptWithToolCallToolCallInvocationUtteranceMetadataBackupModelUsed",
    "PreSessionTranscriptWithToolCallToolCallResultUtterance",
    "PreSessionTranscriptWithToolCallNodeTransitionUtterance",
    "PreSessionTranscriptWithToolCallDtmfUtterance",
    "PreSessionTranscriptWithToolCallSMSUtterance",
    "PreSessionTranscriptWithToolCallSMSUtteranceMultimedia",
    "PreSessionTranscriptWithToolCallInjectedUtterance",
    "ScrubbedPostSessionTranscriptWithToolCall",
    "ScrubbedPostSessionTranscriptWithToolCallUtterance",
    "ScrubbedPostSessionTranscriptWithToolCallUtteranceWord",
    "ScrubbedPostSessionTranscriptWithToolCallUtteranceMetadata",
    "ScrubbedPostSessionTranscriptWithToolCallUtteranceMetadataBackupModelUsed",
    "ScrubbedPostSessionTranscriptWithToolCallToolCallInvocationUtterance",
    "ScrubbedPostSessionTranscriptWithToolCallToolCallInvocationUtteranceMetadata",
    "ScrubbedPostSessionTranscriptWithToolCallToolCallInvocationUtteranceMetadataBackupModelUsed",
    "ScrubbedPostSessionTranscriptWithToolCallToolCallResultUtterance",
    "ScrubbedPostSessionTranscriptWithToolCallNodeTransitionUtterance",
    "ScrubbedPostSessionTranscriptWithToolCallDtmfUtterance",
    "ScrubbedPostSessionTranscriptWithToolCallSMSUtterance",
    "ScrubbedPostSessionTranscriptWithToolCallSMSUtteranceMultimedia",
    "ScrubbedPostSessionTranscriptWithToolCallInjectedUtterance",
    "ScrubbedPreSessionTranscriptWithToolCall",
    "ScrubbedPreSessionTranscriptWithToolCallUtterance",
    "ScrubbedPreSessionTranscriptWithToolCallUtteranceWord",
    "ScrubbedPreSessionTranscriptWithToolCallUtteranceMetadata",
    "ScrubbedPreSessionTranscriptWithToolCallUtteranceMetadataBackupModelUsed",
    "ScrubbedPreSessionTranscriptWithToolCallToolCallInvocationUtterance",
    "ScrubbedPreSessionTranscriptWithToolCallToolCallInvocationUtteranceMetadata",
    "ScrubbedPreSessionTranscriptWithToolCallToolCallInvocationUtteranceMetadataBackupModelUsed",
    "ScrubbedPreSessionTranscriptWithToolCallToolCallResultUtterance",
    "ScrubbedPreSessionTranscriptWithToolCallNodeTransitionUtterance",
    "ScrubbedPreSessionTranscriptWithToolCallDtmfUtterance",
    "ScrubbedPreSessionTranscriptWithToolCallSMSUtterance",
    "ScrubbedPreSessionTranscriptWithToolCallSMSUtteranceMultimedia",
    "ScrubbedPreSessionTranscriptWithToolCallInjectedUtterance",
    "ScrubbedTranscriptWithToolCall",
    "ScrubbedTranscriptWithToolCallUtterance",
    "ScrubbedTranscriptWithToolCallUtteranceWord",
    "ScrubbedTranscriptWithToolCallUtteranceMetadata",
    "ScrubbedTranscriptWithToolCallUtteranceMetadataBackupModelUsed",
    "ScrubbedTranscriptWithToolCallToolCallInvocationUtterance",
    "ScrubbedTranscriptWithToolCallToolCallInvocationUtteranceMetadata",
    "ScrubbedTranscriptWithToolCallToolCallInvocationUtteranceMetadataBackupModelUsed",
    "ScrubbedTranscriptWithToolCallToolCallResultUtterance",
    "ScrubbedTranscriptWithToolCallNodeTransitionUtterance",
    "ScrubbedTranscriptWithToolCallDtmfUtterance",
    "ScrubbedTranscriptWithToolCallSMSUtterance",
    "ScrubbedTranscriptWithToolCallSMSUtteranceMultimedia",
    "ScrubbedTranscriptWithToolCallInjectedUtterance",
    "TelephonyIdentifier",
    "TranscriptObject",
    "TranscriptObjectWord",
    "TranscriptObjectMetadata",
    "TranscriptObjectMetadataBackupModelUsed",
    "TranscriptWithToolCall",
    "TranscriptWithToolCallUtterance",
    "TranscriptWithToolCallUtteranceWord",
    "TranscriptWithToolCallUtteranceMetadata",
    "TranscriptWithToolCallUtteranceMetadataBackupModelUsed",
    "TranscriptWithToolCallToolCallInvocationUtterance",
    "TranscriptWithToolCallToolCallInvocationUtteranceMetadata",
    "TranscriptWithToolCallToolCallInvocationUtteranceMetadataBackupModelUsed",
    "TranscriptWithToolCallToolCallResultUtterance",
    "TranscriptWithToolCallNodeTransitionUtterance",
    "TranscriptWithToolCallDtmfUtterance",
    "TranscriptWithToolCallSMSUtterance",
    "TranscriptWithToolCallSMSUtteranceMultimedia",
    "TranscriptWithToolCallInjectedUtterance",
]


class CallAnalysis(BaseModel):
    """
    Post call analysis that includes information such as sentiment, status, summary, and custom defined data to extract. Available after call ends. Subscribe to `call_analyzed` webhook event type to receive it once ready.
    """

    call_successful: Optional[bool] = None
    """
    Whether the agent seems to have a successful call with the user, where the agent
    finishes the task, and the call was complete without being cutoff.
    """

    call_summary: Optional[str] = None
    """A high level summary of the call."""

    custom_analysis_data: Optional[object] = None
    """
    Custom analysis data that was extracted based on the schema defined in agent
    post call analysis data. Can be empty if nothing is specified.
    """

    in_voicemail: Optional[bool] = None
    """Whether the call is entered voicemail."""

    user_sentiment: Optional[Literal["Negative", "Positive", "Neutral", "Unknown"]] = None
    """Sentiment of the user in the call."""


class CallCostProductCost(BaseModel):
    cost: float
    """Cost for the product in cents for the duration of the call."""

    product: str
    """Product name that has a cost associated with it."""

    is_transfer_leg_cost: Optional[bool] = None
    """True if this cost item uses transfer-leg telephony pricing."""

    sub_call_id: Optional[str] = None
    """ID of the child call that incurred this cost.

    Omitted for the parent call's own usage.
    """

    unit_price: Optional[float] = None
    """Unit price of the product in cents per second."""


class CallCost(BaseModel):
    """Cost of the call, including all the products and their costs and discount.

    A parent's cost includes its sub-calls; a sub-call's cost is its own usage breakdown and must not be added to the parent again.
    """

    combined_cost: float
    """Combined cost of all individual costs in cents"""

    product_costs: List[CallCostProductCost]
    """List of products with their unit prices and costs in cents"""

    total_duration_seconds: float
    """Total duration of the call in seconds"""

    total_duration_unit_price: float
    """Total unit duration price of all products in cents per second"""


class LatencyAsr(BaseModel):
    """
    Transcription latency (diff between the duration of the chunks streamed and the durations of the transcribed part) tracking of the call.
    """

    max: Optional[float] = None
    """Maximum latency in the call, measured in milliseconds."""

    min: Optional[float] = None
    """Minimum latency in the call, measured in milliseconds."""

    num: Optional[float] = None
    """Number of data points (number of times latency is tracked)."""

    p50: Optional[float] = None
    """50 percentile of latency, measured in milliseconds."""

    p90: Optional[float] = None
    """90 percentile of latency, measured in milliseconds."""

    p95: Optional[float] = None
    """95 percentile of latency, measured in milliseconds."""

    p99: Optional[float] = None
    """99 percentile of latency, measured in milliseconds."""

    values: Optional[List[float]] = None
    """All the latency data points in the call, measured in milliseconds."""


class LatencyE2E(BaseModel):
    """
    End to end latency (from user stops talking to agent start talking) tracking of the call. This latency does not account for the network trip time from Retell server to user frontend. The latency is tracked every time turn change between user and agent.
    """

    max: Optional[float] = None
    """Maximum latency in the call, measured in milliseconds."""

    min: Optional[float] = None
    """Minimum latency in the call, measured in milliseconds."""

    num: Optional[float] = None
    """Number of data points (number of times latency is tracked)."""

    p50: Optional[float] = None
    """50 percentile of latency, measured in milliseconds."""

    p90: Optional[float] = None
    """90 percentile of latency, measured in milliseconds."""

    p95: Optional[float] = None
    """95 percentile of latency, measured in milliseconds."""

    p99: Optional[float] = None
    """99 percentile of latency, measured in milliseconds."""

    values: Optional[List[float]] = None
    """All the latency data points in the call, measured in milliseconds."""


class LatencyKnowledgeBase(BaseModel):
    """
    Knowledge base latency (from the triggering of knowledge base retrival to all relevant context received) tracking of the call. Only populated when using knowledge base feature for the agent of the call.
    """

    max: Optional[float] = None
    """Maximum latency in the call, measured in milliseconds."""

    min: Optional[float] = None
    """Minimum latency in the call, measured in milliseconds."""

    num: Optional[float] = None
    """Number of data points (number of times latency is tracked)."""

    p50: Optional[float] = None
    """50 percentile of latency, measured in milliseconds."""

    p90: Optional[float] = None
    """90 percentile of latency, measured in milliseconds."""

    p95: Optional[float] = None
    """95 percentile of latency, measured in milliseconds."""

    p99: Optional[float] = None
    """99 percentile of latency, measured in milliseconds."""

    values: Optional[List[float]] = None
    """All the latency data points in the call, measured in milliseconds."""


class LatencyLlm(BaseModel):
    """
    LLM latency (from issue of LLM call to first speakable chunk received) tracking of the call. When using custom LLM. this latency includes LLM websocket roundtrip time between user server and Retell server.
    """

    max: Optional[float] = None
    """Maximum latency in the call, measured in milliseconds."""

    min: Optional[float] = None
    """Minimum latency in the call, measured in milliseconds."""

    num: Optional[float] = None
    """Number of data points (number of times latency is tracked)."""

    p50: Optional[float] = None
    """50 percentile of latency, measured in milliseconds."""

    p90: Optional[float] = None
    """90 percentile of latency, measured in milliseconds."""

    p95: Optional[float] = None
    """95 percentile of latency, measured in milliseconds."""

    p99: Optional[float] = None
    """99 percentile of latency, measured in milliseconds."""

    values: Optional[List[float]] = None
    """All the latency data points in the call, measured in milliseconds."""


class LatencyLlmWebsocketNetworkRtt(BaseModel):
    """
    LLM websocket roundtrip latency (between user server and Retell server) tracking of the call. Only populated for calls using custom LLM.
    """

    max: Optional[float] = None
    """Maximum latency in the call, measured in milliseconds."""

    min: Optional[float] = None
    """Minimum latency in the call, measured in milliseconds."""

    num: Optional[float] = None
    """Number of data points (number of times latency is tracked)."""

    p50: Optional[float] = None
    """50 percentile of latency, measured in milliseconds."""

    p90: Optional[float] = None
    """90 percentile of latency, measured in milliseconds."""

    p95: Optional[float] = None
    """95 percentile of latency, measured in milliseconds."""

    p99: Optional[float] = None
    """99 percentile of latency, measured in milliseconds."""

    values: Optional[List[float]] = None
    """All the latency data points in the call, measured in milliseconds."""


class LatencyS2s(BaseModel):
    """
    Speech-to-speech latency (from requesting responses of a S2S model to first byte received) tracking of the call. Only populated for calls that uses S2S model like Realtime API.
    """

    max: Optional[float] = None
    """Maximum latency in the call, measured in milliseconds."""

    min: Optional[float] = None
    """Minimum latency in the call, measured in milliseconds."""

    num: Optional[float] = None
    """Number of data points (number of times latency is tracked)."""

    p50: Optional[float] = None
    """50 percentile of latency, measured in milliseconds."""

    p90: Optional[float] = None
    """90 percentile of latency, measured in milliseconds."""

    p95: Optional[float] = None
    """95 percentile of latency, measured in milliseconds."""

    p99: Optional[float] = None
    """99 percentile of latency, measured in milliseconds."""

    values: Optional[List[float]] = None
    """All the latency data points in the call, measured in milliseconds."""


class LatencyTts(BaseModel):
    """
    Text-to-speech latency (from the triggering of TTS to first byte received) tracking of the call.
    """

    max: Optional[float] = None
    """Maximum latency in the call, measured in milliseconds."""

    min: Optional[float] = None
    """Minimum latency in the call, measured in milliseconds."""

    num: Optional[float] = None
    """Number of data points (number of times latency is tracked)."""

    p50: Optional[float] = None
    """50 percentile of latency, measured in milliseconds."""

    p90: Optional[float] = None
    """90 percentile of latency, measured in milliseconds."""

    p95: Optional[float] = None
    """95 percentile of latency, measured in milliseconds."""

    p99: Optional[float] = None
    """99 percentile of latency, measured in milliseconds."""

    values: Optional[List[float]] = None
    """All the latency data points in the call, measured in milliseconds."""


class Latency(BaseModel):
    """Latency tracking of the call, available after call ends.

    Not all fields here will be available, as it depends on the type of call and feature used.
    """

    asr: Optional[LatencyAsr] = None
    """
    Transcription latency (diff between the duration of the chunks streamed and the
    durations of the transcribed part) tracking of the call.
    """

    e2e: Optional[LatencyE2E] = None
    """
    End to end latency (from user stops talking to agent start talking) tracking of
    the call. This latency does not account for the network trip time from Retell
    server to user frontend. The latency is tracked every time turn change between
    user and agent.
    """

    knowledge_base: Optional[LatencyKnowledgeBase] = None
    """
    Knowledge base latency (from the triggering of knowledge base retrival to all
    relevant context received) tracking of the call. Only populated when using
    knowledge base feature for the agent of the call.
    """

    llm: Optional[LatencyLlm] = None
    """
    LLM latency (from issue of LLM call to first speakable chunk received) tracking
    of the call. When using custom LLM. this latency includes LLM websocket
    roundtrip time between user server and Retell server.
    """

    llm_websocket_network_rtt: Optional[LatencyLlmWebsocketNetworkRtt] = None
    """
    LLM websocket roundtrip latency (between user server and Retell server) tracking
    of the call. Only populated for calls using custom LLM.
    """

    s2s: Optional[LatencyS2s] = None
    """
    Speech-to-speech latency (from requesting responses of a S2S model to first byte
    received) tracking of the call. Only populated for calls that uses S2S model
    like Realtime API.
    """

    tts: Optional[LatencyTts] = None
    """
    Text-to-speech latency (from the triggering of TTS to first byte received)
    tracking of the call.
    """


class LlmTokenUsage(BaseModel):
    """LLM token usage of the call, available after call ends.

    Not populated if using custom LLM, realtime API, or no LLM call is made.
    """

    average: float
    """Average token count of the call."""

    num_requests: float
    """Number of requests made to the LLM."""

    values: List[float]
    """All the token count values in the call."""


class PostSessionTranscriptWithToolCallUtteranceWord(BaseModel):
    end: Optional[float] = None
    """End time of the word in the call in second.

    This is relative audio time, not wall time.
    """

    start: Optional[float] = None
    """Start time of the word in the call in second.

    This is relative audio time, not wall time.
    """

    word: Optional[str] = None
    """Word transcript (with punctuation if applicable)."""


class PostSessionTranscriptWithToolCallUtteranceMetadataBackupModelUsed(BaseModel):
    """
    The first backup model used in the Retell-managed response associated with this utterance, including tool-only requests. Does not imply every word was generated by the backup model. Absent when no backup was used or for backchannels.
    """

    backup_model: str
    """Backup model configured for this request."""

    model: str
    """Actual selected model after routing and retries."""

    primary_model: str
    """Primary model configured for this request."""

    reason: Literal["primary_failed", "preference_expired", "first_usable"]
    """Why the backup won.

    primary_failed means primary attempts failed; preference_expired means backup
    was ready within the primary preference window; first_usable means backup became
    ready after that window and won the race.
    """

    selection_latency_ms: float
    """Elapsed milliseconds from race start to winner selection."""

    backup_ready_ms: Optional[float] = None
    """Elapsed milliseconds until backup produced usable output.

    Omitted when unavailable.
    """

    primary_ready_ms: Optional[float] = None
    """Elapsed milliseconds until primary produced usable output.

    Omitted if primary was not ready when the winner was selected.
    """


class PostSessionTranscriptWithToolCallUtteranceMetadata(BaseModel):
    backup_model_used: Optional[PostSessionTranscriptWithToolCallUtteranceMetadataBackupModelUsed] = None
    """
    The first backup model used in the Retell-managed response associated with this
    utterance, including tool-only requests. Does not imply every word was generated
    by the backup model. Absent when no backup was used or for backchannels.
    """

    interrupt_id: Optional[int] = None
    """Custom LLM agent interruption identifier, when available."""

    interrupted: Optional[bool] = None
    """Whether the user cut off this agent utterance before it finished playing.

    Only set for Retell LLM and conversation flow agents; absent when the agent was
    not interrupted.
    """

    is_backchannel: Optional[bool] = None
    """Whether the utterance is a backchannel acknowledgment."""

    response_id: Optional[int] = None
    """Call-scoped agent response identifier, when available."""


class PostSessionTranscriptWithToolCallUtterance(BaseModel):
    content: str
    """Transcript of the utterances."""

    role: Literal["agent", "user", "transfer_target"]
    """Documents whether this utterance is spoken by agent or user."""

    words: List[PostSessionTranscriptWithToolCallUtteranceWord]
    """Array of words in the utterance with the word timestamp.

    Useful for understanding what word was spoken at what time. Note that the word
    timestamp is not guaranteed to be accurate, it's more like an approximation.
    """

    metadata: Optional[PostSessionTranscriptWithToolCallUtteranceMetadata] = None


class PostSessionTranscriptWithToolCallToolCallInvocationUtteranceMetadataBackupModelUsed(BaseModel):
    """Backup model that generated this tool invocation."""

    backup_model: str
    """Backup model configured for this request."""

    model: str
    """Actual selected model after routing and retries."""

    primary_model: str
    """Primary model configured for this request."""

    reason: Literal["primary_failed", "preference_expired", "first_usable"]
    """Why the backup won.

    primary_failed means primary attempts failed; preference_expired means backup
    was ready within the primary preference window; first_usable means backup became
    ready after that window and won the race.
    """

    selection_latency_ms: float
    """Elapsed milliseconds from race start to winner selection."""

    backup_ready_ms: Optional[float] = None
    """Elapsed milliseconds until backup produced usable output.

    Omitted when unavailable.
    """

    primary_ready_ms: Optional[float] = None
    """Elapsed milliseconds until primary produced usable output.

    Omitted if primary was not ready when the winner was selected.
    """


class PostSessionTranscriptWithToolCallToolCallInvocationUtteranceMetadata(BaseModel):
    backup_model_used: Optional[PostSessionTranscriptWithToolCallToolCallInvocationUtteranceMetadataBackupModelUsed] = (
        None
    )
    """Backup model that generated this tool invocation."""


class PostSessionTranscriptWithToolCallToolCallInvocationUtterance(BaseModel):
    arguments: str
    """Arguments for this tool call, it's a stringified JSON object."""

    name: str
    """Name of the tool.

    This is the configured tool name, or the node name for a built-in conversation
    flow node, so it can contain spaces and non-ASCII characters. To identify the
    kind of tool, use `type`.
    """

    role: Literal["tool_call_invocation"]
    """This is a tool call invocation."""

    tool_call_id: str
    """Tool call id, globally unique."""

    metadata: Optional[PostSessionTranscriptWithToolCallToolCallInvocationUtteranceMetadata] = None

    thought_signature: Optional[str] = None
    """Optional thought signature from Google Gemini thinking models.

    This is used internally to maintain reasoning chain in multi-turn function
    calling.
    """

    type: Optional[str] = None
    """Kind of tool.

    Known values are `custom`, `code`, `mcp`, `integration_app`, `end_call`,
    `transfer_call`, `bridge_transfer`, `cancel_transfer`, `agent_swap`,
    `press_digit`, `send_sms`, `extract_dynamic_variable`, `adjust_voice_speed`,
    `book_appointment_cal`, and `check_availability_cal`. New values can be added.
    Absent on tool calls sent by a custom LLM, and on some older calls and chats.
    """


class PostSessionTranscriptWithToolCallToolCallResultUtterance(BaseModel):
    content: str
    """Result of the tool call, can be a string, a stringified json, etc."""

    role: Literal["tool_call_result"]
    """This is the result of a tool call."""

    tool_call_id: str
    """Tool call id, globally unique."""

    successful: Optional[bool] = None
    """Whether the tool call was successful."""


class PostSessionTranscriptWithToolCallNodeTransitionUtterance(BaseModel):
    former_node_id: str
    """Former node id"""

    former_node_name: str
    """Former node name"""

    new_node_id: str
    """New node id"""

    new_node_name: str
    """New node name"""

    role: Literal["node_transition"]
    """This is result of a node transition"""

    edge_id: Optional[str] = None
    """Id of the edge that this transition followed. Set only on normal transitions."""

    go_back_condition_id: Optional[str] = None
    """Id of the go-back condition that this transition met.

    Set only on global_go_back transitions.
    """

    transition_type: Optional[Literal["global", "global_go_back", "interrupt_go_back", "normal"]] = None
    """How this node was reached.

    "global" means a global node transition, "global_go_back" means returning from a
    global node, "interrupt_go_back" means going back due to user interruption, and
    "normal" means a regular edge transition.
    """


class PostSessionTranscriptWithToolCallDtmfUtterance(BaseModel):
    digit: str
    """The digit pressed by the user.

    Will be a single digit string like "1", "2", "3", "\\**", "#" etc.
    """

    role: Literal["dtmf"]
    """Digit pressed by the user from their phone keypad."""


class PostSessionTranscriptWithToolCallSMSUtteranceMultimedia(BaseModel):
    url: str
    """URL of the multimedia attachment."""

    summary: Optional[str] = None
    """Optional textual summary of the attachment."""


class PostSessionTranscriptWithToolCallSMSUtterance(BaseModel):
    content: str
    """Text content of the SMS message."""

    role: Literal["sms"]
    """
    SMS message received from the user during the call (for example while the agent
    is leaving a voicemail). Not part of the spoken conversation.
    """

    time_sec: float
    """Time the SMS was received, in seconds relative to the start of the call."""

    multimedia: Optional[List[PostSessionTranscriptWithToolCallSMSUtteranceMultimedia]] = None
    """Multimedia attachments (MMS).

    Display only; not relayed into the spoken conversation.
    """


class PostSessionTranscriptWithToolCallInjectedUtterance(BaseModel):
    content: str
    """The injected context text."""

    role: Literal["injected"]
    """External context injected into the conversation via the update-live-call API.

    Not spoken by either party.
    """

    time_sec: float
    """Time the context was injected, in seconds relative to the start of the call."""


PostSessionTranscriptWithToolCall: TypeAlias = Union[
    PostSessionTranscriptWithToolCallUtterance,
    PostSessionTranscriptWithToolCallToolCallInvocationUtterance,
    PostSessionTranscriptWithToolCallToolCallResultUtterance,
    PostSessionTranscriptWithToolCallNodeTransitionUtterance,
    PostSessionTranscriptWithToolCallDtmfUtterance,
    PostSessionTranscriptWithToolCallSMSUtterance,
    PostSessionTranscriptWithToolCallInjectedUtterance,
]


class PreSessionTranscriptWithToolCallUtteranceWord(BaseModel):
    end: Optional[float] = None
    """End time of the word in the call in second.

    This is relative audio time, not wall time.
    """

    start: Optional[float] = None
    """Start time of the word in the call in second.

    This is relative audio time, not wall time.
    """

    word: Optional[str] = None
    """Word transcript (with punctuation if applicable)."""


class PreSessionTranscriptWithToolCallUtteranceMetadataBackupModelUsed(BaseModel):
    """
    The first backup model used in the Retell-managed response associated with this utterance, including tool-only requests. Does not imply every word was generated by the backup model. Absent when no backup was used or for backchannels.
    """

    backup_model: str
    """Backup model configured for this request."""

    model: str
    """Actual selected model after routing and retries."""

    primary_model: str
    """Primary model configured for this request."""

    reason: Literal["primary_failed", "preference_expired", "first_usable"]
    """Why the backup won.

    primary_failed means primary attempts failed; preference_expired means backup
    was ready within the primary preference window; first_usable means backup became
    ready after that window and won the race.
    """

    selection_latency_ms: float
    """Elapsed milliseconds from race start to winner selection."""

    backup_ready_ms: Optional[float] = None
    """Elapsed milliseconds until backup produced usable output.

    Omitted when unavailable.
    """

    primary_ready_ms: Optional[float] = None
    """Elapsed milliseconds until primary produced usable output.

    Omitted if primary was not ready when the winner was selected.
    """


class PreSessionTranscriptWithToolCallUtteranceMetadata(BaseModel):
    backup_model_used: Optional[PreSessionTranscriptWithToolCallUtteranceMetadataBackupModelUsed] = None
    """
    The first backup model used in the Retell-managed response associated with this
    utterance, including tool-only requests. Does not imply every word was generated
    by the backup model. Absent when no backup was used or for backchannels.
    """

    interrupt_id: Optional[int] = None
    """Custom LLM agent interruption identifier, when available."""

    interrupted: Optional[bool] = None
    """Whether the user cut off this agent utterance before it finished playing.

    Only set for Retell LLM and conversation flow agents; absent when the agent was
    not interrupted.
    """

    is_backchannel: Optional[bool] = None
    """Whether the utterance is a backchannel acknowledgment."""

    response_id: Optional[int] = None
    """Call-scoped agent response identifier, when available."""


class PreSessionTranscriptWithToolCallUtterance(BaseModel):
    content: str
    """Transcript of the utterances."""

    role: Literal["agent", "user", "transfer_target"]
    """Documents whether this utterance is spoken by agent or user."""

    words: List[PreSessionTranscriptWithToolCallUtteranceWord]
    """Array of words in the utterance with the word timestamp.

    Useful for understanding what word was spoken at what time. Note that the word
    timestamp is not guaranteed to be accurate, it's more like an approximation.
    """

    metadata: Optional[PreSessionTranscriptWithToolCallUtteranceMetadata] = None


class PreSessionTranscriptWithToolCallToolCallInvocationUtteranceMetadataBackupModelUsed(BaseModel):
    """Backup model that generated this tool invocation."""

    backup_model: str
    """Backup model configured for this request."""

    model: str
    """Actual selected model after routing and retries."""

    primary_model: str
    """Primary model configured for this request."""

    reason: Literal["primary_failed", "preference_expired", "first_usable"]
    """Why the backup won.

    primary_failed means primary attempts failed; preference_expired means backup
    was ready within the primary preference window; first_usable means backup became
    ready after that window and won the race.
    """

    selection_latency_ms: float
    """Elapsed milliseconds from race start to winner selection."""

    backup_ready_ms: Optional[float] = None
    """Elapsed milliseconds until backup produced usable output.

    Omitted when unavailable.
    """

    primary_ready_ms: Optional[float] = None
    """Elapsed milliseconds until primary produced usable output.

    Omitted if primary was not ready when the winner was selected.
    """


class PreSessionTranscriptWithToolCallToolCallInvocationUtteranceMetadata(BaseModel):
    backup_model_used: Optional[PreSessionTranscriptWithToolCallToolCallInvocationUtteranceMetadataBackupModelUsed] = (
        None
    )
    """Backup model that generated this tool invocation."""


class PreSessionTranscriptWithToolCallToolCallInvocationUtterance(BaseModel):
    arguments: str
    """Arguments for this tool call, it's a stringified JSON object."""

    name: str
    """Name of the tool.

    This is the configured tool name, or the node name for a built-in conversation
    flow node, so it can contain spaces and non-ASCII characters. To identify the
    kind of tool, use `type`.
    """

    role: Literal["tool_call_invocation"]
    """This is a tool call invocation."""

    tool_call_id: str
    """Tool call id, globally unique."""

    metadata: Optional[PreSessionTranscriptWithToolCallToolCallInvocationUtteranceMetadata] = None

    thought_signature: Optional[str] = None
    """Optional thought signature from Google Gemini thinking models.

    This is used internally to maintain reasoning chain in multi-turn function
    calling.
    """

    type: Optional[str] = None
    """Kind of tool.

    Known values are `custom`, `code`, `mcp`, `integration_app`, `end_call`,
    `transfer_call`, `bridge_transfer`, `cancel_transfer`, `agent_swap`,
    `press_digit`, `send_sms`, `extract_dynamic_variable`, `adjust_voice_speed`,
    `book_appointment_cal`, and `check_availability_cal`. New values can be added.
    Absent on tool calls sent by a custom LLM, and on some older calls and chats.
    """


class PreSessionTranscriptWithToolCallToolCallResultUtterance(BaseModel):
    content: str
    """Result of the tool call, can be a string, a stringified json, etc."""

    role: Literal["tool_call_result"]
    """This is the result of a tool call."""

    tool_call_id: str
    """Tool call id, globally unique."""

    successful: Optional[bool] = None
    """Whether the tool call was successful."""


class PreSessionTranscriptWithToolCallNodeTransitionUtterance(BaseModel):
    former_node_id: str
    """Former node id"""

    former_node_name: str
    """Former node name"""

    new_node_id: str
    """New node id"""

    new_node_name: str
    """New node name"""

    role: Literal["node_transition"]
    """This is result of a node transition"""

    edge_id: Optional[str] = None
    """Id of the edge that this transition followed. Set only on normal transitions."""

    go_back_condition_id: Optional[str] = None
    """Id of the go-back condition that this transition met.

    Set only on global_go_back transitions.
    """

    transition_type: Optional[Literal["global", "global_go_back", "interrupt_go_back", "normal"]] = None
    """How this node was reached.

    "global" means a global node transition, "global_go_back" means returning from a
    global node, "interrupt_go_back" means going back due to user interruption, and
    "normal" means a regular edge transition.
    """


class PreSessionTranscriptWithToolCallDtmfUtterance(BaseModel):
    digit: str
    """The digit pressed by the user.

    Will be a single digit string like "1", "2", "3", "\\**", "#" etc.
    """

    role: Literal["dtmf"]
    """Digit pressed by the user from their phone keypad."""


class PreSessionTranscriptWithToolCallSMSUtteranceMultimedia(BaseModel):
    url: str
    """URL of the multimedia attachment."""

    summary: Optional[str] = None
    """Optional textual summary of the attachment."""


class PreSessionTranscriptWithToolCallSMSUtterance(BaseModel):
    content: str
    """Text content of the SMS message."""

    role: Literal["sms"]
    """
    SMS message received from the user during the call (for example while the agent
    is leaving a voicemail). Not part of the spoken conversation.
    """

    time_sec: float
    """Time the SMS was received, in seconds relative to the start of the call."""

    multimedia: Optional[List[PreSessionTranscriptWithToolCallSMSUtteranceMultimedia]] = None
    """Multimedia attachments (MMS).

    Display only; not relayed into the spoken conversation.
    """


class PreSessionTranscriptWithToolCallInjectedUtterance(BaseModel):
    content: str
    """The injected context text."""

    role: Literal["injected"]
    """External context injected into the conversation via the update-live-call API.

    Not spoken by either party.
    """

    time_sec: float
    """Time the context was injected, in seconds relative to the start of the call."""


PreSessionTranscriptWithToolCall: TypeAlias = Union[
    PreSessionTranscriptWithToolCallUtterance,
    PreSessionTranscriptWithToolCallToolCallInvocationUtterance,
    PreSessionTranscriptWithToolCallToolCallResultUtterance,
    PreSessionTranscriptWithToolCallNodeTransitionUtterance,
    PreSessionTranscriptWithToolCallDtmfUtterance,
    PreSessionTranscriptWithToolCallSMSUtterance,
    PreSessionTranscriptWithToolCallInjectedUtterance,
]


class ScrubbedPostSessionTranscriptWithToolCallUtteranceWord(BaseModel):
    end: Optional[float] = None
    """End time of the word in the call in second.

    This is relative audio time, not wall time.
    """

    start: Optional[float] = None
    """Start time of the word in the call in second.

    This is relative audio time, not wall time.
    """

    word: Optional[str] = None
    """Word transcript (with punctuation if applicable)."""


class ScrubbedPostSessionTranscriptWithToolCallUtteranceMetadataBackupModelUsed(BaseModel):
    """
    The first backup model used in the Retell-managed response associated with this utterance, including tool-only requests. Does not imply every word was generated by the backup model. Absent when no backup was used or for backchannels.
    """

    backup_model: str
    """Backup model configured for this request."""

    model: str
    """Actual selected model after routing and retries."""

    primary_model: str
    """Primary model configured for this request."""

    reason: Literal["primary_failed", "preference_expired", "first_usable"]
    """Why the backup won.

    primary_failed means primary attempts failed; preference_expired means backup
    was ready within the primary preference window; first_usable means backup became
    ready after that window and won the race.
    """

    selection_latency_ms: float
    """Elapsed milliseconds from race start to winner selection."""

    backup_ready_ms: Optional[float] = None
    """Elapsed milliseconds until backup produced usable output.

    Omitted when unavailable.
    """

    primary_ready_ms: Optional[float] = None
    """Elapsed milliseconds until primary produced usable output.

    Omitted if primary was not ready when the winner was selected.
    """


class ScrubbedPostSessionTranscriptWithToolCallUtteranceMetadata(BaseModel):
    backup_model_used: Optional[ScrubbedPostSessionTranscriptWithToolCallUtteranceMetadataBackupModelUsed] = None
    """
    The first backup model used in the Retell-managed response associated with this
    utterance, including tool-only requests. Does not imply every word was generated
    by the backup model. Absent when no backup was used or for backchannels.
    """

    interrupt_id: Optional[int] = None
    """Custom LLM agent interruption identifier, when available."""

    interrupted: Optional[bool] = None
    """Whether the user cut off this agent utterance before it finished playing.

    Only set for Retell LLM and conversation flow agents; absent when the agent was
    not interrupted.
    """

    is_backchannel: Optional[bool] = None
    """Whether the utterance is a backchannel acknowledgment."""

    response_id: Optional[int] = None
    """Call-scoped agent response identifier, when available."""


class ScrubbedPostSessionTranscriptWithToolCallUtterance(BaseModel):
    content: str
    """Transcript of the utterances."""

    role: Literal["agent", "user", "transfer_target"]
    """Documents whether this utterance is spoken by agent or user."""

    words: List[ScrubbedPostSessionTranscriptWithToolCallUtteranceWord]
    """Array of words in the utterance with the word timestamp.

    Useful for understanding what word was spoken at what time. Note that the word
    timestamp is not guaranteed to be accurate, it's more like an approximation.
    """

    metadata: Optional[ScrubbedPostSessionTranscriptWithToolCallUtteranceMetadata] = None


class ScrubbedPostSessionTranscriptWithToolCallToolCallInvocationUtteranceMetadataBackupModelUsed(BaseModel):
    """Backup model that generated this tool invocation."""

    backup_model: str
    """Backup model configured for this request."""

    model: str
    """Actual selected model after routing and retries."""

    primary_model: str
    """Primary model configured for this request."""

    reason: Literal["primary_failed", "preference_expired", "first_usable"]
    """Why the backup won.

    primary_failed means primary attempts failed; preference_expired means backup
    was ready within the primary preference window; first_usable means backup became
    ready after that window and won the race.
    """

    selection_latency_ms: float
    """Elapsed milliseconds from race start to winner selection."""

    backup_ready_ms: Optional[float] = None
    """Elapsed milliseconds until backup produced usable output.

    Omitted when unavailable.
    """

    primary_ready_ms: Optional[float] = None
    """Elapsed milliseconds until primary produced usable output.

    Omitted if primary was not ready when the winner was selected.
    """


class ScrubbedPostSessionTranscriptWithToolCallToolCallInvocationUtteranceMetadata(BaseModel):
    backup_model_used: Optional[
        ScrubbedPostSessionTranscriptWithToolCallToolCallInvocationUtteranceMetadataBackupModelUsed
    ] = None
    """Backup model that generated this tool invocation."""


class ScrubbedPostSessionTranscriptWithToolCallToolCallInvocationUtterance(BaseModel):
    arguments: str
    """Arguments for this tool call, it's a stringified JSON object."""

    name: str
    """Name of the tool.

    This is the configured tool name, or the node name for a built-in conversation
    flow node, so it can contain spaces and non-ASCII characters. To identify the
    kind of tool, use `type`.
    """

    role: Literal["tool_call_invocation"]
    """This is a tool call invocation."""

    tool_call_id: str
    """Tool call id, globally unique."""

    metadata: Optional[ScrubbedPostSessionTranscriptWithToolCallToolCallInvocationUtteranceMetadata] = None

    thought_signature: Optional[str] = None
    """Optional thought signature from Google Gemini thinking models.

    This is used internally to maintain reasoning chain in multi-turn function
    calling.
    """

    type: Optional[str] = None
    """Kind of tool.

    Known values are `custom`, `code`, `mcp`, `integration_app`, `end_call`,
    `transfer_call`, `bridge_transfer`, `cancel_transfer`, `agent_swap`,
    `press_digit`, `send_sms`, `extract_dynamic_variable`, `adjust_voice_speed`,
    `book_appointment_cal`, and `check_availability_cal`. New values can be added.
    Absent on tool calls sent by a custom LLM, and on some older calls and chats.
    """


class ScrubbedPostSessionTranscriptWithToolCallToolCallResultUtterance(BaseModel):
    content: str
    """Result of the tool call, can be a string, a stringified json, etc."""

    role: Literal["tool_call_result"]
    """This is the result of a tool call."""

    tool_call_id: str
    """Tool call id, globally unique."""

    successful: Optional[bool] = None
    """Whether the tool call was successful."""


class ScrubbedPostSessionTranscriptWithToolCallNodeTransitionUtterance(BaseModel):
    former_node_id: str
    """Former node id"""

    former_node_name: str
    """Former node name"""

    new_node_id: str
    """New node id"""

    new_node_name: str
    """New node name"""

    role: Literal["node_transition"]
    """This is result of a node transition"""

    edge_id: Optional[str] = None
    """Id of the edge that this transition followed. Set only on normal transitions."""

    go_back_condition_id: Optional[str] = None
    """Id of the go-back condition that this transition met.

    Set only on global_go_back transitions.
    """

    transition_type: Optional[Literal["global", "global_go_back", "interrupt_go_back", "normal"]] = None
    """How this node was reached.

    "global" means a global node transition, "global_go_back" means returning from a
    global node, "interrupt_go_back" means going back due to user interruption, and
    "normal" means a regular edge transition.
    """


class ScrubbedPostSessionTranscriptWithToolCallDtmfUtterance(BaseModel):
    digit: str
    """The digit pressed by the user.

    Will be a single digit string like "1", "2", "3", "\\**", "#" etc.
    """

    role: Literal["dtmf"]
    """Digit pressed by the user from their phone keypad."""


class ScrubbedPostSessionTranscriptWithToolCallSMSUtteranceMultimedia(BaseModel):
    url: str
    """URL of the multimedia attachment."""

    summary: Optional[str] = None
    """Optional textual summary of the attachment."""


class ScrubbedPostSessionTranscriptWithToolCallSMSUtterance(BaseModel):
    content: str
    """Text content of the SMS message."""

    role: Literal["sms"]
    """
    SMS message received from the user during the call (for example while the agent
    is leaving a voicemail). Not part of the spoken conversation.
    """

    time_sec: float
    """Time the SMS was received, in seconds relative to the start of the call."""

    multimedia: Optional[List[ScrubbedPostSessionTranscriptWithToolCallSMSUtteranceMultimedia]] = None
    """Multimedia attachments (MMS).

    Display only; not relayed into the spoken conversation.
    """


class ScrubbedPostSessionTranscriptWithToolCallInjectedUtterance(BaseModel):
    content: str
    """The injected context text."""

    role: Literal["injected"]
    """External context injected into the conversation via the update-live-call API.

    Not spoken by either party.
    """

    time_sec: float
    """Time the context was injected, in seconds relative to the start of the call."""


ScrubbedPostSessionTranscriptWithToolCall: TypeAlias = Union[
    ScrubbedPostSessionTranscriptWithToolCallUtterance,
    ScrubbedPostSessionTranscriptWithToolCallToolCallInvocationUtterance,
    ScrubbedPostSessionTranscriptWithToolCallToolCallResultUtterance,
    ScrubbedPostSessionTranscriptWithToolCallNodeTransitionUtterance,
    ScrubbedPostSessionTranscriptWithToolCallDtmfUtterance,
    ScrubbedPostSessionTranscriptWithToolCallSMSUtterance,
    ScrubbedPostSessionTranscriptWithToolCallInjectedUtterance,
]


class ScrubbedPreSessionTranscriptWithToolCallUtteranceWord(BaseModel):
    end: Optional[float] = None
    """End time of the word in the call in second.

    This is relative audio time, not wall time.
    """

    start: Optional[float] = None
    """Start time of the word in the call in second.

    This is relative audio time, not wall time.
    """

    word: Optional[str] = None
    """Word transcript (with punctuation if applicable)."""


class ScrubbedPreSessionTranscriptWithToolCallUtteranceMetadataBackupModelUsed(BaseModel):
    """
    The first backup model used in the Retell-managed response associated with this utterance, including tool-only requests. Does not imply every word was generated by the backup model. Absent when no backup was used or for backchannels.
    """

    backup_model: str
    """Backup model configured for this request."""

    model: str
    """Actual selected model after routing and retries."""

    primary_model: str
    """Primary model configured for this request."""

    reason: Literal["primary_failed", "preference_expired", "first_usable"]
    """Why the backup won.

    primary_failed means primary attempts failed; preference_expired means backup
    was ready within the primary preference window; first_usable means backup became
    ready after that window and won the race.
    """

    selection_latency_ms: float
    """Elapsed milliseconds from race start to winner selection."""

    backup_ready_ms: Optional[float] = None
    """Elapsed milliseconds until backup produced usable output.

    Omitted when unavailable.
    """

    primary_ready_ms: Optional[float] = None
    """Elapsed milliseconds until primary produced usable output.

    Omitted if primary was not ready when the winner was selected.
    """


class ScrubbedPreSessionTranscriptWithToolCallUtteranceMetadata(BaseModel):
    backup_model_used: Optional[ScrubbedPreSessionTranscriptWithToolCallUtteranceMetadataBackupModelUsed] = None
    """
    The first backup model used in the Retell-managed response associated with this
    utterance, including tool-only requests. Does not imply every word was generated
    by the backup model. Absent when no backup was used or for backchannels.
    """

    interrupt_id: Optional[int] = None
    """Custom LLM agent interruption identifier, when available."""

    interrupted: Optional[bool] = None
    """Whether the user cut off this agent utterance before it finished playing.

    Only set for Retell LLM and conversation flow agents; absent when the agent was
    not interrupted.
    """

    is_backchannel: Optional[bool] = None
    """Whether the utterance is a backchannel acknowledgment."""

    response_id: Optional[int] = None
    """Call-scoped agent response identifier, when available."""


class ScrubbedPreSessionTranscriptWithToolCallUtterance(BaseModel):
    content: str
    """Transcript of the utterances."""

    role: Literal["agent", "user", "transfer_target"]
    """Documents whether this utterance is spoken by agent or user."""

    words: List[ScrubbedPreSessionTranscriptWithToolCallUtteranceWord]
    """Array of words in the utterance with the word timestamp.

    Useful for understanding what word was spoken at what time. Note that the word
    timestamp is not guaranteed to be accurate, it's more like an approximation.
    """

    metadata: Optional[ScrubbedPreSessionTranscriptWithToolCallUtteranceMetadata] = None


class ScrubbedPreSessionTranscriptWithToolCallToolCallInvocationUtteranceMetadataBackupModelUsed(BaseModel):
    """Backup model that generated this tool invocation."""

    backup_model: str
    """Backup model configured for this request."""

    model: str
    """Actual selected model after routing and retries."""

    primary_model: str
    """Primary model configured for this request."""

    reason: Literal["primary_failed", "preference_expired", "first_usable"]
    """Why the backup won.

    primary_failed means primary attempts failed; preference_expired means backup
    was ready within the primary preference window; first_usable means backup became
    ready after that window and won the race.
    """

    selection_latency_ms: float
    """Elapsed milliseconds from race start to winner selection."""

    backup_ready_ms: Optional[float] = None
    """Elapsed milliseconds until backup produced usable output.

    Omitted when unavailable.
    """

    primary_ready_ms: Optional[float] = None
    """Elapsed milliseconds until primary produced usable output.

    Omitted if primary was not ready when the winner was selected.
    """


class ScrubbedPreSessionTranscriptWithToolCallToolCallInvocationUtteranceMetadata(BaseModel):
    backup_model_used: Optional[
        ScrubbedPreSessionTranscriptWithToolCallToolCallInvocationUtteranceMetadataBackupModelUsed
    ] = None
    """Backup model that generated this tool invocation."""


class ScrubbedPreSessionTranscriptWithToolCallToolCallInvocationUtterance(BaseModel):
    arguments: str
    """Arguments for this tool call, it's a stringified JSON object."""

    name: str
    """Name of the tool.

    This is the configured tool name, or the node name for a built-in conversation
    flow node, so it can contain spaces and non-ASCII characters. To identify the
    kind of tool, use `type`.
    """

    role: Literal["tool_call_invocation"]
    """This is a tool call invocation."""

    tool_call_id: str
    """Tool call id, globally unique."""

    metadata: Optional[ScrubbedPreSessionTranscriptWithToolCallToolCallInvocationUtteranceMetadata] = None

    thought_signature: Optional[str] = None
    """Optional thought signature from Google Gemini thinking models.

    This is used internally to maintain reasoning chain in multi-turn function
    calling.
    """

    type: Optional[str] = None
    """Kind of tool.

    Known values are `custom`, `code`, `mcp`, `integration_app`, `end_call`,
    `transfer_call`, `bridge_transfer`, `cancel_transfer`, `agent_swap`,
    `press_digit`, `send_sms`, `extract_dynamic_variable`, `adjust_voice_speed`,
    `book_appointment_cal`, and `check_availability_cal`. New values can be added.
    Absent on tool calls sent by a custom LLM, and on some older calls and chats.
    """


class ScrubbedPreSessionTranscriptWithToolCallToolCallResultUtterance(BaseModel):
    content: str
    """Result of the tool call, can be a string, a stringified json, etc."""

    role: Literal["tool_call_result"]
    """This is the result of a tool call."""

    tool_call_id: str
    """Tool call id, globally unique."""

    successful: Optional[bool] = None
    """Whether the tool call was successful."""


class ScrubbedPreSessionTranscriptWithToolCallNodeTransitionUtterance(BaseModel):
    former_node_id: str
    """Former node id"""

    former_node_name: str
    """Former node name"""

    new_node_id: str
    """New node id"""

    new_node_name: str
    """New node name"""

    role: Literal["node_transition"]
    """This is result of a node transition"""

    edge_id: Optional[str] = None
    """Id of the edge that this transition followed. Set only on normal transitions."""

    go_back_condition_id: Optional[str] = None
    """Id of the go-back condition that this transition met.

    Set only on global_go_back transitions.
    """

    transition_type: Optional[Literal["global", "global_go_back", "interrupt_go_back", "normal"]] = None
    """How this node was reached.

    "global" means a global node transition, "global_go_back" means returning from a
    global node, "interrupt_go_back" means going back due to user interruption, and
    "normal" means a regular edge transition.
    """


class ScrubbedPreSessionTranscriptWithToolCallDtmfUtterance(BaseModel):
    digit: str
    """The digit pressed by the user.

    Will be a single digit string like "1", "2", "3", "\\**", "#" etc.
    """

    role: Literal["dtmf"]
    """Digit pressed by the user from their phone keypad."""


class ScrubbedPreSessionTranscriptWithToolCallSMSUtteranceMultimedia(BaseModel):
    url: str
    """URL of the multimedia attachment."""

    summary: Optional[str] = None
    """Optional textual summary of the attachment."""


class ScrubbedPreSessionTranscriptWithToolCallSMSUtterance(BaseModel):
    content: str
    """Text content of the SMS message."""

    role: Literal["sms"]
    """
    SMS message received from the user during the call (for example while the agent
    is leaving a voicemail). Not part of the spoken conversation.
    """

    time_sec: float
    """Time the SMS was received, in seconds relative to the start of the call."""

    multimedia: Optional[List[ScrubbedPreSessionTranscriptWithToolCallSMSUtteranceMultimedia]] = None
    """Multimedia attachments (MMS).

    Display only; not relayed into the spoken conversation.
    """


class ScrubbedPreSessionTranscriptWithToolCallInjectedUtterance(BaseModel):
    content: str
    """The injected context text."""

    role: Literal["injected"]
    """External context injected into the conversation via the update-live-call API.

    Not spoken by either party.
    """

    time_sec: float
    """Time the context was injected, in seconds relative to the start of the call."""


ScrubbedPreSessionTranscriptWithToolCall: TypeAlias = Union[
    ScrubbedPreSessionTranscriptWithToolCallUtterance,
    ScrubbedPreSessionTranscriptWithToolCallToolCallInvocationUtterance,
    ScrubbedPreSessionTranscriptWithToolCallToolCallResultUtterance,
    ScrubbedPreSessionTranscriptWithToolCallNodeTransitionUtterance,
    ScrubbedPreSessionTranscriptWithToolCallDtmfUtterance,
    ScrubbedPreSessionTranscriptWithToolCallSMSUtterance,
    ScrubbedPreSessionTranscriptWithToolCallInjectedUtterance,
]


class ScrubbedTranscriptWithToolCallUtteranceWord(BaseModel):
    end: Optional[float] = None
    """End time of the word in the call in second.

    This is relative audio time, not wall time.
    """

    start: Optional[float] = None
    """Start time of the word in the call in second.

    This is relative audio time, not wall time.
    """

    word: Optional[str] = None
    """Word transcript (with punctuation if applicable)."""


class ScrubbedTranscriptWithToolCallUtteranceMetadataBackupModelUsed(BaseModel):
    """
    The first backup model used in the Retell-managed response associated with this utterance, including tool-only requests. Does not imply every word was generated by the backup model. Absent when no backup was used or for backchannels.
    """

    backup_model: str
    """Backup model configured for this request."""

    model: str
    """Actual selected model after routing and retries."""

    primary_model: str
    """Primary model configured for this request."""

    reason: Literal["primary_failed", "preference_expired", "first_usable"]
    """Why the backup won.

    primary_failed means primary attempts failed; preference_expired means backup
    was ready within the primary preference window; first_usable means backup became
    ready after that window and won the race.
    """

    selection_latency_ms: float
    """Elapsed milliseconds from race start to winner selection."""

    backup_ready_ms: Optional[float] = None
    """Elapsed milliseconds until backup produced usable output.

    Omitted when unavailable.
    """

    primary_ready_ms: Optional[float] = None
    """Elapsed milliseconds until primary produced usable output.

    Omitted if primary was not ready when the winner was selected.
    """


class ScrubbedTranscriptWithToolCallUtteranceMetadata(BaseModel):
    backup_model_used: Optional[ScrubbedTranscriptWithToolCallUtteranceMetadataBackupModelUsed] = None
    """
    The first backup model used in the Retell-managed response associated with this
    utterance, including tool-only requests. Does not imply every word was generated
    by the backup model. Absent when no backup was used or for backchannels.
    """

    interrupt_id: Optional[int] = None
    """Custom LLM agent interruption identifier, when available."""

    interrupted: Optional[bool] = None
    """Whether the user cut off this agent utterance before it finished playing.

    Only set for Retell LLM and conversation flow agents; absent when the agent was
    not interrupted.
    """

    is_backchannel: Optional[bool] = None
    """Whether the utterance is a backchannel acknowledgment."""

    response_id: Optional[int] = None
    """Call-scoped agent response identifier, when available."""


class ScrubbedTranscriptWithToolCallUtterance(BaseModel):
    content: str
    """Transcript of the utterances."""

    role: Literal["agent", "user", "transfer_target"]
    """Documents whether this utterance is spoken by agent or user."""

    words: List[ScrubbedTranscriptWithToolCallUtteranceWord]
    """Array of words in the utterance with the word timestamp.

    Useful for understanding what word was spoken at what time. Note that the word
    timestamp is not guaranteed to be accurate, it's more like an approximation.
    """

    metadata: Optional[ScrubbedTranscriptWithToolCallUtteranceMetadata] = None


class ScrubbedTranscriptWithToolCallToolCallInvocationUtteranceMetadataBackupModelUsed(BaseModel):
    """Backup model that generated this tool invocation."""

    backup_model: str
    """Backup model configured for this request."""

    model: str
    """Actual selected model after routing and retries."""

    primary_model: str
    """Primary model configured for this request."""

    reason: Literal["primary_failed", "preference_expired", "first_usable"]
    """Why the backup won.

    primary_failed means primary attempts failed; preference_expired means backup
    was ready within the primary preference window; first_usable means backup became
    ready after that window and won the race.
    """

    selection_latency_ms: float
    """Elapsed milliseconds from race start to winner selection."""

    backup_ready_ms: Optional[float] = None
    """Elapsed milliseconds until backup produced usable output.

    Omitted when unavailable.
    """

    primary_ready_ms: Optional[float] = None
    """Elapsed milliseconds until primary produced usable output.

    Omitted if primary was not ready when the winner was selected.
    """


class ScrubbedTranscriptWithToolCallToolCallInvocationUtteranceMetadata(BaseModel):
    backup_model_used: Optional[ScrubbedTranscriptWithToolCallToolCallInvocationUtteranceMetadataBackupModelUsed] = None
    """Backup model that generated this tool invocation."""


class ScrubbedTranscriptWithToolCallToolCallInvocationUtterance(BaseModel):
    arguments: str
    """Arguments for this tool call, it's a stringified JSON object."""

    name: str
    """Name of the tool.

    This is the configured tool name, or the node name for a built-in conversation
    flow node, so it can contain spaces and non-ASCII characters. To identify the
    kind of tool, use `type`.
    """

    role: Literal["tool_call_invocation"]
    """This is a tool call invocation."""

    tool_call_id: str
    """Tool call id, globally unique."""

    metadata: Optional[ScrubbedTranscriptWithToolCallToolCallInvocationUtteranceMetadata] = None

    thought_signature: Optional[str] = None
    """Optional thought signature from Google Gemini thinking models.

    This is used internally to maintain reasoning chain in multi-turn function
    calling.
    """

    type: Optional[str] = None
    """Kind of tool.

    Known values are `custom`, `code`, `mcp`, `integration_app`, `end_call`,
    `transfer_call`, `bridge_transfer`, `cancel_transfer`, `agent_swap`,
    `press_digit`, `send_sms`, `extract_dynamic_variable`, `adjust_voice_speed`,
    `book_appointment_cal`, and `check_availability_cal`. New values can be added.
    Absent on tool calls sent by a custom LLM, and on some older calls and chats.
    """


class ScrubbedTranscriptWithToolCallToolCallResultUtterance(BaseModel):
    content: str
    """Result of the tool call, can be a string, a stringified json, etc."""

    role: Literal["tool_call_result"]
    """This is the result of a tool call."""

    tool_call_id: str
    """Tool call id, globally unique."""

    successful: Optional[bool] = None
    """Whether the tool call was successful."""


class ScrubbedTranscriptWithToolCallNodeTransitionUtterance(BaseModel):
    former_node_id: str
    """Former node id"""

    former_node_name: str
    """Former node name"""

    new_node_id: str
    """New node id"""

    new_node_name: str
    """New node name"""

    role: Literal["node_transition"]
    """This is result of a node transition"""

    edge_id: Optional[str] = None
    """Id of the edge that this transition followed. Set only on normal transitions."""

    go_back_condition_id: Optional[str] = None
    """Id of the go-back condition that this transition met.

    Set only on global_go_back transitions.
    """

    transition_type: Optional[Literal["global", "global_go_back", "interrupt_go_back", "normal"]] = None
    """How this node was reached.

    "global" means a global node transition, "global_go_back" means returning from a
    global node, "interrupt_go_back" means going back due to user interruption, and
    "normal" means a regular edge transition.
    """


class ScrubbedTranscriptWithToolCallDtmfUtterance(BaseModel):
    digit: str
    """The digit pressed by the user.

    Will be a single digit string like "1", "2", "3", "\\**", "#" etc.
    """

    role: Literal["dtmf"]
    """Digit pressed by the user from their phone keypad."""


class ScrubbedTranscriptWithToolCallSMSUtteranceMultimedia(BaseModel):
    url: str
    """URL of the multimedia attachment."""

    summary: Optional[str] = None
    """Optional textual summary of the attachment."""


class ScrubbedTranscriptWithToolCallSMSUtterance(BaseModel):
    content: str
    """Text content of the SMS message."""

    role: Literal["sms"]
    """
    SMS message received from the user during the call (for example while the agent
    is leaving a voicemail). Not part of the spoken conversation.
    """

    time_sec: float
    """Time the SMS was received, in seconds relative to the start of the call."""

    multimedia: Optional[List[ScrubbedTranscriptWithToolCallSMSUtteranceMultimedia]] = None
    """Multimedia attachments (MMS).

    Display only; not relayed into the spoken conversation.
    """


class ScrubbedTranscriptWithToolCallInjectedUtterance(BaseModel):
    content: str
    """The injected context text."""

    role: Literal["injected"]
    """External context injected into the conversation via the update-live-call API.

    Not spoken by either party.
    """

    time_sec: float
    """Time the context was injected, in seconds relative to the start of the call."""


ScrubbedTranscriptWithToolCall: TypeAlias = Union[
    ScrubbedTranscriptWithToolCallUtterance,
    ScrubbedTranscriptWithToolCallToolCallInvocationUtterance,
    ScrubbedTranscriptWithToolCallToolCallResultUtterance,
    ScrubbedTranscriptWithToolCallNodeTransitionUtterance,
    ScrubbedTranscriptWithToolCallDtmfUtterance,
    ScrubbedTranscriptWithToolCallSMSUtterance,
    ScrubbedTranscriptWithToolCallInjectedUtterance,
]


class TelephonyIdentifier(BaseModel):
    """Telephony identifier of the call, populated when available.

    Tracking purposes only.
    """

    twilio_call_sid: Optional[str] = None
    """Twilio call sid."""


class TranscriptObjectWord(BaseModel):
    end: Optional[float] = None
    """End time of the word in the call in second.

    This is relative audio time, not wall time.
    """

    start: Optional[float] = None
    """Start time of the word in the call in second.

    This is relative audio time, not wall time.
    """

    word: Optional[str] = None
    """Word transcript (with punctuation if applicable)."""


class TranscriptObjectMetadataBackupModelUsed(BaseModel):
    """
    The first backup model used in the Retell-managed response associated with this utterance, including tool-only requests. Does not imply every word was generated by the backup model. Absent when no backup was used or for backchannels.
    """

    backup_model: str
    """Backup model configured for this request."""

    model: str
    """Actual selected model after routing and retries."""

    primary_model: str
    """Primary model configured for this request."""

    reason: Literal["primary_failed", "preference_expired", "first_usable"]
    """Why the backup won.

    primary_failed means primary attempts failed; preference_expired means backup
    was ready within the primary preference window; first_usable means backup became
    ready after that window and won the race.
    """

    selection_latency_ms: float
    """Elapsed milliseconds from race start to winner selection."""

    backup_ready_ms: Optional[float] = None
    """Elapsed milliseconds until backup produced usable output.

    Omitted when unavailable.
    """

    primary_ready_ms: Optional[float] = None
    """Elapsed milliseconds until primary produced usable output.

    Omitted if primary was not ready when the winner was selected.
    """


class TranscriptObjectMetadata(BaseModel):
    backup_model_used: Optional[TranscriptObjectMetadataBackupModelUsed] = None
    """
    The first backup model used in the Retell-managed response associated with this
    utterance, including tool-only requests. Does not imply every word was generated
    by the backup model. Absent when no backup was used or for backchannels.
    """

    interrupt_id: Optional[int] = None
    """Custom LLM agent interruption identifier, when available."""

    interrupted: Optional[bool] = None
    """Whether the user cut off this agent utterance before it finished playing.

    Only set for Retell LLM and conversation flow agents; absent when the agent was
    not interrupted.
    """

    is_backchannel: Optional[bool] = None
    """Whether the utterance is a backchannel acknowledgment."""

    response_id: Optional[int] = None
    """Call-scoped agent response identifier, when available."""


class TranscriptObject(BaseModel):
    content: str
    """Transcript of the utterances."""

    role: Literal["agent", "user", "transfer_target"]
    """Documents whether this utterance is spoken by agent or user."""

    words: List[TranscriptObjectWord]
    """Array of words in the utterance with the word timestamp.

    Useful for understanding what word was spoken at what time. Note that the word
    timestamp is not guaranteed to be accurate, it's more like an approximation.
    """

    metadata: Optional[TranscriptObjectMetadata] = None


class TranscriptWithToolCallUtteranceWord(BaseModel):
    end: Optional[float] = None
    """End time of the word in the call in second.

    This is relative audio time, not wall time.
    """

    start: Optional[float] = None
    """Start time of the word in the call in second.

    This is relative audio time, not wall time.
    """

    word: Optional[str] = None
    """Word transcript (with punctuation if applicable)."""


class TranscriptWithToolCallUtteranceMetadataBackupModelUsed(BaseModel):
    """
    The first backup model used in the Retell-managed response associated with this utterance, including tool-only requests. Does not imply every word was generated by the backup model. Absent when no backup was used or for backchannels.
    """

    backup_model: str
    """Backup model configured for this request."""

    model: str
    """Actual selected model after routing and retries."""

    primary_model: str
    """Primary model configured for this request."""

    reason: Literal["primary_failed", "preference_expired", "first_usable"]
    """Why the backup won.

    primary_failed means primary attempts failed; preference_expired means backup
    was ready within the primary preference window; first_usable means backup became
    ready after that window and won the race.
    """

    selection_latency_ms: float
    """Elapsed milliseconds from race start to winner selection."""

    backup_ready_ms: Optional[float] = None
    """Elapsed milliseconds until backup produced usable output.

    Omitted when unavailable.
    """

    primary_ready_ms: Optional[float] = None
    """Elapsed milliseconds until primary produced usable output.

    Omitted if primary was not ready when the winner was selected.
    """


class TranscriptWithToolCallUtteranceMetadata(BaseModel):
    backup_model_used: Optional[TranscriptWithToolCallUtteranceMetadataBackupModelUsed] = None
    """
    The first backup model used in the Retell-managed response associated with this
    utterance, including tool-only requests. Does not imply every word was generated
    by the backup model. Absent when no backup was used or for backchannels.
    """

    interrupt_id: Optional[int] = None
    """Custom LLM agent interruption identifier, when available."""

    interrupted: Optional[bool] = None
    """Whether the user cut off this agent utterance before it finished playing.

    Only set for Retell LLM and conversation flow agents; absent when the agent was
    not interrupted.
    """

    is_backchannel: Optional[bool] = None
    """Whether the utterance is a backchannel acknowledgment."""

    response_id: Optional[int] = None
    """Call-scoped agent response identifier, when available."""


class TranscriptWithToolCallUtterance(BaseModel):
    content: str
    """Transcript of the utterances."""

    role: Literal["agent", "user", "transfer_target"]
    """Documents whether this utterance is spoken by agent or user."""

    words: List[TranscriptWithToolCallUtteranceWord]
    """Array of words in the utterance with the word timestamp.

    Useful for understanding what word was spoken at what time. Note that the word
    timestamp is not guaranteed to be accurate, it's more like an approximation.
    """

    metadata: Optional[TranscriptWithToolCallUtteranceMetadata] = None


class TranscriptWithToolCallToolCallInvocationUtteranceMetadataBackupModelUsed(BaseModel):
    """Backup model that generated this tool invocation."""

    backup_model: str
    """Backup model configured for this request."""

    model: str
    """Actual selected model after routing and retries."""

    primary_model: str
    """Primary model configured for this request."""

    reason: Literal["primary_failed", "preference_expired", "first_usable"]
    """Why the backup won.

    primary_failed means primary attempts failed; preference_expired means backup
    was ready within the primary preference window; first_usable means backup became
    ready after that window and won the race.
    """

    selection_latency_ms: float
    """Elapsed milliseconds from race start to winner selection."""

    backup_ready_ms: Optional[float] = None
    """Elapsed milliseconds until backup produced usable output.

    Omitted when unavailable.
    """

    primary_ready_ms: Optional[float] = None
    """Elapsed milliseconds until primary produced usable output.

    Omitted if primary was not ready when the winner was selected.
    """


class TranscriptWithToolCallToolCallInvocationUtteranceMetadata(BaseModel):
    backup_model_used: Optional[TranscriptWithToolCallToolCallInvocationUtteranceMetadataBackupModelUsed] = None
    """Backup model that generated this tool invocation."""


class TranscriptWithToolCallToolCallInvocationUtterance(BaseModel):
    arguments: str
    """Arguments for this tool call, it's a stringified JSON object."""

    name: str
    """Name of the tool.

    This is the configured tool name, or the node name for a built-in conversation
    flow node, so it can contain spaces and non-ASCII characters. To identify the
    kind of tool, use `type`.
    """

    role: Literal["tool_call_invocation"]
    """This is a tool call invocation."""

    tool_call_id: str
    """Tool call id, globally unique."""

    metadata: Optional[TranscriptWithToolCallToolCallInvocationUtteranceMetadata] = None

    thought_signature: Optional[str] = None
    """Optional thought signature from Google Gemini thinking models.

    This is used internally to maintain reasoning chain in multi-turn function
    calling.
    """

    type: Optional[str] = None
    """Kind of tool.

    Known values are `custom`, `code`, `mcp`, `integration_app`, `end_call`,
    `transfer_call`, `bridge_transfer`, `cancel_transfer`, `agent_swap`,
    `press_digit`, `send_sms`, `extract_dynamic_variable`, `adjust_voice_speed`,
    `book_appointment_cal`, and `check_availability_cal`. New values can be added.
    Absent on tool calls sent by a custom LLM, and on some older calls and chats.
    """


class TranscriptWithToolCallToolCallResultUtterance(BaseModel):
    content: str
    """Result of the tool call, can be a string, a stringified json, etc."""

    role: Literal["tool_call_result"]
    """This is the result of a tool call."""

    tool_call_id: str
    """Tool call id, globally unique."""

    successful: Optional[bool] = None
    """Whether the tool call was successful."""


class TranscriptWithToolCallNodeTransitionUtterance(BaseModel):
    former_node_id: str
    """Former node id"""

    former_node_name: str
    """Former node name"""

    new_node_id: str
    """New node id"""

    new_node_name: str
    """New node name"""

    role: Literal["node_transition"]
    """This is result of a node transition"""

    edge_id: Optional[str] = None
    """Id of the edge that this transition followed. Set only on normal transitions."""

    go_back_condition_id: Optional[str] = None
    """Id of the go-back condition that this transition met.

    Set only on global_go_back transitions.
    """

    transition_type: Optional[Literal["global", "global_go_back", "interrupt_go_back", "normal"]] = None
    """How this node was reached.

    "global" means a global node transition, "global_go_back" means returning from a
    global node, "interrupt_go_back" means going back due to user interruption, and
    "normal" means a regular edge transition.
    """


class TranscriptWithToolCallDtmfUtterance(BaseModel):
    digit: str
    """The digit pressed by the user.

    Will be a single digit string like "1", "2", "3", "\\**", "#" etc.
    """

    role: Literal["dtmf"]
    """Digit pressed by the user from their phone keypad."""


class TranscriptWithToolCallSMSUtteranceMultimedia(BaseModel):
    url: str
    """URL of the multimedia attachment."""

    summary: Optional[str] = None
    """Optional textual summary of the attachment."""


class TranscriptWithToolCallSMSUtterance(BaseModel):
    content: str
    """Text content of the SMS message."""

    role: Literal["sms"]
    """
    SMS message received from the user during the call (for example while the agent
    is leaving a voicemail). Not part of the spoken conversation.
    """

    time_sec: float
    """Time the SMS was received, in seconds relative to the start of the call."""

    multimedia: Optional[List[TranscriptWithToolCallSMSUtteranceMultimedia]] = None
    """Multimedia attachments (MMS).

    Display only; not relayed into the spoken conversation.
    """


class TranscriptWithToolCallInjectedUtterance(BaseModel):
    content: str
    """The injected context text."""

    role: Literal["injected"]
    """External context injected into the conversation via the update-live-call API.

    Not spoken by either party.
    """

    time_sec: float
    """Time the context was injected, in seconds relative to the start of the call."""


TranscriptWithToolCall: TypeAlias = Union[
    TranscriptWithToolCallUtterance,
    TranscriptWithToolCallToolCallInvocationUtterance,
    TranscriptWithToolCallToolCallResultUtterance,
    TranscriptWithToolCallNodeTransitionUtterance,
    TranscriptWithToolCallDtmfUtterance,
    TranscriptWithToolCallSMSUtterance,
    TranscriptWithToolCallInjectedUtterance,
]


class PhoneCallResponse(BaseModel):
    agent_id: str
    """Corresponding agent id of this call."""

    agent_version: int
    """The version of the agent."""

    call_id: str
    """Unique id of the call.

    Used to identify the call in the LLM websocket and used to authenticate in the
    audio websocket.
    """

    call_status: Literal["registered", "not_connected", "ongoing", "ended", "error"]
    """Status of call.

    - `registered`: Call id issued, starting to make a call using this id.
    - `ongoing`: Call connected and ongoing.
    - `ended`: The underlying websocket has ended for the call. Either user or agent
      hung up, or call transferred.
    - `error`: Call encountered error.
    """

    call_type: Literal["phone_call"]
    """Type of the call. Used to distinguish between web call and phone call."""

    direction: Literal["inbound", "outbound"]
    """Direction of the phone call."""

    from_number: str
    """The caller number."""

    to_number: str
    """The callee number."""

    agent_name: Optional[str] = None
    """Name of the agent."""

    agent_tag: Optional[str] = None
    """
    Tag pointing at the agent version used for this call, captured at call creation
    time and frozen thereafter (unaffected by later tag reassignments). Populated
    whether the caller dispatched by tag, numeric version, "latest", or
    "latest_published" — when the caller specified a tag, that tag wins; otherwise
    the most-recently- assigned tag on the resolved version is used. Absent when no
    tag points at the resolved version (or for calls created before this field was
    introduced).
    """

    call_analysis: Optional[CallAnalysis] = None
    """
    Post call analysis that includes information such as sentiment, status, summary,
    and custom defined data to extract. Available after call ends. Subscribe to
    `call_analyzed` webhook event type to receive it once ready.
    """

    call_cost: Optional[CallCost] = None
    """Cost of the call, including all the products and their costs and discount.

    A parent's cost includes its sub-calls; a sub-call's cost is its own usage
    breakdown and must not be added to the parent again.
    """

    collected_dynamic_variables: Optional[Dict[str, str]] = None
    """Dynamic variables collected from the call. Only available after the call ends."""

    custom_sip_headers: Optional[Dict[str, str]] = None
    """Custom SIP headers to be added to the call."""

    data_storage_setting: Optional[Literal["everything", "everything_except_pii", "basic_attributes_only"]] = None
    """Data storage setting for this call's agent.

    "everything" stores all data, "everything_except_pii" excludes PII when
    possible, "basic_attributes_only" stores only metadata.
    """

    disconnection_reason: Optional[
        Literal[
            "user_hangup",
            "agent_hangup",
            "user_requested_dnc",
            "user_requested_callback",
            "call_transfer",
            "voicemail_reached",
            "ivr_reached",
            "inactivity",
            "max_duration_reached",
            "concurrency_limit_reached",
            "no_concurrency_fallback",
            "no_valid_payment",
            "credit_exhausted",
            "budget_reached",
            "scam_detected",
            "dial_busy",
            "dial_failed",
            "dial_no_answer",
            "invalid_destination",
            "telephony_provider_permission_denied",
            "telephony_provider_unavailable",
            "sip_routing_error",
            "marked_as_spam",
            "network_blocked",
            "user_declined",
            "error_llm_websocket_open",
            "error_llm_websocket_lost_connection",
            "error_llm_websocket_runtime",
            "error_llm_websocket_corrupt_payload",
            "error_no_audio_received",
            "error_asr",
            "error_retell",
            "error_unknown",
            "error_user_not_joined",
            "registered_call_timeout",
            "transfer_bridged",
            "transfer_cancelled",
            "manual_stopped",
            "call_take_over",
        ]
    ] = None
    """The reason for the disconnection of the call.

    Read detailed description about reasons listed here at
    [Disconnection Reason Doc](/reliability/debug-call-disconnect#understanding-disconnection-reasons).
    """

    duration_ms: Optional[int] = None
    """Duration of the call in milliseconds. Available after call ends."""

    end_timestamp: Optional[int] = None
    """End timestamp (milliseconds since epoch) of the call.

    Available after call ends.
    """

    knowledge_base_retrieved_contents_url: Optional[str] = None
    """URL to the knowledge base retrieved contents of the call.

    Available after call ends if the call utilizes knowledge base feature. It
    consists of the respond id and the retrieved contents related to that response.
    It's already rendered in call history tab of dashboard, and you can also
    manually download and check against the transcript to view the knowledge base
    retrieval results.
    """

    latency: Optional[Latency] = None
    """Latency tracking of the call, available after call ends.

    Not all fields here will be available, as it depends on the type of call and
    feature used.
    """

    llm_token_usage: Optional[LlmTokenUsage] = None
    """LLM token usage of the call, available after call ends.

    Not populated if using custom LLM, realtime API, or no LLM call is made.
    """

    metadata: Optional[object] = None
    """An arbitrary object for storage purpose only.

    You can put anything here like your internal customer id associated with the
    call. Not used for processing. You can later get this field from the call
    object.
    """

    opt_in_signed_url: Optional[bool] = None
    """Whether this agent opts in for signed URLs for public logs and recordings.

    When enabled, the generated URLs will include security signatures that restrict
    access and automatically expire after 24 hours.
    """

    post_session_transcript_with_tool_calls: Optional[List[PostSessionTranscriptWithToolCall]] = None
    """
    Tool call invocations and results of integration tools run after post-call
    analysis (post-session). Stored separately from the main transcript. Available
    after call ends if post-session integration tools ran.
    """

    pre_session_transcript_with_tool_calls: Optional[List[PreSessionTranscriptWithToolCall]] = None
    """
    Tool call invocations and results of integration tools run before the session
    started (pre-session). Stored separately from the main transcript. Available
    after call ends if pre-session integration tools ran.
    """

    public_log_url: Optional[str] = None
    """
    Public log of the call, containing details about all the requests and responses
    received in LLM WebSocket, latency tracking for each turntaking, helpful for
    debugging and tracing. Available after call ends.
    """

    recording_multi_channel_url: Optional[str] = None
    """Recording of the call, with each party's audio stored in a separate channel.

    Available after the call ends.
    """

    recording_url: Optional[str] = None
    """Recording of the call. Available after call ends."""

    retell_llm_dynamic_variables: Optional[Dict[str, str]] = None
    """
    Add optional dynamic variables in key value pairs of string that injects into
    your Response Engine prompt and tool description. Only applicable for Response
    Engine.
    """

    scrubbed_post_session_transcript_with_tool_calls: Optional[List[ScrubbedPostSessionTranscriptWithToolCall]] = None
    """Post-session integration tool call invocations and results, without PII.

    Available after call ends if post-session integration tools ran and PII
    scrubbing is enabled.
    """

    scrubbed_pre_session_transcript_with_tool_calls: Optional[List[ScrubbedPreSessionTranscriptWithToolCall]] = None
    """Pre-session integration tool call invocations and results, without PII.

    Available after call ends if pre-session integration tools ran and PII scrubbing
    is enabled.
    """

    scrubbed_recording_multi_channel_url: Optional[str] = None
    """
    Recording of the call without PII, with each party's audio stored in a separate
    channel. Available after the call ends.
    """

    scrubbed_recording_url: Optional[str] = None
    """Recording of the call without PII. Available after call ends."""

    scrubbed_transcript_with_tool_calls: Optional[List[ScrubbedTranscriptWithToolCall]] = None
    """Transcript of the call weaved with tool call invocation and results, without
    PII.

    It precisely captures when (at what utterance, which word) the tool was invoked
    and what was the result. Available after call ends.
    """

    start_timestamp: Optional[int] = None
    """Begin timestamp (milliseconds since epoch) of the call.

    Available after call starts.
    """

    telephony_identifier: Optional[TelephonyIdentifier] = None
    """Telephony identifier of the call, populated when available.

    Tracking purposes only.
    """

    transcript: Optional[str] = None
    """Transcription of the call. Available after call ends."""

    transcript_object: Optional[List[TranscriptObject]] = None
    """Transcript of the call in the format of a list of utterance, with timestamp.

    Available after call ends.
    """

    transcript_with_tool_calls: Optional[List[TranscriptWithToolCall]] = None
    """Transcript of the call weaved with tool call invocation and results.

    It precisely captures when (at what utterance, which word) the tool was invoked
    and what was the result. Available after call ends.
    """

    transfer_destination: Optional[str] = None
    """The destination number or identifier where the call was transferred to.

    Only populated when the disconnection reason was `call_transfer`. Can be a phone
    number or a SIP URI. SIP URIs are prefixed with "sip:" and may include a
    ";transport=..." portion (if transport is known) where the transport type can be
    "tls", "tcp" or "udp".
    """

    transfer_end_timestamp: Optional[int] = None
    """Transfer end timestamp (milliseconds since epoch) of the call.

    Available after transfer call ends.
    """
