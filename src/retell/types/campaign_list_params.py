# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union, Iterable
from typing_extensions import Literal, Required, TypeAlias, TypedDict

__all__ = [
    "CampaignListParams",
    "FilterCriteria",
    "FilterCriteriaCreatedTimestamp",
    "FilterCriteriaCreatedTimestampNumberFilter",
    "FilterCriteriaCreatedTimestampRangeFilter",
    "FilterCriteriaStatus",
]


class CampaignListParams(TypedDict, total=False):
    filter_criteria: FilterCriteria
    """Filter criteria for campaigns.

    All conditions are implicitly connected with AND.
    """

    limit: int

    pagination_key: str
    """Cursor from a previous page's pagination_key. Omit for the first page."""

    search_query: str
    """Matches a substring of the campaign ID or name. Case-sensitive."""

    sort_order: Literal["ascending", "descending"]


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


class FilterCriteriaStatus(TypedDict, total=False):
    op: Required[Literal["in"]]
    """in: value is one of the listed values"""

    type: Required[Literal["enum"]]

    value: Required[List[Literal["draft", "launching", "scheduled", "running", "paused", "stopped", "completed"]]]


class FilterCriteria(TypedDict, total=False):
    """Filter criteria for campaigns.

    All conditions are implicitly connected with AND.
    """

    created_timestamp: FilterCriteriaCreatedTimestamp

    status: FilterCriteriaStatus
