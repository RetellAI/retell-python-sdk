# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict, List, Union, Optional
from typing_extensions import Literal, TypeAlias

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "CampaignListResponse",
    "Item",
    "ItemCampaignContactValidationConfig",
    "ItemCampaignContactValidationConfigDnc",
    "ItemCampaignContactValidationConfigLineType",
    "ItemCampaignContactValidationConfigRnd",
    "ItemContactSource",
    "ItemContactSourceEnrollmentFilter",
    "ItemContactSourceEnrollmentFilterContactID",
    "ItemContactSourceEnrollmentFilterContactTagIDs",
    "ItemContactSourceEnrollmentFilterCustomField",
    "ItemContactSourceEnrollmentFilterCustomFieldStringFilter",
    "ItemContactSourceEnrollmentFilterCustomFieldNumberFilter",
    "ItemContactSourceEnrollmentFilterCustomFieldBooleanFilter",
    "ItemContactSourceEnrollmentFilterCustomFieldRangeFilter",
    "ItemContactSourceEnrollmentFilterCustomFieldEnumFilter",
    "ItemContactSourceEnrollmentFilterCustomFieldPresentFilter",
    "ItemContactSourceEnrollmentFilterDoNotCall",
    "ItemContactSourceEnrollmentFilterExternalID",
    "ItemContactSourceEnrollmentFilterExternalIDStringFilter",
    "ItemContactSourceEnrollmentFilterExternalIDPresentFilter",
    "ItemContactSourceEnrollmentFilterLastConversationTimestamp",
    "ItemContactSourceEnrollmentFilterLastConversationTimestampNumberFilter",
    "ItemContactSourceEnrollmentFilterLastConversationTimestampRangeFilter",
    "ItemContactSourceEnrollmentFilterPhoneNumber",
    "ItemContactSourceExclusionFilter",
    "ItemContactSourceExclusionFilterCampaign",
    "ItemContactSourceExclusionFilterCampaignConnected",
    "ItemContactSourceExclusionFilterCampaignContacted",
    "ItemContactSourceExclusionFilterContactID",
    "ItemNumberConfig",
    "ItemNumberConfigNumberAutoFillConfig",
    "ItemNumberConfigNumberAutoFillConfigCa",
    "ItemNumberConfigNumberAutoFillConfigUs",
    "ItemNumberConfigNumberPool",
    "ItemNumberConfigNumberPoolCoverage",
]


class ItemCampaignContactValidationConfigDnc(BaseModel):
    """Do-not-call registry scrub scope."""

    federal: Optional[bool] = None

    states: Optional[bool] = None


class ItemCampaignContactValidationConfigLineType(BaseModel):
    """Mobile is never filterable."""

    filter_landline: Optional[bool] = None

    filter_voip: Optional[bool] = None


class ItemCampaignContactValidationConfigRnd(BaseModel):
    consent_age_days: int


class ItemCampaignContactValidationConfig(BaseModel):
    additional_dedup: Optional[List[str]] = None
    """Extra contact fields to dedup on."""

    dnc: Optional[ItemCampaignContactValidationConfigDnc] = None
    """Do-not-call registry scrub scope."""

    internal_dnc: Optional[bool] = None
    """Exclude contacts marked do not call in Retell Contacts."""

    line_type: Optional[ItemCampaignContactValidationConfigLineType] = None
    """Mobile is never filterable."""

    rnd: Optional[ItemCampaignContactValidationConfigRnd] = None

    tcpa: Optional[bool] = None
    """Cross-check against TCPA litigation databases."""


class ItemContactSourceEnrollmentFilterContactID(BaseModel):
    op: Literal["eq", "ne", "sw", "ew", "co"]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Literal["string"]

    value: str


class ItemContactSourceEnrollmentFilterContactTagIDs(BaseModel):
    """Match contacts that have any of the listed tag IDs."""

    op: Literal["in"]
    """in: value is one of the listed values"""

    type: Literal["enum"]

    value: List[str]


