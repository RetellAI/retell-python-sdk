# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable, Optional
from datetime import date
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = [
    "CampaignUpdateParams",
    "CampaignContactValidationConfig",
    "CampaignContactValidationConfigDnc",
    "CampaignContactValidationConfigLineType",
    "CampaignContactValidationConfigRnd",
    "ContactSource",
    "ContactSourceEnrollmentFilter",
    "ContactSourceEnrollmentFilterContactID",
    "ContactSourceEnrollmentFilterContactTagIDs",
    "ContactSourceEnrollmentFilterCustomField",
    "ContactSourceEnrollmentFilterCustomFieldStringFilter",
    "ContactSourceEnrollmentFilterCustomFieldNumberFilter",
    "ContactSourceEnrollmentFilterCustomFieldBooleanFilter",
    "ContactSourceEnrollmentFilterCustomFieldRangeFilter",
    "ContactSourceEnrollmentFilterCustomFieldEnumFilter",
    "ContactSourceEnrollmentFilterCustomFieldPresentFilter",
    "ContactSourceEnrollmentFilterDoNotCall",
    "ContactSourceEnrollmentFilterExternalID",
    "ContactSourceEnrollmentFilterExternalIDStringFilter",
    "ContactSourceEnrollmentFilterExternalIDPresentFilter",
    "ContactSourceEnrollmentFilterLastConversationTimestamp",
    "ContactSourceEnrollmentFilterLastConversationTimestampNumberFilter",
    "ContactSourceEnrollmentFilterLastConversationTimestampRangeFilter",
    "ContactSourceEnrollmentFilterPhoneNumber",
    "ContactSourceExclusionFilter",
    "ContactSourceExclusionFilterCampaign",
    "ContactSourceExclusionFilterCampaignConnected",
    "ContactSourceExclusionFilterCampaignContacted",
    "ContactSourceExclusionFilterContactID",
    "NumberConfig",
    "NumberConfigNumberAutoFillConfig",
    "NumberConfigNumberAutoFillConfigCa",
    "NumberConfigNumberAutoFillConfigUs",
    "NumberConfigNumberPool",
    "NumberConfigNumberPoolCoverage",
    "Sequence",
    "SequenceContactWindow",
    "SequenceContactWindowExcludeHolidayDates",
    "SequenceContactWindowExcludeHolidayDatesCampaignSequenceHolidayExclusion",
    "SequenceContactWindowRule",
    "SequenceGlobalOutcome",
    "SequenceGlobalOutcomeTransitionCondition",
    "SequenceGlobalOutcomeTransitionConditionCampaignSequencePromptCondition",
    "SequenceGlobalOutcomeTransitionConditionEquationCondition",
    "SequenceGlobalOutcomeTransitionConditionEquationConditionEquation",
    "SequenceGlobalOutcomeContactFieldMapping",
    "SequenceNodes",
    "SequenceNodesCampaignSequenceNode",
    "SequenceNodesCampaignSequenceNodeAttempt",
    "SequenceNodesCampaignSequenceNodeAttemptVoicemailOverride",
    "SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideAction",
    "SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionPrompt",
    "SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionStaticText",
    "SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionHangup",
    "SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionBridgeTransfer",
    "SequenceNodesCampaignSequenceNodeElseOutcome",
    "SequenceNodesCampaignSequenceNodeElseOutcomeTransitionCondition",
    "SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionCampaignSequencePromptCondition",
    "SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationCondition",
    "SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationConditionEquation",
    "SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionUnionMember2",
    "SequenceNodesCampaignSequenceNodeElseOutcomeContactFieldMapping",
    "SequenceNodesCampaignSequenceNodeOutcome",
    "SequenceNodesCampaignSequenceNodeOutcomeTransitionCondition",
    "SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionCampaignSequencePromptCondition",
    "SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationCondition",
    "SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationConditionEquation",
    "SequenceNodesCampaignSequenceNodeOutcomeContactFieldMapping",
    "SequenceNodesCampaignSequenceNodeInboundAgent",
    "SequenceNodesCampaignSequenceNodeOutboundAgent",
    "SequenceTimezoneSource",
    "SequenceTimezoneSourceType",
    "SequenceTimezoneSourceUnionMember1",
    "SequenceTimezoneSourceUnionMember2",
]


