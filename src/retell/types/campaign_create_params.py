# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable, Optional
from datetime import date
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = [
    "CampaignCreateParams",
    "Variant0",
    "Variant0CampaignContactValidationConfig",
    "Variant0CampaignContactValidationConfigDnc",
    "Variant0CampaignContactValidationConfigLineType",
    "Variant0CampaignContactValidationConfigRnd",
    "Variant0ContactSource",
    "Variant0ContactSourceEnrollmentFilter",
    "Variant0ContactSourceEnrollmentFilterContactID",
    "Variant0ContactSourceEnrollmentFilterContactTagIDs",
    "Variant0ContactSourceEnrollmentFilterCustomField",
    "Variant0ContactSourceEnrollmentFilterCustomFieldStringFilter",
    "Variant0ContactSourceEnrollmentFilterCustomFieldNumberFilter",
    "Variant0ContactSourceEnrollmentFilterCustomFieldBooleanFilter",
    "Variant0ContactSourceEnrollmentFilterCustomFieldRangeFilter",
    "Variant0ContactSourceEnrollmentFilterCustomFieldEnumFilter",
    "Variant0ContactSourceEnrollmentFilterCustomFieldPresentFilter",
    "Variant0ContactSourceEnrollmentFilterDoNotCall",
    "Variant0ContactSourceEnrollmentFilterExternalID",
    "Variant0ContactSourceEnrollmentFilterExternalIDStringFilter",
    "Variant0ContactSourceEnrollmentFilterExternalIDPresentFilter",
    "Variant0ContactSourceEnrollmentFilterLastConversationTimestamp",
    "Variant0ContactSourceEnrollmentFilterLastConversationTimestampNumberFilter",
    "Variant0ContactSourceEnrollmentFilterLastConversationTimestampRangeFilter",
    "Variant0ContactSourceEnrollmentFilterPhoneNumber",
    "Variant0ContactSourceExclusionFilter",
    "Variant0ContactSourceExclusionFilterCampaign",
    "Variant0ContactSourceExclusionFilterCampaignConnected",
    "Variant0ContactSourceExclusionFilterCampaignContacted",
    "Variant0ContactSourceExclusionFilterContactID",
    "Variant0NumberConfig",
    "Variant0NumberConfigNumberAutoFillConfig",
    "Variant0NumberConfigNumberAutoFillConfigCa",
    "Variant0NumberConfigNumberAutoFillConfigUs",
    "Variant0NumberConfigNumberPool",
    "Variant0NumberConfigNumberPoolCoverage",
    "Variant0Sequence",
    "Variant0SequenceContactWindow",
    "Variant0SequenceContactWindowExcludeHolidayDates",
    "Variant0SequenceContactWindowExcludeHolidayDatesCampaignSequenceHolidayExclusion",
    "Variant0SequenceContactWindowRule",
    "Variant0SequenceGlobalOutcome",
    "Variant0SequenceGlobalOutcomeTransitionCondition",
    "Variant0SequenceGlobalOutcomeTransitionConditionCampaignSequencePromptCondition",
    "Variant0SequenceGlobalOutcomeTransitionConditionEquationCondition",
    "Variant0SequenceGlobalOutcomeTransitionConditionEquationConditionEquation",
    "Variant0SequenceGlobalOutcomeContactFieldMapping",
    "Variant0SequenceNodes",
    "Variant0SequenceNodesCampaignSequenceNode",
    "Variant0SequenceNodesCampaignSequenceNodeAttempt",
    "Variant0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverride",
    "Variant0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideAction",
    "Variant0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionPrompt",
    "Variant0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionStaticText",
    "Variant0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionHangup",
    "Variant0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionBridgeTransfer",
    "Variant0SequenceNodesCampaignSequenceNodeElseOutcome",
    "Variant0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionCondition",
    "Variant0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionCampaignSequencePromptCondition",
    "Variant0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationCondition",
    "Variant0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationConditionEquation",
    "Variant0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionUnionMember2",
    "Variant0SequenceNodesCampaignSequenceNodeElseOutcomeContactFieldMapping",
    "Variant0SequenceNodesCampaignSequenceNodeOutcome",
    "Variant0SequenceNodesCampaignSequenceNodeOutcomeTransitionCondition",
    "Variant0SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionCampaignSequencePromptCondition",
    "Variant0SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationCondition",
    "Variant0SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationConditionEquation",
    "Variant0SequenceNodesCampaignSequenceNodeOutcomeContactFieldMapping",
    "Variant0SequenceNodesCampaignSequenceNodeInboundAgent",
    "Variant0SequenceNodesCampaignSequenceNodeOutboundAgent",
    "Variant0SequenceTimezoneSource",
    "Variant0SequenceTimezoneSourceType",
    "Variant0SequenceTimezoneSourceUnionMember1",
    "Variant0SequenceTimezoneSourceUnionMember2",
    "Variant1",
    "Variant1CampaignContactValidationConfig",
    "Variant1CampaignContactValidationConfigDnc",
    "Variant1CampaignContactValidationConfigLineType",
    "Variant1CampaignContactValidationConfigRnd",
    "Variant1ContactSource",
    "Variant1ContactSourceEnrollmentFilter",
    "Variant1ContactSourceEnrollmentFilterContactID",
    "Variant1ContactSourceEnrollmentFilterContactTagIDs",
    "Variant1ContactSourceEnrollmentFilterCustomField",
    "Variant1ContactSourceEnrollmentFilterCustomFieldStringFilter",
    "Variant1ContactSourceEnrollmentFilterCustomFieldNumberFilter",
    "Variant1ContactSourceEnrollmentFilterCustomFieldBooleanFilter",
    "Variant1ContactSourceEnrollmentFilterCustomFieldRangeFilter",
    "Variant1ContactSourceEnrollmentFilterCustomFieldEnumFilter",
    "Variant1ContactSourceEnrollmentFilterCustomFieldPresentFilter",
    "Variant1ContactSourceEnrollmentFilterDoNotCall",
    "Variant1ContactSourceEnrollmentFilterExternalID",
    "Variant1ContactSourceEnrollmentFilterExternalIDStringFilter",
    "Variant1ContactSourceEnrollmentFilterExternalIDPresentFilter",
    "Variant1ContactSourceEnrollmentFilterLastConversationTimestamp",
    "Variant1ContactSourceEnrollmentFilterLastConversationTimestampNumberFilter",
    "Variant1ContactSourceEnrollmentFilterLastConversationTimestampRangeFilter",
    "Variant1ContactSourceEnrollmentFilterPhoneNumber",
    "Variant1ContactSourceExclusionFilter",
    "Variant1ContactSourceExclusionFilterCampaign",
    "Variant1ContactSourceExclusionFilterCampaignConnected",
    "Variant1ContactSourceExclusionFilterCampaignContacted",
    "Variant1ContactSourceExclusionFilterContactID",
    "Variant1NumberConfig",
    "Variant1NumberConfigNumberAutoFillConfig",
    "Variant1NumberConfigNumberAutoFillConfigCa",
    "Variant1NumberConfigNumberAutoFillConfigUs",
    "Variant1NumberConfigNumberPool",
    "Variant1NumberConfigNumberPoolCoverage",
    "Variant1Sequence",
    "Variant1SequenceContactWindow",
    "Variant1SequenceContactWindowExcludeHolidayDates",
    "Variant1SequenceContactWindowExcludeHolidayDatesCampaignSequenceHolidayExclusion",
    "Variant1SequenceContactWindowRule",
    "Variant1SequenceGlobalOutcome",
    "Variant1SequenceGlobalOutcomeTransitionCondition",
    "Variant1SequenceGlobalOutcomeTransitionConditionCampaignSequencePromptCondition",
    "Variant1SequenceGlobalOutcomeTransitionConditionEquationCondition",
    "Variant1SequenceGlobalOutcomeTransitionConditionEquationConditionEquation",
    "Variant1SequenceGlobalOutcomeContactFieldMapping",
    "Variant1SequenceNodes",
    "Variant1SequenceNodesCampaignSequenceNode",
    "Variant1SequenceNodesCampaignSequenceNodeAttempt",
    "Variant1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverride",
    "Variant1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideAction",
    "Variant1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionPrompt",
    "Variant1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionStaticText",
    "Variant1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionHangup",
    "Variant1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionBridgeTransfer",
    "Variant1SequenceNodesCampaignSequenceNodeElseOutcome",
    "Variant1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionCondition",
    "Variant1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionCampaignSequencePromptCondition",
    "Variant1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationCondition",
    "Variant1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationConditionEquation",
    "Variant1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionUnionMember2",
    "Variant1SequenceNodesCampaignSequenceNodeElseOutcomeContactFieldMapping",
    "Variant1SequenceNodesCampaignSequenceNodeOutcome",
    "Variant1SequenceNodesCampaignSequenceNodeOutcomeTransitionCondition",
    "Variant1SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionCampaignSequencePromptCondition",
    "Variant1SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationCondition",
    "Variant1SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationConditionEquation",
    "Variant1SequenceNodesCampaignSequenceNodeOutcomeContactFieldMapping",
    "Variant1SequenceNodesCampaignSequenceNodeInboundAgent",
    "Variant1SequenceNodesCampaignSequenceNodeOutboundAgent",
    "Variant1SequenceTimezoneSource",
    "Variant1SequenceTimezoneSourceType",
    "Variant1SequenceTimezoneSourceUnionMember1",
    "Variant1SequenceTimezoneSourceUnionMember2",
    "Variant2",
    "Variant2CampaignContactValidationConfig",
    "Variant2CampaignContactValidationConfigDnc",
    "Variant2CampaignContactValidationConfigLineType",
    "Variant2CampaignContactValidationConfigRnd",
    "Variant2ContactSource",
    "Variant2ContactSourceEnrollmentFilter",
    "Variant2ContactSourceEnrollmentFilterContactID",
    "Variant2ContactSourceEnrollmentFilterContactTagIDs",
    "Variant2ContactSourceEnrollmentFilterCustomField",
    "Variant2ContactSourceEnrollmentFilterCustomFieldStringFilter",
    "Variant2ContactSourceEnrollmentFilterCustomFieldNumberFilter",
    "Variant2ContactSourceEnrollmentFilterCustomFieldBooleanFilter",
    "Variant2ContactSourceEnrollmentFilterCustomFieldRangeFilter",
    "Variant2ContactSourceEnrollmentFilterCustomFieldEnumFilter",
    "Variant2ContactSourceEnrollmentFilterCustomFieldPresentFilter",
    "Variant2ContactSourceEnrollmentFilterDoNotCall",
    "Variant2ContactSourceEnrollmentFilterExternalID",
    "Variant2ContactSourceEnrollmentFilterExternalIDStringFilter",
    "Variant2ContactSourceEnrollmentFilterExternalIDPresentFilter",
    "Variant2ContactSourceEnrollmentFilterLastConversationTimestamp",
    "Variant2ContactSourceEnrollmentFilterLastConversationTimestampNumberFilter",
    "Variant2ContactSourceEnrollmentFilterLastConversationTimestampRangeFilter",
    "Variant2ContactSourceEnrollmentFilterPhoneNumber",
    "Variant2ContactSourceExclusionFilter",
    "Variant2ContactSourceExclusionFilterCampaign",
    "Variant2ContactSourceExclusionFilterCampaignConnected",
    "Variant2ContactSourceExclusionFilterCampaignContacted",
    "Variant2ContactSourceExclusionFilterContactID",
    "Variant2NumberConfig",
    "Variant2NumberConfigNumberAutoFillConfig",
    "Variant2NumberConfigNumberAutoFillConfigCa",
    "Variant2NumberConfigNumberAutoFillConfigUs",
    "Variant2NumberConfigNumberPool",
    "Variant2NumberConfigNumberPoolCoverage",
    "Variant2Sequence",
    "Variant2SequenceContactWindow",
    "Variant2SequenceContactWindowExcludeHolidayDates",
    "Variant2SequenceContactWindowExcludeHolidayDatesCampaignSequenceHolidayExclusion",
    "Variant2SequenceContactWindowRule",
    "Variant2SequenceGlobalOutcome",
    "Variant2SequenceGlobalOutcomeTransitionCondition",
    "Variant2SequenceGlobalOutcomeTransitionConditionCampaignSequencePromptCondition",
    "Variant2SequenceGlobalOutcomeTransitionConditionEquationCondition",
    "Variant2SequenceGlobalOutcomeTransitionConditionEquationConditionEquation",
    "Variant2SequenceGlobalOutcomeContactFieldMapping",
    "Variant2SequenceNodes",
    "Variant2SequenceNodesCampaignSequenceNode",
    "Variant2SequenceNodesCampaignSequenceNodeAttempt",
    "Variant2SequenceNodesCampaignSequenceNodeAttemptVoicemailOverride",
    "Variant2SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideAction",
    "Variant2SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionPrompt",
    "Variant2SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionStaticText",
    "Variant2SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionHangup",
    "Variant2SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionBridgeTransfer",
    "Variant2SequenceNodesCampaignSequenceNodeElseOutcome",
    "Variant2SequenceNodesCampaignSequenceNodeElseOutcomeTransitionCondition",
    "Variant2SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionCampaignSequencePromptCondition",
    "Variant2SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationCondition",
    "Variant2SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationConditionEquation",
    "Variant2SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionUnionMember2",
    "Variant2SequenceNodesCampaignSequenceNodeElseOutcomeContactFieldMapping",
    "Variant2SequenceNodesCampaignSequenceNodeOutcome",
    "Variant2SequenceNodesCampaignSequenceNodeOutcomeTransitionCondition",
    "Variant2SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionCampaignSequencePromptCondition",
    "Variant2SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationCondition",
    "Variant2SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationConditionEquation",
    "Variant2SequenceNodesCampaignSequenceNodeOutcomeContactFieldMapping",
    "Variant2SequenceNodesCampaignSequenceNodeInboundAgent",
    "Variant2SequenceNodesCampaignSequenceNodeOutboundAgent",
    "Variant2SequenceTimezoneSource",
    "Variant2SequenceTimezoneSourceType",
    "Variant2SequenceTimezoneSourceUnionMember1",
    "Variant2SequenceTimezoneSourceUnionMember2",
]