class ItemContactSourceEnrollmentFilterCustomFieldStringFilter(BaseModel):
    op: Literal["eq", "ne", "sw", "ew", "co"]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Literal["string"]

    value: str

    key: Optional[str] = None
    """The field name to filter on."""


class ItemContactSourceEnrollmentFilterCustomFieldNumberFilter(BaseModel):
    op: Literal["eq", "ne", "gt", "ge", "lt", "le"]
    """
    eq: equal, ne: not equal, gt: greater than, ge: greater than or equal, lt: less
    than, le: less than or equal
    """

    type: Literal["number"]

    value: float

    key: Optional[str] = None
    """The field name to filter on."""


class ItemContactSourceEnrollmentFilterCustomFieldBooleanFilter(BaseModel):
    op: Literal["eq"]

    type: Literal["boolean"]

    value: bool

    key: Optional[str] = None
    """The field name to filter on."""


class ItemContactSourceEnrollmentFilterCustomFieldRangeFilter(BaseModel):
    op: Literal["bt"]
    """bt: between"""

    type: Literal["range"]

    value: List[float]
    """[lower_bound, upper_bound]"""

    key: Optional[str] = None
    """The field name to filter on."""


class ItemContactSourceEnrollmentFilterCustomFieldEnumFilter(BaseModel):
    op: Literal["in"]
    """in: value is one of the listed values"""

    type: Literal["enum"]

    value: List[str]

    key: Optional[str] = None
    """The field name to filter on."""


class ItemContactSourceEnrollmentFilterCustomFieldPresentFilter(BaseModel):
    op: Literal["pr", "np"]
    """pr: present (has value), np: not present"""

    type: Literal["present"]

    key: Optional[str] = None
    """The field name to filter on."""


ItemContactSourceEnrollmentFilterCustomField: TypeAlias = Union[
    ItemContactSourceEnrollmentFilterCustomFieldStringFilter,
    ItemContactSourceEnrollmentFilterCustomFieldNumberFilter,
    ItemContactSourceEnrollmentFilterCustomFieldBooleanFilter,
    ItemContactSourceEnrollmentFilterCustomFieldRangeFilter,
    ItemContactSourceEnrollmentFilterCustomFieldEnumFilter,
    ItemContactSourceEnrollmentFilterCustomFieldPresentFilter,
]


class ItemContactSourceEnrollmentFilterDoNotCall(BaseModel):
    op: Literal["eq"]

    type: Literal["boolean"]

    value: bool


class ItemContactSourceEnrollmentFilterExternalIDStringFilter(BaseModel):
    op: Literal["eq", "ne", "sw", "ew", "co"]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Literal["string"]

    value: str


class ItemContactSourceEnrollmentFilterExternalIDPresentFilter(BaseModel):
    op: Literal["pr", "np"]
    """pr: present (has value), np: not present"""

    type: Literal["present"]


ItemContactSourceEnrollmentFilterExternalID: TypeAlias = Union[
    ItemContactSourceEnrollmentFilterExternalIDStringFilter, ItemContactSourceEnrollmentFilterExternalIDPresentFilter
]


class ItemContactSourceEnrollmentFilterLastConversationTimestampNumberFilter(BaseModel):
    op: Literal["eq", "ne", "gt", "ge", "lt", "le"]
    """
    eq: equal, ne: not equal, gt: greater than, ge: greater than or equal, lt: less
    than, le: less than or equal
    """

    type: Literal["number"]

    value: float


class ItemContactSourceEnrollmentFilterLastConversationTimestampRangeFilter(BaseModel):
    op: Literal["bt"]
    """bt: between"""

    type: Literal["range"]

    value: List[float]
    """[lower_bound, upper_bound]"""


ItemContactSourceEnrollmentFilterLastConversationTimestamp: TypeAlias = Union[
    ItemContactSourceEnrollmentFilterLastConversationTimestampNumberFilter,
    ItemContactSourceEnrollmentFilterLastConversationTimestampRangeFilter,
]


class ItemContactSourceEnrollmentFilterPhoneNumber(BaseModel):
    op: Literal["eq", "ne", "sw", "ew", "co"]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Literal["string"]

    value: str