class CampaignUpdateParams(TypedDict, total=False):
    campaign_contact_validation_config: Optional[CampaignContactValidationConfig]

    contact_source: ContactSource
    """Which contacts the campaign enrolls."""

    draft_step: Literal["contacts", "validation", "setup", "sequence", "review"]
    """Creation-wizard page the draft is parked on.

    A bookmark only - the server does not enforce step ordering.
    """

    name: str

    number_config: NumberConfig
    """The numbers the campaign dials from, how it picks one, and how fast it dials.

    On update an omitted field is kept and null clears it.
    """

    sequence: Sequence
    """Sequence fields, all optional.

    Omitted fields stay unchanged, null clears an optional field.
    """


class CampaignContactValidationConfigDnc(TypedDict, total=False):
    """Do-not-call registry scrub scope."""

    federal: bool

    states: bool


class CampaignContactValidationConfigLineType(TypedDict, total=False):
    """Mobile is never filterable."""

    filter_landline: bool

    filter_voip: bool


class CampaignContactValidationConfigRnd(TypedDict, total=False):
    consent_age_days: Required[int]


class CampaignContactValidationConfig(TypedDict, total=False):
    additional_dedup: SequenceNotStr[str]
    """Extra contact fields to dedup on."""

    dnc: CampaignContactValidationConfigDnc
    """Do-not-call registry scrub scope."""

    internal_dnc: bool
    """Exclude contacts marked do not call in Retell Contacts."""

    line_type: CampaignContactValidationConfigLineType
    """Mobile is never filterable."""

    rnd: CampaignContactValidationConfigRnd

    tcpa: bool
    """Cross-check against TCPA litigation databases."""


class ContactSourceEnrollmentFilterContactID(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "sw", "ew", "co"]]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Required[Literal["string"]]

    value: Required[str]


class ContactSourceEnrollmentFilterContactTagIDs(TypedDict, total=False):
    """Match contacts that have any of the listed tag IDs."""

    op: Required[Literal["in"]]
    """in: value is one of the listed values"""

    type: Required[Literal["enum"]]

    value: Required[SequenceNotStr[str]]


class ContactSourceEnrollmentFilterCustomFieldStringFilter(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "sw", "ew", "co"]]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Required[Literal["string"]]

    value: Required[str]

    key: str
    """The field name to filter on."""


class ContactSourceEnrollmentFilterCustomFieldNumberFilter(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "gt", "ge", "lt", "le"]]
    """
    eq: equal, ne: not equal, gt: greater than, ge: greater than or equal, lt: less
    than, le: less than or equal
    """

    type: Required[Literal["number"]]

    value: Required[float]

    key: str
    """The field name to filter on."""


class ContactSourceEnrollmentFilterCustomFieldBooleanFilter(TypedDict, total=False):
    op: Required[Literal["eq"]]

    type: Required[Literal["boolean"]]

    value: Required[bool]

    key: str
    """The field name to filter on."""


class ContactSourceEnrollmentFilterCustomFieldRangeFilter(TypedDict, total=False):
    op: Required[Literal["bt"]]
    """bt: between"""

    type: Required[Literal["range"]]

    value: Required[Iterable[float]]
    """[lower_bound, upper_bound]"""

    key: str
    """The field name to filter on."""


class ContactSourceEnrollmentFilterCustomFieldEnumFilter(TypedDict, total=False):
    op: Required[Literal["in"]]
    """in: value is one of the listed values"""

    type: Required[Literal["enum"]]

    value: Required[SequenceNotStr[str]]

    key: str
    """The field name to filter on."""


class ContactSourceEnrollmentFilterCustomFieldPresentFilter(TypedDict, total=False):
    op: Required[Literal["pr", "np"]]
    """pr: present (has value), np: not present"""

    type: Required[Literal["present"]]

    key: str
    """The field name to filter on."""


ContactSourceEnrollmentFilterCustomField: TypeAlias = Union[
    ContactSourceEnrollmentFilterCustomFieldStringFilter,
    ContactSourceEnrollmentFilterCustomFieldNumberFilter,
    ContactSourceEnrollmentFilterCustomFieldBooleanFilter,
    ContactSourceEnrollmentFilterCustomFieldRangeFilter,
    ContactSourceEnrollmentFilterCustomFieldEnumFilter,
    ContactSourceEnrollmentFilterCustomFieldPresentFilter,
]


class ContactSourceEnrollmentFilterDoNotCall(TypedDict, total=False):
    op: Required[Literal["eq"]]

    type: Required[Literal["boolean"]]

    value: Required[bool]