class Variant0(TypedDict, total=False):
    campaign_contact_validation_config: Optional[Variant0CampaignContactValidationConfig]

    campaign_type: Literal["one_time", "always_on"]
    """one_time dials a fixed enrolled list and completes.

    always_on stays running and enrolls contacts as they are created or updated.
    """

    contact_source: Variant0ContactSource
    """Which contacts the campaign enrolls."""

    draft_step: Literal["contacts", "validation", "setup", "sequence", "review"]
    """Creation-wizard page the draft is parked on.

    A bookmark only - the server does not enforce step ordering.
    """

    name: str
    """Name of the campaign. Only used for your own reference."""

    number_config: Variant0NumberConfig
    """The numbers the campaign dials from, how it picks one, and how fast it dials.

    On update an omitted field is kept and null clears it.
    """

    schedule_timestamp: float
    """Unix timestamp in milliseconds.

    Required when schedule_type is scheduled; must be in the future.
    """

    schedule_type: Literal["now", "scheduled"]
    """Launch the campaign in this request, now or at schedule_timestamp.

    Omit to create a draft, which places no calls until launch-campaign launches it.
    """

    sequence: Variant0Sequence
    """Sequence fields, all optional.

    Omitted fields stay unchanged, null clears an optional field.
    """


class Variant0CampaignContactValidationConfigDnc(TypedDict, total=False):
    """Do-not-call registry scrub scope."""

    federal: bool

    states: bool


class Variant0CampaignContactValidationConfigLineType(TypedDict, total=False):
    """Mobile is never filterable."""

    filter_landline: bool

    filter_voip: bool


class Variant0CampaignContactValidationConfigRnd(TypedDict, total=False):
    consent_age_days: Required[int]


class Variant0CampaignContactValidationConfig(TypedDict, total=False):
    additional_dedup: SequenceNotStr[str]
    """Extra contact fields to dedup on."""

    dnc: Variant0CampaignContactValidationConfigDnc
    """Do-not-call registry scrub scope."""

    internal_dnc: bool
    """Exclude contacts marked do not call in Retell Contacts."""

    line_type: Variant0CampaignContactValidationConfigLineType
    """Mobile is never filterable."""

    rnd: Variant0CampaignContactValidationConfigRnd

    tcpa: bool
    """Cross-check against TCPA litigation databases."""


class Variant0ContactSourceEnrollmentFilterContactID(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "sw", "ew", "co"]]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Required[Literal["string"]]

    value: Required[str]


class Variant0ContactSourceEnrollmentFilterContactTagIDs(TypedDict, total=False):
    """Match contacts that have any of the listed tag IDs."""

    op: Required[Literal["in"]]
    """in: value is one of the listed values"""

    type: Required[Literal["enum"]]

    value: Required[SequenceNotStr[str]]


class Variant0ContactSourceEnrollmentFilterCustomFieldStringFilter(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "sw", "ew", "co"]]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Required[Literal["string"]]

    value: Required[str]

    key: str
    """The field name to filter on."""


class Variant0ContactSourceEnrollmentFilterCustomFieldNumberFilter(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "gt", "ge", "lt", "le"]]
    """
    eq: equal, ne: not equal, gt: greater than, ge: greater than or equal, lt: less
    than, le: less than or equal
    """

    type: Required[Literal["number"]]

    value: Required[float]

    key: str
    """The field name to filter on."""


class Variant0ContactSourceEnrollmentFilterCustomFieldBooleanFilter(TypedDict, total=False):
    op: Required[Literal["eq"]]

    type: Required[Literal["boolean"]]

    value: Required[bool]

    key: str
    """The field name to filter on."""


class Variant0ContactSourceEnrollmentFilterCustomFieldRangeFilter(TypedDict, total=False):
    op: Required[Literal["bt"]]
    """bt: between"""

    type: Required[Literal["range"]]

    value: Required[Iterable[float]]
    """[lower_bound, upper_bound]"""

    key: str
    """The field name to filter on."""


class Variant0ContactSourceEnrollmentFilterCustomFieldEnumFilter(TypedDict, total=False):
    op: Required[Literal["in"]]
    """in: value is one of the listed values"""

    type: Required[Literal["enum"]]

    value: Required[SequenceNotStr[str]]

    key: str
    """The field name to filter on."""


class Variant0ContactSourceEnrollmentFilterCustomFieldPresentFilter(TypedDict, total=False):
    op: Required[Literal["pr", "np"]]
    """pr: present (has value), np: not present"""

    type: Required[Literal["present"]]

    key: str
    """The field name to filter on."""


Variant0ContactSourceEnrollmentFilterCustomField: TypeAlias = Union[
    Variant0ContactSourceEnrollmentFilterCustomFieldStringFilter,
    Variant0ContactSourceEnrollmentFilterCustomFieldNumberFilter,
    Variant0ContactSourceEnrollmentFilterCustomFieldBooleanFilter,
    Variant0ContactSourceEnrollmentFilterCustomFieldRangeFilter,
    Variant0ContactSourceEnrollmentFilterCustomFieldEnumFilter,
    Variant0ContactSourceEnrollmentFilterCustomFieldPresentFilter,
]


class Variant0ContactSourceEnrollmentFilterDoNotCall(TypedDict, total=False):
    op: Required[Literal["eq"]]

    type: Required[Literal["boolean"]]

    value: Required[bool]


class Variant0ContactSourceEnrollmentFilterExternalIDStringFilter(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "sw", "ew", "co"]]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Required[Literal["string"]]

    value: Required[str]


class Variant0ContactSourceEnrollmentFilterExternalIDPresentFilter(TypedDict, total=False):
    op: Required[Literal["pr", "np"]]
    """pr: present (has value), np: not present"""

    type: Required[Literal["present"]]


Variant0ContactSourceEnrollmentFilterExternalID: TypeAlias = Union[
    Variant0ContactSourceEnrollmentFilterExternalIDStringFilter,
    Variant0ContactSourceEnrollmentFilterExternalIDPresentFilter,
]


class Variant0ContactSourceEnrollmentFilterLastConversationTimestampNumberFilter(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "gt", "ge", "lt", "le"]]
    """
    eq: equal, ne: not equal, gt: greater than, ge: greater than or equal, lt: less
    than, le: less than or equal
    """

    type: Required[Literal["number"]]

    value: Required[float]


class Variant0ContactSourceEnrollmentFilterLastConversationTimestampRangeFilter(TypedDict, total=False):
    op: Required[Literal["bt"]]
    """bt: between"""

    type: Required[Literal["range"]]

    value: Required[Iterable[float]]
    """[lower_bound, upper_bound]"""