class ItemContactSourceEnrollmentFilter(BaseModel):
    """Contact filter, same shape as list-contacts filter_criteria.

    All keys optional and AND'd together.
    """

    contact_id: Optional[ItemContactSourceEnrollmentFilterContactID] = None

    contact_tag_ids: Optional[ItemContactSourceEnrollmentFilterContactTagIDs] = None
    """Match contacts that have any of the listed tag IDs."""

    custom_fields: Optional[List[ItemContactSourceEnrollmentFilterCustomField]] = None

    do_not_call: Optional[ItemContactSourceEnrollmentFilterDoNotCall] = None

    external_id: Optional[ItemContactSourceEnrollmentFilterExternalID] = None

    last_conversation_timestamp: Optional[ItemContactSourceEnrollmentFilterLastConversationTimestamp] = None

    phone_number: Optional[ItemContactSourceEnrollmentFilterPhoneNumber] = None


class ItemContactSourceExclusionFilterCampaignConnected(BaseModel):
    """
    Whether the number engaged with any step of the campaign on any channel: a person answered a call (voicemail excluded) or replied to a message.
    """

    op: Literal["eq"]

    type: Literal["boolean"]

    value: bool


class ItemContactSourceExclusionFilterCampaignContacted(BaseModel):
    """
    Whether any step of the campaign reached out to the number on any channel, answered or not.
    """

    op: Literal["eq"]

    type: Literal["boolean"]

    value: bool


class ItemContactSourceExclusionFilterCampaign(BaseModel):
    """
    Phone numbers enrolled in a campaign, optionally narrowed by whether the campaign contacted or connected with them. Conditions are connected with AND.
    """

    campaign_id: str

    connected: Optional[ItemContactSourceExclusionFilterCampaignConnected] = None
    """
    Whether the number engaged with any step of the campaign on any channel: a
    person answered a call (voicemail excluded) or replied to a message.
    """

    contacted: Optional[ItemContactSourceExclusionFilterCampaignContacted] = None
    """
    Whether any step of the campaign reached out to the number on any channel,
    answered or not.
    """


class ItemContactSourceExclusionFilterContactID(BaseModel):
    """Contacts de-selected from filter-driven enrollment, at most 1,000."""

    op: Literal["in"]
    """in: value is one of the listed values"""

    type: Literal["enum"]

    value: object


class ItemContactSourceExclusionFilter(BaseModel):
    """Contacts the campaign never enrolls, whatever enrollment_filter matches.

    Conditions are connected with OR.
    """

    campaign: Optional[List[ItemContactSourceExclusionFilterCampaign]] = None
    """Skip phone numbers matching any of these entries."""

    contact_id: Optional[ItemContactSourceExclusionFilterContactID] = None
    """Contacts de-selected from filter-driven enrollment, at most 1,000."""


class ItemContactSource(BaseModel):
    """Which contacts the campaign enrolls."""

    enrollment_filter: Optional[ItemContactSourceEnrollmentFilter] = None
    """Contact filter, same shape as list-contacts filter_criteria.

    All keys optional and AND'd together.
    """

    type: Literal["contact"]

    exclusion_filter: Optional[ItemContactSourceExclusionFilter] = None
    """Contacts the campaign never enrolls, whatever enrollment_filter matches.

    Conditions are connected with OR.
    """


class ItemNumberConfigNumberAutoFillConfigCa(BaseModel):
    """Counts keyed by area code, regular, or toll_free.

    Area codes are digit strings, so leading zeros are preserved. Omit a selection that buys no numbers.
    """

    regular: Optional[int] = None
    """Regular numbers with no area-code preference."""

    toll_free: Optional[int] = None
    """Toll-free numbers with no prefix preference."""

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, int] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> int: ...
    else:
        __pydantic_extra__: Dict[str, int]