class ContactSourceEnrollmentFilterExternalIDStringFilter(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "sw", "ew", "co"]]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Required[Literal["string"]]

    value: Required[str]


class ContactSourceEnrollmentFilterExternalIDPresentFilter(TypedDict, total=False):
    op: Required[Literal["pr", "np"]]
    """pr: present (has value), np: not present"""

    type: Required[Literal["present"]]


ContactSourceEnrollmentFilterExternalID: TypeAlias = Union[
    ContactSourceEnrollmentFilterExternalIDStringFilter, ContactSourceEnrollmentFilterExternalIDPresentFilter
]


class ContactSourceEnrollmentFilterLastConversationTimestampNumberFilter(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "gt", "ge", "lt", "le"]]
    """
    eq: equal, ne: not equal, gt: greater than, ge: greater than or equal, lt: less
    than, le: less than or equal
    """

    type: Required[Literal["number"]]

    value: Required[float]


class ContactSourceEnrollmentFilterLastConversationTimestampRangeFilter(TypedDict, total=False):
    op: Required[Literal["bt"]]
    """bt: between"""

    type: Required[Literal["range"]]

    value: Required[Iterable[float]]
    """[lower_bound, upper_bound]"""


ContactSourceEnrollmentFilterLastConversationTimestamp: TypeAlias = Union[
    ContactSourceEnrollmentFilterLastConversationTimestampNumberFilter,
    ContactSourceEnrollmentFilterLastConversationTimestampRangeFilter,
]


class ContactSourceEnrollmentFilterPhoneNumber(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "sw", "ew", "co"]]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Required[Literal["string"]]

    value: Required[str]


class ContactSourceEnrollmentFilter(TypedDict, total=False):
    """Contact filter, same shape as list-contacts filter_criteria.

    All keys optional and AND'd together.
    """

    contact_id: ContactSourceEnrollmentFilterContactID

    contact_tag_ids: ContactSourceEnrollmentFilterContactTagIDs
    """Match contacts that have any of the listed tag IDs."""

    custom_fields: Iterable[ContactSourceEnrollmentFilterCustomField]

    do_not_call: ContactSourceEnrollmentFilterDoNotCall

    external_id: ContactSourceEnrollmentFilterExternalID

    last_conversation_timestamp: ContactSourceEnrollmentFilterLastConversationTimestamp

    phone_number: ContactSourceEnrollmentFilterPhoneNumber


class ContactSourceExclusionFilterCampaignConnected(TypedDict, total=False):
    """
    Whether the number engaged with any step of the campaign on any channel: a person answered a call (voicemail excluded) or replied to a message.
    """

    op: Required[Literal["eq"]]

    type: Required[Literal["boolean"]]

    value: Required[bool]


class ContactSourceExclusionFilterCampaignContacted(TypedDict, total=False):
    """
    Whether any step of the campaign reached out to the number on any channel, answered or not.
    """

    op: Required[Literal["eq"]]

    type: Required[Literal["boolean"]]

    value: Required[bool]


class ContactSourceExclusionFilterCampaign(TypedDict, total=False):
    """
    Phone numbers enrolled in a campaign, optionally narrowed by whether the campaign contacted or connected with them. Conditions are connected with AND.
    """

    campaign_id: Required[str]

    connected: ContactSourceExclusionFilterCampaignConnected
    """
    Whether the number engaged with any step of the campaign on any channel: a
    person answered a call (voicemail excluded) or replied to a message.
    """

    contacted: ContactSourceExclusionFilterCampaignContacted
    """
    Whether any step of the campaign reached out to the number on any channel,
    answered or not.
    """


class ContactSourceExclusionFilterContactID(TypedDict, total=False):
    """Contacts de-selected from filter-driven enrollment, at most 1,000."""

    op: Required[Literal["in"]]
    """in: value is one of the listed values"""

    type: Required[Literal["enum"]]

    value: Required[object]


class ContactSourceExclusionFilter(TypedDict, total=False):
    """Contacts the campaign never enrolls, whatever enrollment_filter matches.

    Conditions are connected with OR.
    """

    campaign: Iterable[ContactSourceExclusionFilterCampaign]
    """Skip phone numbers matching any of these entries."""

    contact_id: ContactSourceExclusionFilterContactID
    """Contacts de-selected from filter-driven enrollment, at most 1,000."""


