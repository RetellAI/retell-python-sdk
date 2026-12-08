# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union, Iterable
from typing_extensions import Literal, Required, TypeAlias, TypedDict

__all__ = [
    "CampaignContactListParams",
    "FilterCriteria",
    "FilterCriteriaCampaignContactID",
    "FilterCriteriaConnected",
    "FilterCriteriaContactID",
    "FilterCriteriaContacted",
    "FilterCriteriaCreatedTimestamp",
    "FilterCriteriaCreatedTimestampNumberFilter",
    "FilterCriteriaCreatedTimestampRangeFilter",
    "FilterCriteriaCurrentNodeID",
    "FilterCriteriaFailedReason",
    "FilterCriteriaPhoneNumber",
    "FilterCriteriaStage",
]


class CampaignContactListParams(TypedDict, total=False):
    filter_criteria: FilterCriteria
    """Filter criteria for campaign contacts.

    All conditions are implicitly connected with AND.
    """

    limit: int

    pagination_key: str
    """Cursor returned by a previous list response."""

    sort_order: Literal["asc", "desc"]


class FilterCriteriaCampaignContactID(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "sw", "ew", "co"]]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Required[Literal["string"]]

    value: Required[str]


class FilterCriteriaConnected(TypedDict, total=False):
    op: Required[Literal["eq"]]

    type: Required[Literal["boolean"]]

    value: Required[bool]


class FilterCriteriaContactID(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "sw", "ew", "co"]]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Required[Literal["string"]]

    value: Required[str]


class FilterCriteriaContacted(TypedDict, total=False):
    op: Required[Literal["eq"]]

    type: Required[Literal["boolean"]]

    value: Required[bool]


class FilterCriteriaCreatedTimestampNumberFilter(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "gt", "ge", "lt", "le"]]
    """
    eq: equal, ne: not equal, gt: greater than, ge: greater than or equal, lt: less
    than, le: less than or equal
    """

    type: Required[Literal["number"]]

    value: Required[float]


class FilterCriteriaCreatedTimestampRangeFilter(TypedDict, total=False):
    op: Required[Literal["bt"]]
    """bt: between"""

    type: Required[Literal["range"]]

    value: Required[Iterable[float]]
    """[lower_bound, upper_bound]"""


FilterCriteriaCreatedTimestamp: TypeAlias = Union[
    FilterCriteriaCreatedTimestampNumberFilter, FilterCriteriaCreatedTimestampRangeFilter
]


class FilterCriteriaCurrentNodeID(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "sw", "ew", "co"]]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Required[Literal["string"]]

    value: Required[str]


class FilterCriteriaFailedReason(TypedDict, total=False):
    op: Required[Literal["in"]]
    """in: value is one of the listed values"""

    type: Required[Literal["enum"]]

    value: Required[
        List[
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
        ]
    ]


class FilterCriteriaPhoneNumber(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "sw", "ew", "co"]]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Required[Literal["string"]]

    value: Required[str]


class FilterCriteriaStage(TypedDict, total=False):
    op: Required[Literal["in"]]
    """in: value is one of the listed values"""

    type: Required[Literal["enum"]]

    value: Required[
        List[
            Literal["pending_validation", "enrolled", "enroll_failed", "in_progress", "completed", "stopped", "failed"]
        ]
    ]


class FilterCriteria(TypedDict, total=False):
    """Filter criteria for campaign contacts.

    All conditions are implicitly connected with AND.
    """

    campaign_contact_id: FilterCriteriaCampaignContactID

    connected: FilterCriteriaConnected

    contact_id: FilterCriteriaContactID

    contacted: FilterCriteriaContacted

    created_timestamp: FilterCriteriaCreatedTimestamp

    current_node_id: FilterCriteriaCurrentNodeID

    failed_reason: FilterCriteriaFailedReason

    phone_number: FilterCriteriaPhoneNumber

    stage: FilterCriteriaStage