Variant0ContactSourceEnrollmentFilterLastConversationTimestamp: TypeAlias = Union[
    Variant0ContactSourceEnrollmentFilterLastConversationTimestampNumberFilter,
    Variant0ContactSourceEnrollmentFilterLastConversationTimestampRangeFilter,
]


class Variant0ContactSourceEnrollmentFilterPhoneNumber(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "sw", "ew", "co"]]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Required[Literal["string"]]

    value: Required[str]


class Variant0ContactSourceEnrollmentFilter(TypedDict, total=False):
    """Contact filter, same shape as list-contacts filter_criteria.

    All keys optional and AND'd together.
    """

    contact_id: Variant0ContactSourceEnrollmentFilterContactID

    contact_tag_ids: Variant0ContactSourceEnrollmentFilterContactTagIDs
    """Match contacts that have any of the listed tag IDs."""

    custom_fields: Iterable[Variant0ContactSourceEnrollmentFilterCustomField]

    do_not_call: Variant0ContactSourceEnrollmentFilterDoNotCall

    external_id: Variant0ContactSourceEnrollmentFilterExternalID

    last_conversation_timestamp: Variant0ContactSourceEnrollmentFilterLastConversationTimestamp

    phone_number: Variant0ContactSourceEnrollmentFilterPhoneNumber


class Variant0ContactSourceExclusionFilterCampaignConnected(TypedDict, total=False):
    """
    Whether the number engaged with any step of the campaign on any channel: a person answered a call (voicemail excluded) or replied to a message.
    """

    op: Required[Literal["eq"]]

    type: Required[Literal["boolean"]]

    value: Required[bool]


class Variant0ContactSourceExclusionFilterCampaignContacted(TypedDict, total=False):
    """
    Whether any step of the campaign reached out to the number on any channel, answered or not.
    """

    op: Required[Literal["eq"]]

    type: Required[Literal["boolean"]]

    value: Required[bool]


class Variant0ContactSourceExclusionFilterCampaign(TypedDict, total=False):
    """
    Phone numbers enrolled in a campaign, optionally narrowed by whether the campaign contacted or connected with them. Conditions are connected with AND.
    """

    campaign_id: Required[str]

    connected: Variant0ContactSourceExclusionFilterCampaignConnected
    """
    Whether the number engaged with any step of the campaign on any channel: a
    person answered a call (voicemail excluded) or replied to a message.
    """

    contacted: Variant0ContactSourceExclusionFilterCampaignContacted
    """
    Whether any step of the campaign reached out to the number on any channel,
    answered or not.
    """


class Variant0ContactSourceExclusionFilterContactID(TypedDict, total=False):
    """Contacts de-selected from filter-driven enrollment, at most 1,000."""

    op: Required[Literal["in"]]
    """in: value is one of the listed values"""

    type: Required[Literal["enum"]]

    value: Required[object]


class Variant0ContactSourceExclusionFilter(TypedDict, total=False):
    """Contacts the campaign never enrolls, whatever enrollment_filter matches.

    Conditions are connected with OR.
    """

    campaign: Iterable[Variant0ContactSourceExclusionFilterCampaign]
    """Skip phone numbers matching any of these entries."""

    contact_id: Variant0ContactSourceExclusionFilterContactID
    """Contacts de-selected from filter-driven enrollment, at most 1,000."""


class Variant0ContactSource(TypedDict, total=False):
    """Which contacts the campaign enrolls."""

    enrollment_filter: Required[Optional[Variant0ContactSourceEnrollmentFilter]]
    """Contact filter, same shape as list-contacts filter_criteria.

    All keys optional and AND'd together.
    """

    type: Required[Literal["contact"]]

    exclusion_filter: Variant0ContactSourceExclusionFilter
    """Contacts the campaign never enrolls, whatever enrollment_filter matches.

    Conditions are connected with OR.
    """