class ItemNumberConfigNumberAutoFillConfigUs(BaseModel):
    """Counts keyed by area code, regular, or toll_free.

    Area codes are digit strings, so leading zeros are preserved. Omit a selection that buys no numbers.
    """

    regular: Optional[int] = None
    """Regular numbers with no area-code preference."""

    toll_free: Optional[int] = None
    """Toll-free numbers with no prefix preference."""

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, int] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> int: ...
    else:
        __pydantic_extra__: Dict[str, int]


class ItemNumberConfigNumberAutoFillConfig(BaseModel):
    """
    Counts keyed by ISO 3166-1 alpha-2 country code, then by area code, regular, or toll_free. Only US and CA are supported. The counts total at most 3000 numbers.
    """

    ca: Optional[ItemNumberConfigNumberAutoFillConfigCa] = FieldInfo(alias="CA", default=None)
    """Counts keyed by area code, regular, or toll_free.

    Area codes are digit strings, so leading zeros are preserved. Omit a selection
    that buys no numbers.
    """

    us: Optional[ItemNumberConfigNumberAutoFillConfigUs] = FieldInfo(alias="US", default=None)
    """Counts keyed by area code, regular, or toll_free.

    Area codes are digit strings, so leading zeros are preserved. Omit a selection
    that buys no numbers.
    """


class ItemNumberConfigNumberPoolCoverage(BaseModel):
    area_codes: List[str]

    country: str


class ItemNumberConfigNumberPool(BaseModel):
    coverage: List[ItemNumberConfigNumberPoolCoverage]
    """Countries and area codes this number serves."""

    others: Optional[bool] = None
    """Whether this number also serves leads no coverage entry covers."""


class ItemNumberConfig(BaseModel):
    """The numbers the campaign dials from, how it picks one, and how fast it dials.

    On update an omitted field is kept and null clears it.
    """

    max_concurrency: Optional[int] = None
    """Concurrent calls this campaign may hold.

    Absent means no per-campaign reservation and org limits apply.
    """

    max_cps_by_provider: Optional[Dict[str, float]] = None
    """Calls per second, keyed by telephony provider."""

    number_auto_fill_config: Optional[ItemNumberConfigNumberAutoFillConfig] = None
    """
    Counts keyed by ISO 3166-1 alpha-2 country code, then by area code, regular, or
    toll_free. Only US and CA are supported. The counts total at most 3000 numbers.
    """

    number_pool: Optional[Dict[str, ItemNumberConfigNumberPool]] = None
    """Source numbers to dial from, keyed by number.

    Every number must be owned by this organization. At most 3000 entries.
    """

    number_rotation_mode: Optional[Literal["round_robin", "local_presence"]] = None


class Item(BaseModel):
    campaign_id: str
    """Unique id of the campaign."""

    campaign_type: Literal["one_time", "always_on"]

    created_timestamp: float

    name: str
    """Name of the campaign."""

    status: Literal["draft", "launching", "scheduled", "running", "paused", "stopped", "completed"]
    """
    launching lasts from launch until enrollment ends, when the campaign becomes
    running or scheduled. stopped and completed are terminal. Re-running a campaign
    means duplicating it.
    """

    user_modified_timestamp: float

    campaign_contact_validation_config: Optional[ItemCampaignContactValidationConfig] = None

    contact_source: Optional[ItemContactSource] = None
    """Which contacts the campaign enrolls."""

    draft_step: Optional[Literal["contacts", "validation", "setup", "sequence", "review"]] = None
    """Creation-wizard page the draft is parked on.

    Present only while status is draft, and only a bookmark - the server does not
    enforce step ordering.
    """

    number_config: Optional[ItemNumberConfig] = None
    """The numbers the campaign dials from, how it picks one, and how fast it dials.

    On update an omitted field is kept and null clears it.
    """

    scheduled_timestamp: Optional[float] = None
    """When the campaign is armed to start, as a Unix timestamp in milliseconds.

    Written once by launch, so it is absent while the campaign is a draft.
    """


class CampaignListResponse(BaseModel):
    has_more: bool
    """Whether more results are available."""

    items: List[Item]

    pagination_key: Optional[str] = None
    """Pagination key for the next page."""
