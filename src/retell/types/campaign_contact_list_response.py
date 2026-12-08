# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["CampaignContactListResponse", "Item"]


class Item(BaseModel):
    campaign_contact_id: str

    contact_id: str

    created_timestamp: float

    modified_timestamp: float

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


class CampaignContactListResponse(BaseModel):
    has_more: bool
    """Whether more results are available."""

    items: List[Item]

    total: float
    """Total count of the campaign's contacts matching the filter."""

    pagination_key: Optional[str] = None
    """Pagination key for the next page."""