class Variant0NumberConfigNumberAutoFillConfigCa(  # type: ignore[call-arg]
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


class Variant0NumberConfigNumberAutoFillConfigUs(  # type: ignore[call-arg]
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


class Variant0NumberConfigNumberAutoFillConfig(TypedDict, total=False):
    """
    Counts keyed by ISO 3166-1 alpha-2 country code, then by area code, regular, or toll_free. Only US and CA are supported. The counts total at most 3000 numbers.
    """

    ca: Annotated[Variant0NumberConfigNumberAutoFillConfigCa, PropertyInfo(alias="CA")]
    """Counts keyed by area code, regular, or toll_free.

    Area codes are digit strings, so leading zeros are preserved. Omit a selection
    that buys no numbers.
    """

    us: Annotated[Variant0NumberConfigNumberAutoFillConfigUs, PropertyInfo(alias="US")]
    """Counts keyed by area code, regular, or toll_free.

    Area codes are digit strings, so leading zeros are preserved. Omit a selection
    that buys no numbers.
    """


class Variant0NumberConfigNumberPoolCoverage(TypedDict, total=False):
    area_codes: Required[SequenceNotStr[str]]

    country: Required[str]


class Variant0NumberConfigNumberPool(TypedDict, total=False):
    coverage: Required[Iterable[Variant0NumberConfigNumberPoolCoverage]]
    """Countries and area codes this number serves."""

    others: bool
    """Whether this number also serves leads no coverage entry covers."""


class Variant0NumberConfig(TypedDict, total=False):
    """The numbers the campaign dials from, how it picks one, and how fast it dials.

    On update an omitted field is kept and null clears it.
    """

    max_concurrency: Optional[int]
    """Concurrent calls this campaign may hold.

    Absent means no per-campaign reservation and org limits apply.
    """

    max_cps_by_provider: Optional[Dict[str, float]]
    """Calls per second, keyed by telephony provider."""

    number_auto_fill_config: Optional[Variant0NumberConfigNumberAutoFillConfig]
    """
    Counts keyed by ISO 3166-1 alpha-2 country code, then by area code, regular, or
    toll_free. Only US and CA are supported. The counts total at most 3000 numbers.
    """

    number_pool: Optional[Dict[str, Variant0NumberConfigNumberPool]]
    """Source numbers to dial from, keyed by number.

    Every number must be owned by this organization. At most 3000 entries.
    """

    number_rotation_mode: Optional[Literal["round_robin", "local_presence"]]


class Variant0SequenceContactWindowExcludeHolidayDatesCampaignSequenceHolidayExclusion(TypedDict, total=False):
    dates: Required[Annotated[SequenceNotStr[Union[str, date]], PropertyInfo(format="iso8601")]]

    type: Required[Literal["static"]]


Variant0SequenceContactWindowExcludeHolidayDates: TypeAlias = Union[
    Variant0SequenceContactWindowExcludeHolidayDatesCampaignSequenceHolidayExclusion, Optional[object]
]


class Variant0SequenceContactWindowRule(TypedDict, total=False):
    """A window on one day of the week, from start to end in minutes after midnight.

    1440 is the end of the day, and start must be less than end.
    """

    day: Required[Literal["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]]
    """Day of week. Matches server-side DayOfWeek enum."""

    end: Required[int]

    start: Required[int]


class Variant0SequenceContactWindow(TypedDict, total=False):
    """When the sequence may reach a contact, in the contact's local time.

    In a sequence patch, omitted fields stay unchanged and null clears exclude_holiday_dates.
    """

    exclude_holiday_dates: Variant0SequenceContactWindowExcludeHolidayDates

    rules: Iterable[Variant0SequenceContactWindowRule]
    """Launch requires at least one rule."""


class Variant0SequenceGlobalOutcomeTransitionConditionCampaignSequencePromptCondition(TypedDict, total=False):
    prompt: Required[str]
    """Prompt condition text. Must be non-empty to launch."""

    type: Required[Literal["prompt"]]


class Variant0SequenceGlobalOutcomeTransitionConditionEquationConditionEquation(TypedDict, total=False):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class Variant0SequenceGlobalOutcomeTransitionConditionEquationCondition(TypedDict, total=False):
    equations: Required[Iterable[Variant0SequenceGlobalOutcomeTransitionConditionEquationConditionEquation]]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]


Variant0SequenceGlobalOutcomeTransitionCondition: TypeAlias = Union[
    Variant0SequenceGlobalOutcomeTransitionConditionCampaignSequencePromptCondition,
    Variant0SequenceGlobalOutcomeTransitionConditionEquationCondition,
]


class Variant0SequenceGlobalOutcomeContactFieldMapping(TypedDict, total=False):
    contact_field_name: Required[str]
    """Contact field to set.

    Any contact field except phone_number and contact_memory. do_not_call can only
    be set to true.
    """

    value: Required[Union[str, float, bool]]


class Variant0SequenceGlobalOutcome(TypedDict, total=False):
    destination_node_id: Required[str]
    """Target node id, or one of the exit sentinels "exit" / "successful-exit".

    A draft campaign may leave it empty or unresolved until launch.
    """

    name: Required[str]

    outcome_id: Required[str]

    transition_condition: Required[Variant0SequenceGlobalOutcomeTransitionCondition]

    contact_field_mapping: Iterable[Variant0SequenceGlobalOutcomeContactFieldMapping]

    delay_ms: float


class Variant0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionPrompt(
    TypedDict, total=False
):
    text: Required[str]
    """
    The prompt used to generate the text to be spoken when the call is detected to
    be in voicemail.
    """

    type: Required[Literal["prompt"]]


class Variant0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionStaticText(
    TypedDict, total=False
):
    text: Required[str]
    """The text to be spoken when the call is detected to be in voicemail."""

    type: Required[Literal["static_text"]]


class Variant0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionHangup(
    TypedDict, total=False
):
    type: Required[Literal["hangup"]]


class Variant0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionBridgeTransfer(
    TypedDict, total=False
):
    type: Required[Literal["bridge_transfer"]]


Variant0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideAction: TypeAlias = Union[
    Variant0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionPrompt,
    Variant0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionStaticText,
    Variant0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionHangup,
    Variant0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionBridgeTransfer,
]


class Variant0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverride(TypedDict, total=False):
    """Voice-only; ignored on sms nodes."""

    action: Required[Variant0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideAction]

    detection_prompt: Optional[str]


class Variant0SequenceNodesCampaignSequenceNodeAttempt(TypedDict, total=False):
    delay_ms: Required[float]

    voicemail_override: Optional[Variant0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverride]
    """Voice-only; ignored on sms nodes."""


class Variant0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionCampaignSequencePromptCondition(
    TypedDict, total=False
):
    prompt: Required[str]
    """Prompt condition text. Must be non-empty to launch."""

    type: Required[Literal["prompt"]]


class Variant0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationConditionEquation(
    TypedDict, total=False
):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class Variant0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationCondition(TypedDict, total=False):
    equations: Required[
        Iterable[Variant0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationConditionEquation]
    ]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]

    prompt: Literal["Else"]


class Variant0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionUnionMember2(TypedDict, total=False):
    prompt: Required[Literal["Else"]]

    type: Required[Literal["prompt"]]


Variant0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionCondition: TypeAlias = Union[
    Variant0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionCampaignSequencePromptCondition,
    Variant0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationCondition,
    Variant0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionUnionMember2,
]


class Variant0SequenceNodesCampaignSequenceNodeElseOutcomeContactFieldMapping(TypedDict, total=False):
    contact_field_name: Required[str]
    """Contact field to set.

    Any contact field except phone_number and contact_memory. do_not_call can only
    be set to true.
    """

    value: Required[Union[str, float, bool]]


class Variant0SequenceNodesCampaignSequenceNodeElseOutcome(TypedDict, total=False):
    destination_node_id: Required[str]
    """Target node id, or one of the exit sentinels "exit" / "successful-exit".

    A draft campaign may leave it empty or unresolved until launch.
    """

    name: Required[str]

    outcome_id: Required[str]

    transition_condition: Required[Variant0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionCondition]

    contact_field_mapping: Iterable[Variant0SequenceNodesCampaignSequenceNodeElseOutcomeContactFieldMapping]

    delay_ms: float


class Variant0SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionCampaignSequencePromptCondition(
    TypedDict, total=False
):
    prompt: Required[str]
    """Prompt condition text. Must be non-empty to launch."""

    type: Required[Literal["prompt"]]


class Variant0SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationConditionEquation(
    TypedDict, total=False
):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class Variant0SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationCondition(TypedDict, total=False):
    equations: Required[
        Iterable[Variant0SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationConditionEquation]
    ]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]


Variant0SequenceNodesCampaignSequenceNodeOutcomeTransitionCondition: TypeAlias = Union[
    Variant0SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionCampaignSequencePromptCondition,
    Variant0SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationCondition,
]


class Variant0SequenceNodesCampaignSequenceNodeOutcomeContactFieldMapping(TypedDict, total=False):
    contact_field_name: Required[str]
    """Contact field to set.

    Any contact field except phone_number and contact_memory. do_not_call can only
    be set to true.
    """

    value: Required[Union[str, float, bool]]


class Variant0SequenceNodesCampaignSequenceNodeOutcome(TypedDict, total=False):
    destination_node_id: Required[str]
    """Target node id, or one of the exit sentinels "exit" / "successful-exit".

    A draft campaign may leave it empty or unresolved until launch.
    """

    name: Required[str]

    outcome_id: Required[str]

    transition_condition: Required[Variant0SequenceNodesCampaignSequenceNodeOutcomeTransitionCondition]

    contact_field_mapping: Iterable[Variant0SequenceNodesCampaignSequenceNodeOutcomeContactFieldMapping]

    delay_ms: float


class Variant0SequenceNodesCampaignSequenceNodeInboundAgent(TypedDict, total=False):
    agent_id: Required[str]

    type: Required[Literal["const"]]

    version: Union[str, int]


class Variant0SequenceNodesCampaignSequenceNodeOutboundAgent(TypedDict, total=False):
    agent_id: Required[str]

    type: Required[Literal["const"]]

    version: Union[str, int]


class Variant0SequenceNodesCampaignSequenceNode(TypedDict, total=False):
    attempts: Required[Iterable[Variant0SequenceNodesCampaignSequenceNodeAttempt]]

    campaign_sequence_node_id: Required[str]

    else_outcome: Required[Variant0SequenceNodesCampaignSequenceNodeElseOutcome]

    name: Required[str]

    node_type: Required[Literal["phone_call", "sms"]]

    outcomes: Required[Iterable[Variant0SequenceNodesCampaignSequenceNodeOutcome]]

    inbound_agent: Variant0SequenceNodesCampaignSequenceNodeInboundAgent

    outbound_agent: Variant0SequenceNodesCampaignSequenceNodeOutboundAgent


Variant0SequenceNodes: TypeAlias = Union[Variant0SequenceNodesCampaignSequenceNode, Optional[object]]


class Variant0SequenceTimezoneSourceType(TypedDict, total=False):
    type: Required[Literal["auto_detect"]]


class Variant0SequenceTimezoneSourceUnionMember1(TypedDict, total=False):
    type: Required[Literal["dynamic_variable"]]

    variable_name: Required[str]


class Variant0SequenceTimezoneSourceUnionMember2(TypedDict, total=False):
    timezone: Required[str]

    type: Required[Literal["const"]]


Variant0SequenceTimezoneSource: TypeAlias = Union[
    Variant0SequenceTimezoneSourceType,
    Variant0SequenceTimezoneSourceUnionMember1,
    Variant0SequenceTimezoneSourceUnionMember2,
]


class Variant0Sequence(TypedDict, total=False):
    """Sequence fields, all optional.

    Omitted fields stay unchanged, null clears an optional field.
    """

    contact_window: Variant0SequenceContactWindow
    """When the sequence may reach a contact, in the contact's local time.

    In a sequence patch, omitted fields stay unchanged and null clears
    exclude_holiday_dates.
    """

    enable_callback: bool

    enable_double_dial: bool

    fallback_timezone: str

    global_outcomes: Iterable[Variant0SequenceGlobalOutcome]

    nodes: Dict[str, Variant0SequenceNodes]
    """Nodes keyed by campaign_sequence_node_id.

    A complete node replaces or adds that node, null deletes it, and omitted nodes
    remain unchanged.
    """

    start_node_id: str

    timezone_source: Variant0SequenceTimezoneSource


class Variant1(TypedDict, total=False):
    schedule_type: Required[Literal["now"]]

    campaign_contact_validation_config: Optional[Variant1CampaignContactValidationConfig]

    campaign_type: Literal["one_time", "always_on"]
    """one_time dials a fixed enrolled list and completes.

    always_on stays running and enrolls contacts as they are created or updated.
    """

    contact_source: Variant1ContactSource
    """Which contacts the campaign enrolls."""

    draft_step: Literal["contacts", "validation", "setup", "sequence", "review"]
    """Creation-wizard page the draft is parked on.

    A bookmark only - the server does not enforce step ordering.
    """

    name: str
    """Name of the campaign. Only used for your own reference."""

    number_config: Variant1NumberConfig
    """The numbers the campaign dials from, how it picks one, and how fast it dials.

    On update an omitted field is kept and null clears it.
    """

    schedule_timestamp: float
    """Unix timestamp in milliseconds.

    Required when schedule_type is scheduled; must be in the future.
    """

    sequence: Variant1Sequence
    """Sequence fields, all optional.

    Omitted fields stay unchanged, null clears an optional field.
    """


class Variant1CampaignContactValidationConfigDnc(TypedDict, total=False):
    """Do-not-call registry scrub scope."""

    federal: bool

    states: bool


class Variant1CampaignContactValidationConfigLineType(TypedDict, total=False):
    """Mobile is never filterable."""

    filter_landline: bool

    filter_voip: bool


class Variant1CampaignContactValidationConfigRnd(TypedDict, total=False):
    consent_age_days: Required[int]


class Variant1CampaignContactValidationConfig(TypedDict, total=False):
    additional_dedup: SequenceNotStr[str]
    """Extra contact fields to dedup on."""

    dnc: Variant1CampaignContactValidationConfigDnc
    """Do-not-call registry scrub scope."""

    internal_dnc: bool
    """Exclude contacts marked do not call in Retell Contacts."""

    line_type: Variant1CampaignContactValidationConfigLineType
    """Mobile is never filterable."""

    rnd: Variant1CampaignContactValidationConfigRnd

    tcpa: bool
    """Cross-check against TCPA litigation databases."""


class Variant1ContactSourceEnrollmentFilterContactID(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "sw", "ew", "co"]]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Required[Literal["string"]]

    value: Required[str]


class Variant1ContactSourceEnrollmentFilterContactTagIDs(TypedDict, total=False):
    """Match contacts that have any of the listed tag IDs."""

    op: Required[Literal["in"]]
    """in: value is one of the listed values"""

    type: Required[Literal["enum"]]

    value: Required[SequenceNotStr[str]]


class Variant1ContactSourceEnrollmentFilterCustomFieldStringFilter(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "sw", "ew", "co"]]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Required[Literal["string"]]

    value: Required[str]

    key: str
    """The field name to filter on."""


class Variant1ContactSourceEnrollmentFilterCustomFieldNumberFilter(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "gt", "ge", "lt", "le"]]
    """
    eq: equal, ne: not equal, gt: greater than, ge: greater than or equal, lt: less
    than, le: less than or equal
    """

    type: Required[Literal["number"]]

    value: Required[float]

    key: str
    """The field name to filter on."""


class Variant1ContactSourceEnrollmentFilterCustomFieldBooleanFilter(TypedDict, total=False):
    op: Required[Literal["eq"]]

    type: Required[Literal["boolean"]]

    value: Required[bool]

    key: str
    """The field name to filter on."""


class Variant1ContactSourceEnrollmentFilterCustomFieldRangeFilter(TypedDict, total=False):
    op: Required[Literal["bt"]]
    """bt: between"""

    type: Required[Literal["range"]]

    value: Required[Iterable[float]]
    """[lower_bound, upper_bound]"""

    key: str
    """The field name to filter on."""


class Variant1ContactSourceEnrollmentFilterCustomFieldEnumFilter(TypedDict, total=False):
    op: Required[Literal["in"]]
    """in: value is one of the listed values"""

    type: Required[Literal["enum"]]

    value: Required[SequenceNotStr[str]]

    key: str
    """The field name to filter on."""


class Variant1ContactSourceEnrollmentFilterCustomFieldPresentFilter(TypedDict, total=False):
    op: Required[Literal["pr", "np"]]
    """pr: present (has value), np: not present"""

    type: Required[Literal["present"]]

    key: str
    """The field name to filter on."""