class ContactSource(TypedDict, total=False):
    """Which contacts the campaign enrolls."""

    enrollment_filter: Required[Optional[ContactSourceEnrollmentFilter]]
    """Contact filter, same shape as list-contacts filter_criteria.

    All keys optional and AND'd together.
    """

    type: Required[Literal["contact"]]

    exclusion_filter: ContactSourceExclusionFilter
    """Contacts the campaign never enrolls, whatever enrollment_filter matches.

    Conditions are connected with OR.
    """


class NumberConfigNumberAutoFillConfigCa(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=int,  # pyright: ignore[reportGeneralTypeIssues]
):
    """Counts keyed by area code, regular, or toll_free.

    Area codes are digit strings, so leading zeros are preserved. Omit a selection that buys no numbers.
    """

    regular: int
    """Regular numbers with no area-code preference."""

    toll_free: int
    """Toll-free numbers with no prefix preference."""


class NumberConfigNumberAutoFillConfigUs(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=int,  # pyright: ignore[reportGeneralTypeIssues]
):
    """Counts keyed by area code, regular, or toll_free.

    Area codes are digit strings, so leading zeros are preserved. Omit a selection that buys no numbers.
    """

    regular: int
    """Regular numbers with no area-code preference."""

    toll_free: int
    """Toll-free numbers with no prefix preference."""


class NumberConfigNumberAutoFillConfig(TypedDict, total=False):
    """
    Counts keyed by ISO 3166-1 alpha-2 country code, then by area code, regular, or toll_free. Only US and CA are supported. The counts total at most 3000 numbers.
    """

    ca: Annotated[NumberConfigNumberAutoFillConfigCa, PropertyInfo(alias="CA")]
    """Counts keyed by area code, regular, or toll_free.

    Area codes are digit strings, so leading zeros are preserved. Omit a selection
    that buys no numbers.
    """

    us: Annotated[NumberConfigNumberAutoFillConfigUs, PropertyInfo(alias="US")]
    """Counts keyed by area code, regular, or toll_free.

    Area codes are digit strings, so leading zeros are preserved. Omit a selection
    that buys no numbers.
    """


class NumberConfigNumberPoolCoverage(TypedDict, total=False):
    area_codes: Required[SequenceNotStr[str]]

    country: Required[str]


class NumberConfigNumberPool(TypedDict, total=False):
    coverage: Required[Iterable[NumberConfigNumberPoolCoverage]]
    """Countries and area codes this number serves."""

    others: bool
    """Whether this number also serves leads no coverage entry covers."""


class NumberConfig(TypedDict, total=False):
    """The numbers the campaign dials from, how it picks one, and how fast it dials.

    On update an omitted field is kept and null clears it.
    """

    max_concurrency: Optional[int]
    """Concurrent calls this campaign may hold.

    Absent means no per-campaign reservation and org limits apply.
    """

    max_cps_by_provider: Optional[Dict[str, float]]
    """Calls per second, keyed by telephony provider."""

    number_auto_fill_config: Optional[NumberConfigNumberAutoFillConfig]
    """
    Counts keyed by ISO 3166-1 alpha-2 country code, then by area code, regular, or
    toll_free. Only US and CA are supported. The counts total at most 3000 numbers.
    """

    number_pool: Optional[Dict[str, NumberConfigNumberPool]]
    """Source numbers to dial from, keyed by number.

    Every number must be owned by this organization. At most 3000 entries.
    """

    number_rotation_mode: Optional[Literal["round_robin", "local_presence"]]


class SequenceContactWindowExcludeHolidayDatesCampaignSequenceHolidayExclusion(TypedDict, total=False):
    dates: Required[Annotated[SequenceNotStr[Union[str, date]], PropertyInfo(format="iso8601")]]

    type: Required[Literal["static"]]


SequenceContactWindowExcludeHolidayDates: TypeAlias = Union[
    SequenceContactWindowExcludeHolidayDatesCampaignSequenceHolidayExclusion, Optional[object]
]


