# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from typing_extensions import Literal, Annotated, TypeAlias

from .._utils import PropertyInfo
from .._models import BaseModel

__all__ = [
    "CampaignContactGetResponse",
    "ConversationHistory",
    "ConversationHistoryCall",
    "ConversationHistoryChat",
    "NodeHistory",
]


class ConversationHistoryCall(BaseModel):
    call_id: str

    call_status: Literal["registered", "ongoing", "ended", "error", "not_connected"]

    node_id: str

    type: Literal["call"]

    attempt_index: Optional[int] = None
    """Absent on an inbound call, which is no attempt."""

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
    """The reason the call disconnected."""

    duration_ms: Optional[float] = None

    is_callback: Optional[bool] = None
    """Dialed at the time the lead asked to be called back."""

    is_double_dial: Optional[bool] = None

    outcome_id: Optional[str] = None
    """Outcome this call settled its node with.

    Absent when it produced none, such as an unanswered call.
    """

    start_timestamp: Optional[float] = None


class ConversationHistoryChat(BaseModel):
    attempt_index: int

    chat_id: str

    node_id: str

    start_timestamp: float

    type: Literal["chat"]

    chat_status: Optional[Literal["ongoing", "ended", "error"]] = None

    outcome_id: Optional[str] = None
    """Outcome this chat settled its node with.

    Absent when it produced none, such as a chat the lead never replied to.
    """


ConversationHistory: TypeAlias = Annotated[
    Union[ConversationHistoryCall, ConversationHistoryChat], PropertyInfo(discriminator="type")
]


class NodeHistory(BaseModel):
    node_id: str

    attempt_count: Optional[int] = None

    outcome_id: Optional[str] = None


class CampaignContactGetResponse(BaseModel):
    campaign_contact_id: str

    contact_id: str

    conversation_history: List[ConversationHistory]

    created_timestamp: float

    modified_timestamp: float

    node_history: List[NodeHistory]

    phone_number: str

    stage: Literal["pending_validation", "enrolled", "enroll_failed", "in_progress", "completed", "stopped", "failed"]

    connected: Optional[bool] = None
    """
    Whether the contact engaged with any step on any channel: a person answered a
    call (voicemail excluded) or replied to a message.
    """

    contacted: Optional[bool] = None
    """
    Whether any step of the campaign has reached out to this contact on any channel,
    answered or not.
    """

    current_node_id: Optional[str] = None

    failed_reason: Optional[
        Literal[
            "duplicated",
            "do_not_call",
            "federal_dnc",
            "area_code_not_subscribed",
            "state_dnc",
            "tcpa_litigator",
            "landline",
            "voip",
            "reassigned_number",
            "validation_timeout",
            "invalid_destination",
            "destination_not_allowed",
            "restricted_destination",
            "invalid_agent_type",
            "agent_audit_failed",
            "no_number_available",
            "agent_not_found",
        ]
    ] = None
    """Why the contact failed, present when stage is enroll_failed or failed.

    New values may be added; treat an unknown value as a generic failure.
    """

    next_attempt_timestamp: Optional[float] = None
    """When the next call or message is due, as a Unix timestamp in milliseconds.

    Present only while the contact is enrolled and waiting for that attempt; absent
    once the attempt is picked up and on every terminal stage.
    """