Variant1ContactSourceEnrollmentFilterCustomField: TypeAlias = Union[
    Variant1ContactSourceEnrollmentFilterCustomFieldStringFilter,
    Variant1ContactSourceEnrollmentFilterCustomFieldNumberFilter,
    Variant1ContactSourceEnrollmentFilterCustomFieldBooleanFilter,
    Variant1ContactSourceEnrollmentFilterCustomFieldRangeFilter,
    Variant1ContactSourceEnrollmentFilterCustomFieldEnumFilter,
    Variant1ContactSourceEnrollmentFilterCustomFieldPresentFilter,
]


class Variant1ContactSourceEnrollmentFilterDoNotCall(TypedDict, total=False):
    op: Required[Literal["eq"]]

    type: Required[Literal["boolean"]]

    value: Required[bool]


class Variant1ContactSourceEnrollmentFilterExternalIDStringFilter(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "sw", "ew", "co"]]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Required[Literal["string"]]

    value: Required[str]


class Variant1ContactSourceEnrollmentFilterExternalIDPresentFilter(TypedDict, total=False):
    op: Required[Literal["pr", "np"]]
    """pr: present (has value), np: not present"""

    type: Required[Literal["present"]]


Variant1ContactSourceEnrollmentFilterExternalID: TypeAlias = Union[
    Variant1ContactSourceEnrollmentFilterExternalIDStringFilter,
    Variant1ContactSourceEnrollmentFilterExternalIDPresentFilter,
]


class Variant1ContactSourceEnrollmentFilterLastConversationTimestampNumberFilter(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "gt", "ge", "lt", "le"]]
    """
    eq: equal, ne: not equal, gt: greater than, ge: greater than or equal, lt: less
    than, le: less than or equal
    """

    type: Required[Literal["number"]]

    value: Required[float]


class Variant1ContactSourceEnrollmentFilterLastConversationTimestampRangeFilter(TypedDict, total=False):
    op: Required[Literal["bt"]]
    """bt: between"""

    type: Required[Literal["range"]]

    value: Required[Iterable[float]]
    """[lower_bound, upper_bound]"""


Variant1ContactSourceEnrollmentFilterLastConversationTimestamp: TypeAlias = Union[
    Variant1ContactSourceEnrollmentFilterLastConversationTimestampNumberFilter,
    Variant1ContactSourceEnrollmentFilterLastConversationTimestampRangeFilter,
]


class Variant1ContactSourceEnrollmentFilterPhoneNumber(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "sw", "ew", "co"]]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Required[Literal["string"]]

    value: Required[str]


class Variant1ContactSourceEnrollmentFilter(TypedDict, total=False):
    """Contact filter, same shape as list-contacts filter_criteria.

    All keys optional and AND'd together.
    """

    contact_id: Variant1ContactSourceEnrollmentFilterContactID

    contact_tag_ids: Variant1ContactSourceEnrollmentFilterContactTagIDs
    """Match contacts that have any of the listed tag IDs."""

    custom_fields: Iterable[Variant1ContactSourceEnrollmentFilterCustomField]

    do_not_call: Variant1ContactSourceEnrollmentFilterDoNotCall

    external_id: Variant1ContactSourceEnrollmentFilterExternalID

    last_conversation_timestamp: Variant1ContactSourceEnrollmentFilterLastConversationTimestamp

    phone_number: Variant1ContactSourceEnrollmentFilterPhoneNumber


class Variant1ContactSourceExclusionFilterCampaignConnected(TypedDict, total=False):
    """
    Whether the number engaged with any step of the campaign on any channel: a person answered a call (voicemail excluded) or replied to a message.
    """

    op: Required[Literal["eq"]]

    type: Required[Literal["boolean"]]

    value: Required[bool]


class Variant1ContactSourceExclusionFilterCampaignContacted(TypedDict, total=False):
    """
    Whether any step of the campaign reached out to the number on any channel, answered or not.
    """

    op: Required[Literal["eq"]]

    type: Required[Literal["boolean"]]

    value: Required[bool]


class Variant1ContactSourceExclusionFilterCampaign(TypedDict, total=False):
    """
    Phone numbers enrolled in a campaign, optionally narrowed by whether the campaign contacted or connected with them. Conditions are connected with AND.
    """

    campaign_id: Required[str]

    connected: Variant1ContactSourceExclusionFilterCampaignConnected
    """
    Whether the number engaged with any step of the campaign on any channel: a
    person answered a call (voicemail excluded) or replied to a message.
    """

    contacted: Variant1ContactSourceExclusionFilterCampaignContacted
    """
    Whether any step of the campaign reached out to the number on any channel,
    answered or not.
    """


class Variant1ContactSourceExclusionFilterContactID(TypedDict, total=False):
    """Contacts de-selected from filter-driven enrollment, at most 1,000."""

    op: Required[Literal["in"]]
    """in: value is one of the listed values"""

    type: Required[Literal["enum"]]

    value: Required[object]


class Variant1ContactSourceExclusionFilter(TypedDict, total=False):
    """Contacts the campaign never enrolls, whatever enrollment_filter matches.

    Conditions are connected with OR.
    """

    campaign: Iterable[Variant1ContactSourceExclusionFilterCampaign]
    """Skip phone numbers matching any of these entries."""

    contact_id: Variant1ContactSourceExclusionFilterContactID
    """Contacts de-selected from filter-driven enrollment, at most 1,000."""


class Variant1ContactSource(TypedDict, total=False):
    """Which contacts the campaign enrolls."""

    enrollment_filter: Required[Optional[Variant1ContactSourceEnrollmentFilter]]
    """Contact filter, same shape as list-contacts filter_criteria.

    All keys optional and AND'd together.
    """

    type: Required[Literal["contact"]]

    exclusion_filter: Variant1ContactSourceExclusionFilter
    """Contacts the campaign never enrolls, whatever enrollment_filter matches.

    Conditions are connected with OR.
    """