class SequenceContactWindowRule(TypedDict, total=False):
    """A window on one day of the week, from start to end in minutes after midnight.

    1440 is the end of the day, and start must be less than end.
    """

    day: Required[Literal["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]]
    """Day of week. Matches server-side DayOfWeek enum."""

    end: Required[int]

    start: Required[int]


class SequenceContactWindow(TypedDict, total=False):
    """When the sequence may reach a contact, in the contact's local time.

    In a sequence patch, omitted fields stay unchanged and null clears exclude_holiday_dates.
    """

    exclude_holiday_dates: SequenceContactWindowExcludeHolidayDates

    rules: Iterable[SequenceContactWindowRule]
    """Launch requires at least one rule."""


class SequenceGlobalOutcomeTransitionConditionCampaignSequencePromptCondition(TypedDict, total=False):
    prompt: Required[str]
    """Prompt condition text. Must be non-empty to launch."""

    type: Required[Literal["prompt"]]


class SequenceGlobalOutcomeTransitionConditionEquationConditionEquation(TypedDict, total=False):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class SequenceGlobalOutcomeTransitionConditionEquationCondition(TypedDict, total=False):
    equations: Required[Iterable[SequenceGlobalOutcomeTransitionConditionEquationConditionEquation]]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]


SequenceGlobalOutcomeTransitionCondition: TypeAlias = Union[
    SequenceGlobalOutcomeTransitionConditionCampaignSequencePromptCondition,
    SequenceGlobalOutcomeTransitionConditionEquationCondition,
]


class SequenceGlobalOutcomeContactFieldMapping(TypedDict, total=False):
    contact_field_name: Required[str]
    """Contact field to set.

    Any contact field except phone_number and contact_memory. do_not_call can only
    be set to true.
    """

    value: Required[Union[str, float, bool]]


class SequenceGlobalOutcome(TypedDict, total=False):
    destination_node_id: Required[str]
    """Target node id, or one of the exit sentinels "exit" / "successful-exit".

    A draft campaign may leave it empty or unresolved until launch.
    """

    name: Required[str]

    outcome_id: Required[str]

    transition_condition: Required[SequenceGlobalOutcomeTransitionCondition]

    contact_field_mapping: Iterable[SequenceGlobalOutcomeContactFieldMapping]

    delay_ms: float


class SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionPrompt(TypedDict, total=False):
    text: Required[str]
    """
    The prompt used to generate the text to be spoken when the call is detected to
    be in voicemail.
    """

    type: Required[Literal["prompt"]]


class SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionStaticText(TypedDict, total=False):
    text: Required[str]
    """The text to be spoken when the call is detected to be in voicemail."""

    type: Required[Literal["static_text"]]


class SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionHangup(TypedDict, total=False):
    type: Required[Literal["hangup"]]


class SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionBridgeTransfer(
    TypedDict, total=False
):
    type: Required[Literal["bridge_transfer"]]


SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideAction: TypeAlias = Union[
    SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionPrompt,
    SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionStaticText,
    SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionHangup,
    SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionBridgeTransfer,
]


class SequenceNodesCampaignSequenceNodeAttemptVoicemailOverride(TypedDict, total=False):
    """Voice-only; ignored on sms nodes."""

    action: Required[SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideAction]

    detection_prompt: Optional[str]


class SequenceNodesCampaignSequenceNodeAttempt(TypedDict, total=False):
    delay_ms: Required[float]

    voicemail_override: Optional[SequenceNodesCampaignSequenceNodeAttemptVoicemailOverride]
    """Voice-only; ignored on sms nodes."""


class SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionCampaignSequencePromptCondition(
    TypedDict, total=False
):
    prompt: Required[str]
    """Prompt condition text. Must be non-empty to launch."""

    type: Required[Literal["prompt"]]


class SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationConditionEquation(TypedDict, total=False):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationCondition(TypedDict, total=False):
    equations: Required[
        Iterable[SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationConditionEquation]
    ]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]

    prompt: Literal["Else"]


class SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionUnionMember2(TypedDict, total=False):
    prompt: Required[Literal["Else"]]

    type: Required[Literal["prompt"]]


SequenceNodesCampaignSequenceNodeElseOutcomeTransitionCondition: TypeAlias = Union[
    SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionCampaignSequencePromptCondition,
    SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationCondition,
    SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionUnionMember2,
]


class SequenceNodesCampaignSequenceNodeElseOutcomeContactFieldMapping(TypedDict, total=False):
    contact_field_name: Required[str]
    """Contact field to set.

    Any contact field except phone_number and contact_memory. do_not_call can only
    be set to true.
    """

    value: Required[Union[str, float, bool]]


