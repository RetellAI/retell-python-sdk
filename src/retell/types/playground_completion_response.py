# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from typing_extensions import Literal, TypeAlias

from .._models import BaseModel

__all__ = [
    "PlaygroundCompletionResponse",
    "Message",
    "MessageMessageBase",
    "MessageMessageBaseCustomerDefinedMetadata",
    "MessageMessageBaseMultimedia",
    "MessageToolCallInvocationMessageBase",
    "MessageToolCallResultMessageBase",
    "MessageUnionMember3",
    "MessageStateTransitionMessageBase",
    "MessageInjectedMessageBase",
    "MessageSMSMessageBase",
    "MessageSMSMessageBaseMultimedia",
]


class MessageMessageBaseCustomerDefinedMetadata(BaseModel):
    transfer_target_name: Optional[str] = None


class MessageMessageBaseMultimedia(BaseModel):
    url: str
    """URL of the multimedia attachment."""

    summary: Optional[str] = None
    """Optional textual summary of the attachment."""


class MessageMessageBase(BaseModel):
    content: str
    """Content of the message"""

    role: Literal["agent", "user", "transfer_target"]
    """Whether this message is sent by the AI agent, user, or human transfer target."""

    created_timestamp: Optional[int] = None
    """Create timestamp of the message"""

    customer_defined_metadata: Optional[MessageMessageBaseCustomerDefinedMetadata] = None

    message_id: Optional[str] = None
    """Unique id of the message"""

    multimedia: Optional[List[MessageMessageBaseMultimedia]] = None
    """Multimedia attachments received with this message (MMS).

    Display only; a textual summary of each attachment is already included in
    content. Response only — supplying it in a request has no effect and is silently
    ignored. Omitted from PII-scrubbed messages.
    """


class MessageToolCallInvocationMessageBase(BaseModel):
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

    created_timestamp: Optional[int] = None
    """Create timestamp of the message"""

    message_id: Optional[str] = None
    """Unique id of the message"""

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
    `kb_search`, `book_appointment_cal`, and `check_availability_cal`. New values
    can be added. Absent on tool calls sent by a custom LLM, and on some older calls
    and chats.
    """


class MessageToolCallResultMessageBase(BaseModel):
    content: str
    """Result of the tool call, can be a string, a stringified json, etc."""

    role: Literal["tool_call_result"]
    """This is the result of a tool call."""

    tool_call_id: str
    """Tool call id, globally unique."""

    created_timestamp: Optional[int] = None
    """Create timestamp of the message"""

    message_id: Optional[str] = None
    """Unique id of the message"""

    successful: Optional[bool] = None
    """Whether the tool call was successful."""


class MessageUnionMember3(BaseModel):
    created_timestamp: int
    """Create timestamp of the message"""

    message_id: str
    """Unique id of the message"""

    role: Literal["node_transition"]
    """This is a node transition."""

    edge_id: Optional[str] = None
    """Id of the edge that this transition followed. Set only on normal transitions."""

    former_node_id: Optional[str] = None
    """Former node id"""

    former_node_name: Optional[str] = None
    """Former node name"""

    go_back_condition_id: Optional[str] = None
    """Id of the go-back condition that this transition met.

    Set only on global_go_back transitions.
    """

    new_node_id: Optional[str] = None
    """New node id"""

    new_node_name: Optional[str] = None
    """New node name"""

    transition_type: Optional[Literal["global", "global_go_back", "interrupt_go_back", "normal"]] = None
    """How this node was reached.

    "global" means a global node transition, "global_go_back" means returning from a
    global node, "interrupt_go_back" means going back due to user interruption, and
    "normal" means a regular edge transition.
    """


class MessageStateTransitionMessageBase(BaseModel):
    role: Literal["state_transition"]
    """This is a state transition."""

    created_timestamp: Optional[int] = None
    """Create timestamp of the message"""

    former_state_name: Optional[str] = None
    """Former state name"""

    message_id: Optional[str] = None
    """Unique id of the message"""

    new_state_name: Optional[str] = None
    """New state name"""


class MessageInjectedMessageBase(BaseModel):
    content: str
    """The injected context text."""

    role: Literal["injected"]
    """External context injected into the conversation via the update-live-call API.

    Not spoken by either party.
    """

    created_timestamp: Optional[int] = None
    """Create timestamp of the message"""

    message_id: Optional[str] = None
    """Unique id of the message"""


class MessageSMSMessageBaseMultimedia(BaseModel):
    url: str
    """URL of the multimedia attachment."""

    summary: Optional[str] = None
    """Optional textual summary of the attachment."""


class MessageSMSMessageBase(BaseModel):
    content: str
    """Text content of the SMS message."""

    role: Literal["sms"]
    """SMS message exchanged during the call (for example received from the user).

    Woven into the transcript and shown to the agent, but not part of the spoken
    conversation.
    """

    created_timestamp: Optional[int] = None
    """Create timestamp of the message"""

    message_id: Optional[str] = None
    """Unique id of the message"""

    multimedia: Optional[List[MessageSMSMessageBaseMultimedia]] = None
    """Multimedia attachments (MMS).

    Display only; not relayed into the spoken conversation.
    """


Message: TypeAlias = Union[
    MessageMessageBase,
    MessageToolCallInvocationMessageBase,
    MessageToolCallResultMessageBase,
    MessageUnionMember3,
    MessageStateTransitionMessageBase,
    MessageInjectedMessageBase,
    MessageSMSMessageBase,
]


class PlaygroundCompletionResponse(BaseModel):
    messages: List[Message]
    """New messages generated by the agent.

    Same shape as chat completion response messages. Does not include the input
    messages.
    """

    call_ended: Optional[bool] = None
    """Whether the agent ended the conversation."""

    current_node_id: Optional[str] = None
    """Current node id (conversation-flow agents)."""

    current_state: Optional[str] = None
    """Current state name (retell-llm agents)."""

    dynamic_variables: Optional[Dict[str, str]] = None
    """Updated dynamic variables after this turn."""

    knowledge_base_retrieved_contents: Optional[List[str]] = None
    """Knowledge base chunks retrieved for this turn."""