class Variant1NumberConfigNumberAutoFillConfigCa(  # type: ignore[call-arg]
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


class Variant1NumberConfigNumberAutoFillConfigUs(  # type: ignore[call-arg]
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


class Variant1NumberConfigNumberAutoFillConfig(TypedDict, total=False):
    """
    Counts keyed by ISO 3166-1 alpha-2 country code, then by area code, regular, or toll_free. Only US and CA are supported. The counts total at most 3000 numbers.
    """

    ca: Annotated[Variant1NumberConfigNumberAutoFillConfigCa, PropertyInfo(alias="CA")]
    """Counts keyed by area code, regular, or toll_free.

    Area codes are digit strings, so leading zeros are preserved. Omit a selection
    that buys no numbers.
    """

    us: Annotated[Variant1NumberConfigNumberAutoFillConfigUs, PropertyInfo(alias="US")]
    """Counts keyed by area code, regular, or toll_free.

    Area codes are digit strings, so leading zeros are preserved. Omit a selection
    that buys no numbers.
    """


class Variant1NumberConfigNumberPoolCoverage(TypedDict, total=False):
    area_codes: Required[SequenceNotStr[str]]

    country: Required[str]


class Variant1NumberConfigNumberPool(TypedDict, total=False):
    coverage: Required[Iterable[Variant1NumberConfigNumberPoolCoverage]]
    """Countries and area codes this number serves."""

    others: bool
    """Whether this number also serves leads no coverage entry covers."""


class Variant1NumberConfig(TypedDict, total=False):
    """The numbers the campaign dials from, how it picks one, and how fast it dials.

    On update an omitted field is kept and null clears it.
    """

    max_concurrency: Optional[int]
    """Concurrent calls this campaign may hold.

    Absent means no per-campaign reservation and org limits apply.
    """

    max_cps_by_provider: Optional[Dict[str, float]]
    """Calls per second, keyed by telephony provider."""

    number_auto_fill_config: Optional[Variant1NumberConfigNumberAutoFillConfig]
    """
    Counts keyed by ISO 3166-1 alpha-2 country code, then by area code, regular, or
    toll_free. Only US and CA are supported. The counts total at most 3000 numbers.
    """

    number_pool: Optional[Dict[str, Variant1NumberConfigNumberPool]]
    """Source numbers to dial from, keyed by number.

    Every number must be owned by this organization. At most 3000 entries.
    """

    number_rotation_mode: Optional[Literal["round_robin", "local_presence"]]


class Variant1SequenceContactWindowExcludeHolidayDatesCampaignSequenceHolidayExclusion(TypedDict, total=False):
    dates: Required[Annotated[SequenceNotStr[Union[str, date]], PropertyInfo(format="iso8601")]]

    type: Required[Literal["static"]]


Variant1SequenceContactWindowExcludeHolidayDates: TypeAlias = Union[
    Variant1SequenceContactWindowExcludeHolidayDatesCampaignSequenceHolidayExclusion, Optional[object]
]


class Variant1SequenceContactWindowRule(TypedDict, total=False):
    """A window on one day of the week, from start to end in minutes after midnight.

    1440 is the end of the day, and start must be less than end.
    """

    day: Required[Literal["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]]
    """Day of week. Matches server-side DayOfWeek enum."""

    end: Required[int]

    start: Required[int]


class Variant1SequenceContactWindow(TypedDict, total=False):
    """When the sequence may reach a contact, in the contact's local time.

    In a sequence patch, omitted fields stay unchanged and null clears exclude_holiday_dates.
    """

    exclude_holiday_dates: Variant1SequenceContactWindowExcludeHolidayDates

    rules: Iterable[Variant1SequenceContactWindowRule]
    """Launch requires at least one rule."""


class Variant1SequenceGlobalOutcomeTransitionConditionCampaignSequencePromptCondition(TypedDict, total=False):
    prompt: Required[str]
    """Prompt condition text. Must be non-empty to launch."""

    type: Required[Literal["prompt"]]


class Variant1SequenceGlobalOutcomeTransitionConditionEquationConditionEquation(TypedDict, total=False):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class Variant1SequenceGlobalOutcomeTransitionConditionEquationCondition(TypedDict, total=False):
    equations: Required[Iterable[Variant1SequenceGlobalOutcomeTransitionConditionEquationConditionEquation]]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]


Variant1SequenceGlobalOutcomeTransitionCondition: TypeAlias = Union[
    Variant1SequenceGlobalOutcomeTransitionConditionCampaignSequencePromptCondition,
    Variant1SequenceGlobalOutcomeTransitionConditionEquationCondition,
]


class Variant1SequenceGlobalOutcomeContactFieldMapping(TypedDict, total=False):
    contact_field_name: Required[str]
    """Contact field to set.

    Any contact field except phone_number and contact_memory. do_not_call can only
    be set to true.
    """

    value: Required[Union[str, float, bool]]


class Variant1SequenceGlobalOutcome(TypedDict, total=False):
    destination_node_id: Required[str]
    """Target node id, or one of the exit sentinels "exit" / "successful-exit".

    A draft campaign may leave it empty or unresolved until launch.
    """

    name: Required[str]

    outcome_id: Required[str]

    transition_condition: Required[Variant1SequenceGlobalOutcomeTransitionCondition]

    contact_field_mapping: Iterable[Variant1SequenceGlobalOutcomeContactFieldMapping]

    delay_ms: float


class Variant1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionPrompt(
    TypedDict, total=False
):
    text: Required[str]
    """
    The prompt used to generate the text to be spoken when the call is detected to
    be in voicemail.
    """

    type: Required[Literal["prompt"]]


class Variant1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionStaticText(
    TypedDict, total=False
):
    text: Required[str]
    """The text to be spoken when the call is detected to be in voicemail."""

    type: Required[Literal["static_text"]]


class Variant1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionHangup(
    TypedDict, total=False
):
    type: Required[Literal["hangup"]]


class Variant1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionBridgeTransfer(
    TypedDict, total=False
):
    type: Required[Literal["bridge_transfer"]]


Variant1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideAction: TypeAlias = Union[
    Variant1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionPrompt,
    Variant1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionStaticText,
    Variant1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionHangup,
    Variant1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionBridgeTransfer,
]


class Variant1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverride(TypedDict, total=False):
    """Voice-only; ignored on sms nodes."""

    action: Required[Variant1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideAction]

    detection_prompt: Optional[str]


class Variant1SequenceNodesCampaignSequenceNodeAttempt(TypedDict, total=False):
    delay_ms: Required[float]

    voicemail_override: Optional[Variant1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverride]
    """Voice-only; ignored on sms nodes."""


class Variant1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionCampaignSequencePromptCondition(
    TypedDict, total=False
):
    prompt: Required[str]
    """Prompt condition text. Must be non-empty to launch."""

    type: Required[Literal["prompt"]]


class Variant1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationConditionEquation(
    TypedDict, total=False
):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class Variant1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationCondition(TypedDict, total=False):
    equations: Required[
        Iterable[Variant1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationConditionEquation]
    ]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]

    prompt: Literal["Else"]


class Variant1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionUnionMember2(TypedDict, total=False):
    prompt: Required[Literal["Else"]]

    type: Required[Literal["prompt"]]


Variant1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionCondition: TypeAlias = Union[
    Variant1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionCampaignSequencePromptCondition,
    Variant1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationCondition,
    Variant1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionUnionMember2,
]


class Variant1SequenceNodesCampaignSequenceNodeElseOutcomeContactFieldMapping(TypedDict, total=False):
    contact_field_name: Required[str]
    """Contact field to set.

    Any contact field except phone_number and contact_memory. do_not_call can only
    be set to true.
    """

    value: Required[Union[str, float, bool]]


class Variant1SequenceNodesCampaignSequenceNodeElseOutcome(TypedDict, total=False):
    destination_node_id: Required[str]
    """Target node id, or one of the exit sentinels "exit" / "successful-exit".

    A draft campaign may leave it empty or unresolved until launch.
    """

    name: Required[str]

    outcome_id: Required[str]

    transition_condition: Required[Variant1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionCondition]

    contact_field_mapping: Iterable[Variant1SequenceNodesCampaignSequenceNodeElseOutcomeContactFieldMapping]

    delay_ms: float


class Variant1SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionCampaignSequencePromptCondition(
    TypedDict, total=False
):
    prompt: Required[str]
    """Prompt condition text. Must be non-empty to launch."""

    type: Required[Literal["prompt"]]


class Variant1SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationConditionEquation(
    TypedDict, total=False
):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class Variant1SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationCondition(TypedDict, total=False):
    equations: Required[
        Iterable[Variant1SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationConditionEquation]
    ]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]


Variant1SequenceNodesCampaignSequenceNodeOutcomeTransitionCondition: TypeAlias = Union[
    Variant1SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionCampaignSequencePromptCondition,
    Variant1SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationCondition,
]


class Variant1SequenceNodesCampaignSequenceNodeOutcomeContactFieldMapping(TypedDict, total=False):
    contact_field_name: Required[str]
    """Contact field to set.

    Any contact field except phone_number and contact_memory. do_not_call can only
    be set to true.
    """

    value: Required[Union[str, float, bool]]


class Variant1SequenceNodesCampaignSequenceNodeOutcome(TypedDict, total=False):
    destination_node_id: Required[str]
    """Target node id, or one of the exit sentinels "exit" / "successful-exit".

    A draft campaign may leave it empty or unresolved until launch.
    """

    name: Required[str]

    outcome_id: Required[str]

    transition_condition: Required[Variant1SequenceNodesCampaignSequenceNodeOutcomeTransitionCondition]

    contact_field_mapping: Iterable[Variant1SequenceNodesCampaignSequenceNodeOutcomeContactFieldMapping]

    delay_ms: float


class Variant1SequenceNodesCampaignSequenceNodeInboundAgent(TypedDict, total=False):
    agent_id: Required[str]

    type: Required[Literal["const"]]

    version: Union[str, int]


class Variant1SequenceNodesCampaignSequenceNodeOutboundAgent(TypedDict, total=False):
    agent_id: Required[str]

    type: Required[Literal["const"]]

    version: Union[str, int]


class Variant1SequenceNodesCampaignSequenceNode(TypedDict, total=False):
    attempts: Required[Iterable[Variant1SequenceNodesCampaignSequenceNodeAttempt]]

    campaign_sequence_node_id: Required[str]

    else_outcome: Required[Variant1SequenceNodesCampaignSequenceNodeElseOutcome]

    name: Required[str]

    node_type: Required[Literal["phone_call", "sms"]]

    outcomes: Required[Iterable[Variant1SequenceNodesCampaignSequenceNodeOutcome]]

    inbound_agent: Variant1SequenceNodesCampaignSequenceNodeInboundAgent

    outbound_agent: Variant1SequenceNodesCampaignSequenceNodeOutboundAgent


Variant1SequenceNodes: TypeAlias = Union[Variant1SequenceNodesCampaignSequenceNode, Optional[object]]


class Variant1SequenceTimezoneSourceType(TypedDict, total=False):
    type: Required[Literal["auto_detect"]]


class Variant1SequenceTimezoneSourceUnionMember1(TypedDict, total=False):
    type: Required[Literal["dynamic_variable"]]

    variable_name: Required[str]


class Variant1SequenceTimezoneSourceUnionMember2(TypedDict, total=False):
    timezone: Required[str]

    type: Required[Literal["const"]]


Variant1SequenceTimezoneSource: TypeAlias = Union[
    Variant1SequenceTimezoneSourceType,
    Variant1SequenceTimezoneSourceUnionMember1,
    Variant1SequenceTimezoneSourceUnionMember2,
]


class Variant1Sequence(TypedDict, total=False):
    """Sequence fields, all optional.

    Omitted fields stay unchanged, null clears an optional field.
    """

    contact_window: Variant1SequenceContactWindow
    """When the sequence may reach a contact, in the contact's local time.

    In a sequence patch, omitted fields stay unchanged and null clears
    exclude_holiday_dates.
    """

    enable_callback: bool

    enable_double_dial: bool

    fallback_timezone: str

    global_outcomes: Iterable[Variant1SequenceGlobalOutcome]

    nodes: Dict[str, Variant1SequenceNodes]
    """Nodes keyed by campaign_sequence_node_id.

    A complete node replaces or adds that node, null deletes it, and omitted nodes
    remain unchanged.
    """

    start_node_id: str

    timezone_source: Variant1SequenceTimezoneSource


class Variant2(TypedDict, total=False):
    schedule_timestamp: Required[float]
    """Unix timestamp in milliseconds.

    Required when schedule_type is scheduled; must be in the future.
    """

    schedule_type: Required[Literal["scheduled"]]

    campaign_contact_validation_config: Optional[Variant2CampaignContactValidationConfig]

    campaign_type: Literal["one_time", "always_on"]
    """one_time dials a fixed enrolled list and completes.

    always_on stays running and enrolls contacts as they are created or updated.
    """

    contact_source: Variant2ContactSource
    """Which contacts the campaign enrolls."""

    draft_step: Literal["contacts", "validation", "setup", "sequence", "review"]
    """Creation-wizard page the draft is parked on.

    A bookmark only - the server does not enforce step ordering.
    """

    name: str
    """Name of the campaign. Only used for your own reference."""

    number_config: Variant2NumberConfig
    """The numbers the campaign dials from, how it picks one, and how fast it dials.

    On update an omitted field is kept and null clears it.
    """

    sequence: Variant2Sequence
    """Sequence fields, all optional.

    Omitted fields stay unchanged, null clears an optional field.
    """


class Variant2CampaignContactValidationConfigDnc(TypedDict, total=False):
    """Do-not-call registry scrub scope."""

    federal: bool

    states: bool


class Variant2CampaignContactValidationConfigLineType(TypedDict, total=False):
    """Mobile is never filterable."""

    filter_landline: bool

    filter_voip: bool


class Variant2CampaignContactValidationConfigRnd(TypedDict, total=False):
    consent_age_days: Required[int]


class Variant2CampaignContactValidationConfig(TypedDict, total=False):
    additional_dedup: SequenceNotStr[str]
    """Extra contact fields to dedup on."""

    dnc: Variant2CampaignContactValidationConfigDnc
    """Do-not-call registry scrub scope."""

    internal_dnc: bool
    """Exclude contacts marked do not call in Retell Contacts."""

    line_type: Variant2CampaignContactValidationConfigLineType
    """Mobile is never filterable."""

    rnd: Variant2CampaignContactValidationConfigRnd

    tcpa: bool
    """Cross-check against TCPA litigation databases."""


class Variant2ContactSourceEnrollmentFilterContactID(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "sw", "ew", "co"]]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Required[Literal["string"]]

    value: Required[str]