class SequenceNodesCampaignSequenceNodeElseOutcome(TypedDict, total=False):
    destination_node_id: Required[str]
    """Target node id, or one of the exit sentinels "exit" / "successful-exit".

    A draft campaign may leave it empty or unresolved until launch.
    """

    name: Required[str]

    outcome_id: Required[str]

    transition_condition: Required[SequenceNodesCampaignSequenceNodeElseOutcomeTransitionCondition]

    contact_field_mapping: Iterable[SequenceNodesCampaignSequenceNodeElseOutcomeContactFieldMapping]

    delay_ms: float


class SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionCampaignSequencePromptCondition(
    TypedDict, total=False
):
    prompt: Required[str]
    """Prompt condition text. Must be non-empty to launch."""

    type: Required[Literal["prompt"]]


class SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationConditionEquation(TypedDict, total=False):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationCondition(TypedDict, total=False):
    equations: Required[Iterable[SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationConditionEquation]]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]


SequenceNodesCampaignSequenceNodeOutcomeTransitionCondition: TypeAlias = Union[
    SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionCampaignSequencePromptCondition,
    SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationCondition,
]


class SequenceNodesCampaignSequenceNodeOutcomeContactFieldMapping(TypedDict, total=False):
    contact_field_name: Required[str]
    """Contact field to set.

    Any contact field except phone_number and contact_memory. do_not_call can only
    be set to true.
    """

    value: Required[Union[str, float, bool]]


class SequenceNodesCampaignSequenceNodeOutcome(TypedDict, total=False):
    destination_node_id: Required[str]
    """Target node id, or one of the exit sentinels "exit" / "successful-exit".

    A draft campaign may leave it empty or unresolved until launch.
    """

    name: Required[str]

    outcome_id: Required[str]

    transition_condition: Required[SequenceNodesCampaignSequenceNodeOutcomeTransitionCondition]

    contact_field_mapping: Iterable[SequenceNodesCampaignSequenceNodeOutcomeContactFieldMapping]

    delay_ms: float


class SequenceNodesCampaignSequenceNodeInboundAgent(TypedDict, total=False):
    agent_id: Required[str]

    type: Required[Literal["const"]]

    version: Union[str, int]


class SequenceNodesCampaignSequenceNodeOutboundAgent(TypedDict, total=False):
    agent_id: Required[str]

    type: Required[Literal["const"]]

    version: Union[str, int]


class SequenceNodesCampaignSequenceNode(TypedDict, total=False):
    attempts: Required[Iterable[SequenceNodesCampaignSequenceNodeAttempt]]

    campaign_sequence_node_id: Required[str]

    else_outcome: Required[SequenceNodesCampaignSequenceNodeElseOutcome]

    name: Required[str]

    node_type: Required[Literal["phone_call", "sms"]]

    outcomes: Required[Iterable[SequenceNodesCampaignSequenceNodeOutcome]]

    inbound_agent: SequenceNodesCampaignSequenceNodeInboundAgent

    outbound_agent: SequenceNodesCampaignSequenceNodeOutboundAgent


SequenceNodes: TypeAlias = Union[SequenceNodesCampaignSequenceNode, Optional[object]]


class SequenceTimezoneSourceType(TypedDict, total=False):
    type: Required[Literal["auto_detect"]]


class SequenceTimezoneSourceUnionMember1(TypedDict, total=False):
    type: Required[Literal["dynamic_variable"]]

    variable_name: Required[str]


class SequenceTimezoneSourceUnionMember2(TypedDict, total=False):
    timezone: Required[str]

    type: Required[Literal["const"]]


SequenceTimezoneSource: TypeAlias = Union[
    SequenceTimezoneSourceType, SequenceTimezoneSourceUnionMember1, SequenceTimezoneSourceUnionMember2
]


class Sequence(TypedDict, total=False):
    """Sequence fields, all optional.

    Omitted fields stay unchanged, null clears an optional field.
    """

    contact_window: SequenceContactWindow
    """When the sequence may reach a contact, in the contact's local time.

    In a sequence patch, omitted fields stay unchanged and null clears
    exclude_holiday_dates.
    """

    enable_callback: bool

    enable_double_dial: bool

    fallback_timezone: str

    global_outcomes: Iterable[SequenceGlobalOutcome]

    nodes: Dict[str, SequenceNodes]
    """Nodes keyed by campaign_sequence_node_id.

    A complete node replaces or adds that node, null deletes it, and omitted nodes
    remain unchanged.
    """

    start_node_id: str

    timezone_source: SequenceTimezoneSource