class Variant2ContactSourceEnrollmentFilterContactTagIDs(TypedDict, total=False):
    """Match contacts that have any of the listed tag IDs."""

    op: Required[Literal["in"]]
    """in: value is one of the listed values"""

    type: Required[Literal["enum"]]

    value: Required[SequenceNotStr[str]]


class Variant2ContactSourceEnrollmentFilterCustomFieldStringFilter(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "sw", "ew", "co"]]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Required[Literal["string"]]

    value: Required[str]

    key: str
    """The field name to filter on."""


class Variant2ContactSourceEnrollmentFilterCustomFieldNumberFilter(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "gt", "ge", "lt", "le"]]
    """
    eq: equal, ne: not equal, gt: greater than, ge: greater than or equal, lt: less
    than, le: less than or equal
    """

    type: Required[Literal["number"]]

    value: Required[float]

    key: str
    """The field name to filter on."""


class Variant2ContactSourceEnrollmentFilterCustomFieldBooleanFilter(TypedDict, total=False):
    op: Required[Literal["eq"]]

    type: Required[Literal["boolean"]]

    value: Required[bool]

    key: str
    """The field name to filter on."""


class Variant2ContactSourceEnrollmentFilterCustomFieldRangeFilter(TypedDict, total=False):
    op: Required[Literal["bt"]]
    """bt: between"""

    type: Required[Literal["range"]]

    value: Required[Iterable[float]]
    """[lower_bound, upper_bound]"""

    key: str
    """The field name to filter on."""


class Variant2ContactSourceEnrollmentFilterCustomFieldEnumFilter(TypedDict, total=False):
    op: Required[Literal["in"]]
    """in: value is one of the listed values"""

    type: Required[Literal["enum"]]

    value: Required[SequenceNotStr[str]]

    key: str
    """The field name to filter on."""


class Variant2ContactSourceEnrollmentFilterCustomFieldPresentFilter(TypedDict, total=False):
    op: Required[Literal["pr", "np"]]
    """pr: present (has value), np: not present"""

    type: Required[Literal["present"]]

    key: str
    """The field name to filter on."""


Variant2ContactSourceEnrollmentFilterCustomField: TypeAlias = Union[
    Variant2ContactSourceEnrollmentFilterCustomFieldStringFilter,
    Variant2ContactSourceEnrollmentFilterCustomFieldNumberFilter,
    Variant2ContactSourceEnrollmentFilterCustomFieldBooleanFilter,
    Variant2ContactSourceEnrollmentFilterCustomFieldRangeFilter,
    Variant2ContactSourceEnrollmentFilterCustomFieldEnumFilter,
    Variant2ContactSourceEnrollmentFilterCustomFieldPresentFilter,
]


class Variant2ContactSourceEnrollmentFilterDoNotCall(TypedDict, total=False):
    op: Required[Literal["eq"]]

    type: Required[Literal["boolean"]]

    value: Required[bool]


class Variant2ContactSourceEnrollmentFilterExternalIDStringFilter(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "sw", "ew", "co"]]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Required[Literal["string"]]

    value: Required[str]


class Variant2ContactSourceEnrollmentFilterExternalIDPresentFilter(TypedDict, total=False):
    op: Required[Literal["pr", "np"]]
    """pr: present (has value), np: not present"""

    type: Required[Literal["present"]]


Variant2ContactSourceEnrollmentFilterExternalID: TypeAlias = Union[
    Variant2ContactSourceEnrollmentFilterExternalIDStringFilter,
    Variant2ContactSourceEnrollmentFilterExternalIDPresentFilter,
]


class Variant2ContactSourceEnrollmentFilterLastConversationTimestampNumberFilter(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "gt", "ge", "lt", "le"]]
    """
    eq: equal, ne: not equal, gt: greater than, ge: greater than or equal, lt: less
    than, le: less than or equal
    """

    type: Required[Literal["number"]]

    value: Required[float]


class Variant2ContactSourceEnrollmentFilterLastConversationTimestampRangeFilter(TypedDict, total=False):
    op: Required[Literal["bt"]]
    """bt: between"""

    type: Required[Literal["range"]]

    value: Required[Iterable[float]]
    """[lower_bound, upper_bound]"""


Variant2ContactSourceEnrollmentFilterLastConversationTimestamp: TypeAlias = Union[
    Variant2ContactSourceEnrollmentFilterLastConversationTimestampNumberFilter,
    Variant2ContactSourceEnrollmentFilterLastConversationTimestampRangeFilter,
]


class Variant2ContactSourceEnrollmentFilterPhoneNumber(TypedDict, total=False):
    op: Required[Literal["eq", "ne", "sw", "ew", "co"]]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Required[Literal["string"]]

    value: Required[str]


class Variant2ContactSourceEnrollmentFilter(TypedDict, total=False):
    """Contact filter, same shape as list-contacts filter_criteria.

    All keys optional and AND'd together.
    """

    contact_id: Variant2ContactSourceEnrollmentFilterContactID

    contact_tag_ids: Variant2ContactSourceEnrollmentFilterContactTagIDs
    """Match contacts that have any of the listed tag IDs."""

    custom_fields: Iterable[Variant2ContactSourceEnrollmentFilterCustomField]

    do_not_call: Variant2ContactSourceEnrollmentFilterDoNotCall

    external_id: Variant2ContactSourceEnrollmentFilterExternalID

    last_conversation_timestamp: Variant2ContactSourceEnrollmentFilterLastConversationTimestamp

    phone_number: Variant2ContactSourceEnrollmentFilterPhoneNumber


class Variant2ContactSourceExclusionFilterCampaignConnected(TypedDict, total=False):
    """
    Whether the number engaged with any step of the campaign on any channel: a person answered a call (voicemail excluded) or replied to a message.
    """

    op: Required[Literal["eq"]]

    type: Required[Literal["boolean"]]

    value: Required[bool]


class Variant2ContactSourceExclusionFilterCampaignContacted(TypedDict, total=False):
    """
    Whether any step of the campaign reached out to the number on any channel, answered or not.
    """

    op: Required[Literal["eq"]]

    type: Required[Literal["boolean"]]

    value: Required[bool]


class Variant2ContactSourceExclusionFilterCampaign(TypedDict, total=False):
    """
    Phone numbers enrolled in a campaign, optionally narrowed by whether the campaign contacted or connected with them. Conditions are connected with AND.
    """

    campaign_id: Required[str]

    connected: Variant2ContactSourceExclusionFilterCampaignConnected
    """
    Whether the number engaged with any step of the campaign on any channel: a
    person answered a call (voicemail excluded) or replied to a message.
    """

    contacted: Variant2ContactSourceExclusionFilterCampaignContacted
    """
    Whether any step of the campaign reached out to the number on any channel,
    answered or not.
    """


class Variant2ContactSourceExclusionFilterContactID(TypedDict, total=False):
    """Contacts de-selected from filter-driven enrollment, at most 1,000."""

    op: Required[Literal["in"]]
    """in: value is one of the listed values"""

    type: Required[Literal["enum"]]

    value: Required[object]


class Variant2ContactSourceExclusionFilter(TypedDict, total=False):
    """Contacts the campaign never enrolls, whatever enrollment_filter matches.

    Conditions are connected with OR.
    """

    campaign: Iterable[Variant2ContactSourceExclusionFilterCampaign]
    """Skip phone numbers matching any of these entries."""

    contact_id: Variant2ContactSourceExclusionFilterContactID
    """Contacts de-selected from filter-driven enrollment, at most 1,000."""


class Variant2ContactSource(TypedDict, total=False):
    """Which contacts the campaign enrolls."""

    enrollment_filter: Required[Optional[Variant2ContactSourceEnrollmentFilter]]
    """Contact filter, same shape as list-contacts filter_criteria.

    All keys optional and AND'd together.
    """

    type: Required[Literal["contact"]]

    exclusion_filter: Variant2ContactSourceExclusionFilter
    """Contacts the campaign never enrolls, whatever enrollment_filter matches.

    Conditions are connected with OR.
    """


class Variant2NumberConfigNumberAutoFillConfigCa(  # type: ignore[call-arg]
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


class Variant2NumberConfigNumberAutoFillConfigUs(  # type: ignore[call-arg]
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


class Variant2NumberConfigNumberAutoFillConfig(TypedDict, total=False):
    """
    Counts keyed by ISO 3166-1 alpha-2 country code, then by area code, regular, or toll_free. Only US and CA are supported. The counts total at most 3000 numbers.
    """

    ca: Annotated[Variant2NumberConfigNumberAutoFillConfigCa, PropertyInfo(alias="CA")]
    """Counts keyed by area code, regular, or toll_free.

    Area codes are digit strings, so leading zeros are preserved. Omit a selection
    that buys no numbers.
    """

    us: Annotated[Variant2NumberConfigNumberAutoFillConfigUs, PropertyInfo(alias="US")]
    """Counts keyed by area code, regular, or toll_free.

    Area codes are digit strings, so leading zeros are preserved. Omit a selection
    that buys no numbers.
    """


class Variant2NumberConfigNumberPoolCoverage(TypedDict, total=False):
    area_codes: Required[SequenceNotStr[str]]

    country: Required[str]


class Variant2NumberConfigNumberPool(TypedDict, total=False):
    coverage: Required[Iterable[Variant2NumberConfigNumberPoolCoverage]]
    """Countries and area codes this number serves."""

    others: bool
    """Whether this number also serves leads no coverage entry covers."""


class Variant2NumberConfig(TypedDict, total=False):
    """The numbers the campaign dials from, how it picks one, and how fast it dials.

    On update an omitted field is kept and null clears it.
    """

    max_concurrency: Optional[int]
    """Concurrent calls this campaign may hold.

    Absent means no per-campaign reservation and org limits apply.
    """

    max_cps_by_provider: Optional[Dict[str, float]]
    """Calls per second, keyed by telephony provider."""

    number_auto_fill_config: Optional[Variant2NumberConfigNumberAutoFillConfig]
    """
    Counts keyed by ISO 3166-1 alpha-2 country code, then by area code, regular, or
    toll_free. Only US and CA are supported. The counts total at most 3000 numbers.
    """

    number_pool: Optional[Dict[str, Variant2NumberConfigNumberPool]]
    """Source numbers to dial from, keyed by number.

    Every number must be owned by this organization. At most 3000 entries.
    """

    number_rotation_mode: Optional[Literal["round_robin", "local_presence"]]


class Variant2SequenceContactWindowExcludeHolidayDatesCampaignSequenceHolidayExclusion(TypedDict, total=False):
    dates: Required[Annotated[SequenceNotStr[Union[str, date]], PropertyInfo(format="iso8601")]]

    type: Required[Literal["static"]]


Variant2SequenceContactWindowExcludeHolidayDates: TypeAlias = Union[
    Variant2SequenceContactWindowExcludeHolidayDatesCampaignSequenceHolidayExclusion, Optional[object]
]


class Variant2SequenceContactWindowRule(TypedDict, total=False):
    """A window on one day of the week, from start to end in minutes after midnight.

    1440 is the end of the day, and start must be less than end.
    """

    day: Required[Literal["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]]
    """Day of week. Matches server-side DayOfWeek enum."""

    end: Required[int]

    start: Required[int]


class Variant2SequenceContactWindow(TypedDict, total=False):
    """When the sequence may reach a contact, in the contact's local time.

    In a sequence patch, omitted fields stay unchanged and null clears exclude_holiday_dates.
    """

    exclude_holiday_dates: Variant2SequenceContactWindowExcludeHolidayDates

    rules: Iterable[Variant2SequenceContactWindowRule]
    """Launch requires at least one rule."""


class Variant2SequenceGlobalOutcomeTransitionConditionCampaignSequencePromptCondition(TypedDict, total=False):
    prompt: Required[str]
    """Prompt condition text. Must be non-empty to launch."""

    type: Required[Literal["prompt"]]


class Variant2SequenceGlobalOutcomeTransitionConditionEquationConditionEquation(TypedDict, total=False):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class Variant2SequenceGlobalOutcomeTransitionConditionEquationCondition(TypedDict, total=False):
    equations: Required[Iterable[Variant2SequenceGlobalOutcomeTransitionConditionEquationConditionEquation]]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]


Variant2SequenceGlobalOutcomeTransitionCondition: TypeAlias = Union[
    Variant2SequenceGlobalOutcomeTransitionConditionCampaignSequencePromptCondition,
    Variant2SequenceGlobalOutcomeTransitionConditionEquationCondition,
]


class Variant2SequenceGlobalOutcomeContactFieldMapping(TypedDict, total=False):
    contact_field_name: Required[str]
    """Contact field to set.

    Any contact field except phone_number and contact_memory. do_not_call can only
    be set to true.
    """

    value: Required[Union[str, float, bool]]


class Variant2SequenceGlobalOutcome(TypedDict, total=False):
    destination_node_id: Required[str]
    """Target node id, or one of the exit sentinels "exit" / "successful-exit".

    A draft campaign may leave it empty or unresolved until launch.
    """

    name: Required[str]

    outcome_id: Required[str]

    transition_condition: Required[Variant2SequenceGlobalOutcomeTransitionCondition]

    contact_field_mapping: Iterable[Variant2SequenceGlobalOutcomeContactFieldMapping]

    delay_ms: float


class Variant2SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionPrompt(
    TypedDict, total=False
):
    text: Required[str]
    """
    The prompt used to generate the text to be spoken when the call is detected to
    be in voicemail.
    """

    type: Required[Literal["prompt"]]


class Variant2SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionStaticText(
    TypedDict, total=False
):
    text: Required[str]
    """The text to be spoken when the call is detected to be in voicemail."""

    type: Required[Literal["static_text"]]


class Variant2SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionHangup(
    TypedDict, total=False
):
    type: Required[Literal["hangup"]]


class Variant2SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionBridgeTransfer(
    TypedDict, total=False
):
    type: Required[Literal["bridge_transfer"]]


Variant2SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideAction: TypeAlias = Union[
    Variant2SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionPrompt,
    Variant2SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionStaticText,
    Variant2SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionHangup,
    Variant2SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionBridgeTransfer,
]


class Variant2SequenceNodesCampaignSequenceNodeAttemptVoicemailOverride(TypedDict, total=False):
    """Voice-only; ignored on sms nodes."""

    action: Required[Variant2SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideAction]

    detection_prompt: Optional[str]


class Variant2SequenceNodesCampaignSequenceNodeAttempt(TypedDict, total=False):
    delay_ms: Required[float]

    voicemail_override: Optional[Variant2SequenceNodesCampaignSequenceNodeAttemptVoicemailOverride]
    """Voice-only; ignored on sms nodes."""


class Variant2SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionCampaignSequencePromptCondition(
    TypedDict, total=False
):
    prompt: Required[str]
    """Prompt condition text. Must be non-empty to launch."""

    type: Required[Literal["prompt"]]


class Variant2SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationConditionEquation(
    TypedDict, total=False
):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class Variant2SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationCondition(TypedDict, total=False):
    equations: Required[
        Iterable[Variant2SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationConditionEquation]
    ]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]

    prompt: Literal["Else"]


class Variant2SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionUnionMember2(TypedDict, total=False):
    prompt: Required[Literal["Else"]]

    type: Required[Literal["prompt"]]


Variant2SequenceNodesCampaignSequenceNodeElseOutcomeTransitionCondition: TypeAlias = Union[
    Variant2SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionCampaignSequencePromptCondition,
    Variant2SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationCondition,
    Variant2SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionUnionMember2,
]


class Variant2SequenceNodesCampaignSequenceNodeElseOutcomeContactFieldMapping(TypedDict, total=False):
    contact_field_name: Required[str]
    """Contact field to set.

    Any contact field except phone_number and contact_memory. do_not_call can only
    be set to true.
    """

    value: Required[Union[str, float, bool]]


class Variant2SequenceNodesCampaignSequenceNodeElseOutcome(TypedDict, total=False):
    destination_node_id: Required[str]
    """Target node id, or one of the exit sentinels "exit" / "successful-exit".

    A draft campaign may leave it empty or unresolved until launch.
    """

    name: Required[str]

    outcome_id: Required[str]

    transition_condition: Required[Variant2SequenceNodesCampaignSequenceNodeElseOutcomeTransitionCondition]

    contact_field_mapping: Iterable[Variant2SequenceNodesCampaignSequenceNodeElseOutcomeContactFieldMapping]

    delay_ms: float


class Variant2SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionCampaignSequencePromptCondition(
    TypedDict, total=False
):
    prompt: Required[str]
    """Prompt condition text. Must be non-empty to launch."""

    type: Required[Literal["prompt"]]


class Variant2SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationConditionEquation(
    TypedDict, total=False
):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class Variant2SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationCondition(TypedDict, total=False):
    equations: Required[
        Iterable[Variant2SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationConditionEquation]
    ]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]


Variant2SequenceNodesCampaignSequenceNodeOutcomeTransitionCondition: TypeAlias = Union[
    Variant2SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionCampaignSequencePromptCondition,
    Variant2SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationCondition,
]


class Variant2SequenceNodesCampaignSequenceNodeOutcomeContactFieldMapping(TypedDict, total=False):
    contact_field_name: Required[str]
    """Contact field to set.

    Any contact field except phone_number and contact_memory. do_not_call can only
    be set to true.
    """

    value: Required[Union[str, float, bool]]


class Variant2SequenceNodesCampaignSequenceNodeOutcome(TypedDict, total=False):
    destination_node_id: Required[str]
    """Target node id, or one of the exit sentinels "exit" / "successful-exit".

    A draft campaign may leave it empty or unresolved until launch.
    """

    name: Required[str]

    outcome_id: Required[str]

    transition_condition: Required[Variant2SequenceNodesCampaignSequenceNodeOutcomeTransitionCondition]

    contact_field_mapping: Iterable[Variant2SequenceNodesCampaignSequenceNodeOutcomeContactFieldMapping]

    delay_ms: float


class Variant2SequenceNodesCampaignSequenceNodeInboundAgent(TypedDict, total=False):
    agent_id: Required[str]

    type: Required[Literal["const"]]

    version: Union[str, int]


class Variant2SequenceNodesCampaignSequenceNodeOutboundAgent(TypedDict, total=False):
    agent_id: Required[str]

    type: Required[Literal["const"]]

    version: Union[str, int]


class Variant2SequenceNodesCampaignSequenceNode(TypedDict, total=False):
    attempts: Required[Iterable[Variant2SequenceNodesCampaignSequenceNodeAttempt]]

    campaign_sequence_node_id: Required[str]

    else_outcome: Required[Variant2SequenceNodesCampaignSequenceNodeElseOutcome]

    name: Required[str]

    node_type: Required[Literal["phone_call", "sms"]]

    outcomes: Required[Iterable[Variant2SequenceNodesCampaignSequenceNodeOutcome]]

    inbound_agent: Variant2SequenceNodesCampaignSequenceNodeInboundAgent

    outbound_agent: Variant2SequenceNodesCampaignSequenceNodeOutboundAgent


Variant2SequenceNodes: TypeAlias = Union[Variant2SequenceNodesCampaignSequenceNode, Optional[object]]


class Variant2SequenceTimezoneSourceType(TypedDict, total=False):
    type: Required[Literal["auto_detect"]]


class Variant2SequenceTimezoneSourceUnionMember1(TypedDict, total=False):
    type: Required[Literal["dynamic_variable"]]

    variable_name: Required[str]


class Variant2SequenceTimezoneSourceUnionMember2(TypedDict, total=False):
    timezone: Required[str]

    type: Required[Literal["const"]]


Variant2SequenceTimezoneSource: TypeAlias = Union[
    Variant2SequenceTimezoneSourceType,
    Variant2SequenceTimezoneSourceUnionMember1,
    Variant2SequenceTimezoneSourceUnionMember2,
]


class Variant2Sequence(TypedDict, total=False):
    """Sequence fields, all optional.

    Omitted fields stay unchanged, null clears an optional field.
    """

    contact_window: Variant2SequenceContactWindow
    """When the sequence may reach a contact, in the contact's local time.

    In a sequence patch, omitted fields stay unchanged and null clears
    exclude_holiday_dates.
    """

    enable_callback: bool

    enable_double_dial: bool

    fallback_timezone: str

    global_outcomes: Iterable[Variant2SequenceGlobalOutcome]

    nodes: Dict[str, Variant2SequenceNodes]
    """Nodes keyed by campaign_sequence_node_id.

    A complete node replaces or adds that node, null deletes it, and omitted nodes
    remain unchanged.
    """

    start_node_id: str

    timezone_source: Variant2SequenceTimezoneSource


CampaignCreateParams: TypeAlias = Union[Variant0, Variant1, Variant2]
