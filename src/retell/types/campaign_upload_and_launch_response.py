# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict, List, Union, Optional
from datetime import date
from typing_extensions import Literal, TypeAlias

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "CampaignUploadAndLaunchResponse",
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
    "SequenceNodesAttempt",
    "SequenceNodesAttemptVoicemailOverride",
    "SequenceNodesAttemptVoicemailOverrideAction",
    "SequenceNodesAttemptVoicemailOverrideActionVoicemailActionPrompt",
    "SequenceNodesAttemptVoicemailOverrideActionVoicemailActionStaticText",
    "SequenceNodesAttemptVoicemailOverrideActionVoicemailActionHangup",
    "SequenceNodesAttemptVoicemailOverrideActionVoicemailActionBridgeTransfer",
    "SequenceNodesElseOutcome",
    "SequenceNodesElseOutcomeTransitionCondition",
    "SequenceNodesElseOutcomeTransitionConditionCampaignSequencePromptCondition",
    "SequenceNodesElseOutcomeTransitionConditionEquationCondition",
    "SequenceNodesElseOutcomeTransitionConditionEquationConditionEquation",
    "SequenceNodesElseOutcomeTransitionConditionUnionMember2",
    "SequenceNodesElseOutcomeContactFieldMapping",
    "SequenceNodesOutcome",
    "SequenceNodesOutcomeTransitionCondition",
    "SequenceNodesOutcomeTransitionConditionCampaignSequencePromptCondition",
    "SequenceNodesOutcomeTransitionConditionEquationCondition",
    "SequenceNodesOutcomeTransitionConditionEquationConditionEquation",
    "SequenceNodesOutcomeContactFieldMapping",
    "SequenceNodesInboundAgent",
    "SequenceNodesOutboundAgent",
    "SequenceTimezoneSource",
    "SequenceTimezoneSourceType",
    "SequenceTimezoneSourceUnionMember1",
    "SequenceTimezoneSourceUnionMember2",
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
]


class SequenceContactWindowExcludeHolidayDatesCampaignSequenceHolidayExclusion(BaseModel):
    dates: List[date]

    type: Literal["static"]


SequenceContactWindowExcludeHolidayDates: TypeAlias = Union[
    SequenceContactWindowExcludeHolidayDatesCampaignSequenceHolidayExclusion, Optional[object]
]


class SequenceContactWindowRule(BaseModel):
    """A window on one day of the week, from start to end in minutes after midnight.

    1440 is the end of the day, and start must be less than end.
    """

    day: Literal["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    """Day of week. Matches server-side DayOfWeek enum."""

    end: int

    start: int


class SequenceContactWindow(BaseModel):
    """When the sequence may reach a contact, in the contact's local time.

    In a sequence patch, omitted fields stay unchanged and null clears exclude_holiday_dates.
    """

    exclude_holiday_dates: Optional[SequenceContactWindowExcludeHolidayDates] = None

    rules: Optional[List[SequenceContactWindowRule]] = None
    """Launch requires at least one rule."""


class SequenceGlobalOutcomeTransitionConditionCampaignSequencePromptCondition(BaseModel):
    prompt: str
    """Prompt condition text. Must be non-empty to launch."""

    type: Literal["prompt"]


class SequenceGlobalOutcomeTransitionConditionEquationConditionEquation(BaseModel):
    """Deterministic comparison of dynamic variables."""

    left: str
    """Left side of the equation"""

    operator: Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]

    right: Optional[str] = None
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class SequenceGlobalOutcomeTransitionConditionEquationCondition(BaseModel):
    equations: List[SequenceGlobalOutcomeTransitionConditionEquationConditionEquation]

    operator: Literal["||", "&&"]

    type: Literal["equation"]


SequenceGlobalOutcomeTransitionCondition: TypeAlias = Union[
    SequenceGlobalOutcomeTransitionConditionCampaignSequencePromptCondition,
    SequenceGlobalOutcomeTransitionConditionEquationCondition,
]


class SequenceGlobalOutcomeContactFieldMapping(BaseModel):
    contact_field_name: str
    """Contact field to set.

    Any contact field except phone_number and contact_memory. do_not_call can only
    be set to true.
    """

    value: Union[str, float, bool]


class SequenceGlobalOutcome(BaseModel):
    destination_node_id: str
    """Target node id, or one of the exit sentinels "exit" / "successful-exit".

    A draft campaign may leave it empty or unresolved until launch.
    """

    name: str

    outcome_id: str

    transition_condition: SequenceGlobalOutcomeTransitionCondition

    contact_field_mapping: Optional[List[SequenceGlobalOutcomeContactFieldMapping]] = None

    delay_ms: Optional[float] = None


class SequenceNodesAttemptVoicemailOverrideActionVoicemailActionPrompt(BaseModel):
    text: str
    """
    The prompt used to generate the text to be spoken when the call is detected to
    be in voicemail.
    """

    type: Literal["prompt"]


class SequenceNodesAttemptVoicemailOverrideActionVoicemailActionStaticText(BaseModel):
    text: str
    """The text to be spoken when the call is detected to be in voicemail."""

    type: Literal["static_text"]


class SequenceNodesAttemptVoicemailOverrideActionVoicemailActionHangup(BaseModel):
    type: Literal["hangup"]


class SequenceNodesAttemptVoicemailOverrideActionVoicemailActionBridgeTransfer(BaseModel):
    type: Literal["bridge_transfer"]


SequenceNodesAttemptVoicemailOverrideAction: TypeAlias = Union[
    SequenceNodesAttemptVoicemailOverrideActionVoicemailActionPrompt,
    SequenceNodesAttemptVoicemailOverrideActionVoicemailActionStaticText,
    SequenceNodesAttemptVoicemailOverrideActionVoicemailActionHangup,
    SequenceNodesAttemptVoicemailOverrideActionVoicemailActionBridgeTransfer,
]


class SequenceNodesAttemptVoicemailOverride(BaseModel):
    """Voice-only; ignored on sms nodes."""

    action: SequenceNodesAttemptVoicemailOverrideAction

    detection_prompt: Optional[str] = None


class SequenceNodesAttempt(BaseModel):
    delay_ms: float

    voicemail_override: Optional[SequenceNodesAttemptVoicemailOverride] = None
    """Voice-only; ignored on sms nodes."""


class SequenceNodesElseOutcomeTransitionConditionCampaignSequencePromptCondition(BaseModel):
    prompt: str
    """Prompt condition text. Must be non-empty to launch."""

    type: Literal["prompt"]


class SequenceNodesElseOutcomeTransitionConditionEquationConditionEquation(BaseModel):
    """Deterministic comparison of dynamic variables."""

    left: str
    """Left side of the equation"""

    operator: Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]

    right: Optional[str] = None
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class SequenceNodesElseOutcomeTransitionConditionEquationCondition(BaseModel):
    equations: List[SequenceNodesElseOutcomeTransitionConditionEquationConditionEquation]

    operator: Literal["||", "&&"]

    type: Literal["equation"]

    prompt: Optional[Literal["Else"]] = None


class SequenceNodesElseOutcomeTransitionConditionUnionMember2(BaseModel):
    prompt: Literal["Else"]

    type: Literal["prompt"]


SequenceNodesElseOutcomeTransitionCondition: TypeAlias = Union[
    SequenceNodesElseOutcomeTransitionConditionCampaignSequencePromptCondition,
    SequenceNodesElseOutcomeTransitionConditionEquationCondition,
    SequenceNodesElseOutcomeTransitionConditionUnionMember2,
]


class SequenceNodesElseOutcomeContactFieldMapping(BaseModel):
    contact_field_name: str
    """Contact field to set.

    Any contact field except phone_number and contact_memory. do_not_call can only
    be set to true.
    """

    value: Union[str, float, bool]


class SequenceNodesElseOutcome(BaseModel):
    destination_node_id: str
    """Target node id, or one of the exit sentinels "exit" / "successful-exit".

    A draft campaign may leave it empty or unresolved until launch.
    """

    name: str

    outcome_id: str

    transition_condition: SequenceNodesElseOutcomeTransitionCondition

    contact_field_mapping: Optional[List[SequenceNodesElseOutcomeContactFieldMapping]] = None

    delay_ms: Optional[float] = None


class SequenceNodesOutcomeTransitionConditionCampaignSequencePromptCondition(BaseModel):
    prompt: str
    """Prompt condition text. Must be non-empty to launch."""

    type: Literal["prompt"]


class SequenceNodesOutcomeTransitionConditionEquationConditionEquation(BaseModel):
    """Deterministic comparison of dynamic variables."""

    left: str
    """Left side of the equation"""

    operator: Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]

    right: Optional[str] = None
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class SequenceNodesOutcomeTransitionConditionEquationCondition(BaseModel):
    equations: List[SequenceNodesOutcomeTransitionConditionEquationConditionEquation]

    operator: Literal["||", "&&"]

    type: Literal["equation"]


SequenceNodesOutcomeTransitionCondition: TypeAlias = Union[
    SequenceNodesOutcomeTransitionConditionCampaignSequencePromptCondition,
    SequenceNodesOutcomeTransitionConditionEquationCondition,
]


class SequenceNodesOutcomeContactFieldMapping(BaseModel):
    contact_field_name: str
    """Contact field to set.

    Any contact field except phone_number and contact_memory. do_not_call can only
    be set to true.
    """

    value: Union[str, float, bool]


class SequenceNodesOutcome(BaseModel):
    destination_node_id: str
    """Target node id, or one of the exit sentinels "exit" / "successful-exit".

    A draft campaign may leave it empty or unresolved until launch.
    """

    name: str

    outcome_id: str

    transition_condition: SequenceNodesOutcomeTransitionCondition

    contact_field_mapping: Optional[List[SequenceNodesOutcomeContactFieldMapping]] = None

    delay_ms: Optional[float] = None


class SequenceNodesInboundAgent(BaseModel):
    agent_id: str

    type: Literal["const"]

    version: Union[str, int, None] = None


class SequenceNodesOutboundAgent(BaseModel):
    agent_id: str

    type: Literal["const"]

    version: Union[str, int, None] = None


class SequenceNodes(BaseModel):
    attempts: List[SequenceNodesAttempt]

    campaign_sequence_node_id: str

    else_outcome: SequenceNodesElseOutcome

    name: str

    node_type: Literal["phone_call", "sms"]

    outcomes: List[SequenceNodesOutcome]

    inbound_agent: Optional[SequenceNodesInboundAgent] = None

    outbound_agent: Optional[SequenceNodesOutboundAgent] = None


class SequenceTimezoneSourceType(BaseModel):
    type: Literal["auto_detect"]


class SequenceTimezoneSourceUnionMember1(BaseModel):
    type: Literal["dynamic_variable"]

    variable_name: str


class SequenceTimezoneSourceUnionMember2(BaseModel):
    timezone: str

    type: Literal["const"]


SequenceTimezoneSource: TypeAlias = Union[
    SequenceTimezoneSourceType, SequenceTimezoneSourceUnionMember1, SequenceTimezoneSourceUnionMember2
]


class Sequence(BaseModel):
    campaign_sequence_id: Optional[str] = None
    """The same value as the owning campaign's campaign_id."""

    contact_window: Optional[SequenceContactWindow] = None
    """When the sequence may reach a contact, in the contact's local time.

    In a sequence patch, omitted fields stay unchanged and null clears
    exclude_holiday_dates.
    """

    created_timestamp: Optional[int] = None

    enable_callback: Optional[bool] = None

    enable_double_dial: Optional[bool] = None

    fallback_timezone: Optional[str] = None

    global_outcomes: Optional[List[SequenceGlobalOutcome]] = None
    """Outcomes evaluated on every node."""

    nodes: Optional[Dict[str, SequenceNodes]] = None
    """Nodes keyed by campaign_sequence_node_id."""

    org_id: Optional[str] = None

    start_node_id: Optional[str] = None

    timezone_source: Optional[SequenceTimezoneSource] = None

    user_modified_timestamp: Optional[int] = None


class CampaignContactValidationConfigDnc(BaseModel):
    """Do-not-call registry scrub scope."""

    federal: Optional[bool] = None

    states: Optional[bool] = None


class CampaignContactValidationConfigLineType(BaseModel):
    """Mobile is never filterable."""

    filter_landline: Optional[bool] = None

    filter_voip: Optional[bool] = None


class CampaignContactValidationConfigRnd(BaseModel):
    consent_age_days: int


class CampaignContactValidationConfig(BaseModel):
    additional_dedup: Optional[List[str]] = None
    """Extra contact fields to dedup on."""

    dnc: Optional[CampaignContactValidationConfigDnc] = None
    """Do-not-call registry scrub scope."""

    internal_dnc: Optional[bool] = None
    """Exclude contacts marked do not call in Retell Contacts."""

    line_type: Optional[CampaignContactValidationConfigLineType] = None
    """Mobile is never filterable."""

    rnd: Optional[CampaignContactValidationConfigRnd] = None

    tcpa: Optional[bool] = None
    """Cross-check against TCPA litigation databases."""


class ContactSourceEnrollmentFilterContactID(BaseModel):
    op: Literal["eq", "ne", "sw", "ew", "co"]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Literal["string"]

    value: str


class ContactSourceEnrollmentFilterContactTagIDs(BaseModel):
    """Match contacts that have any of the listed tag IDs."""

    op: Literal["in"]
    """in: value is one of the listed values"""

    type: Literal["enum"]

    value: List[str]


class ContactSourceEnrollmentFilterCustomFieldStringFilter(BaseModel):
    op: Literal["eq", "ne", "sw", "ew", "co"]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Literal["string"]

    value: str

    key: Optional[str] = None
    """The field name to filter on."""


class ContactSourceEnrollmentFilterCustomFieldNumberFilter(BaseModel):
    op: Literal["eq", "ne", "gt", "ge", "lt", "le"]
    """
    eq: equal, ne: not equal, gt: greater than, ge: greater than or equal, lt: less
    than, le: less than or equal
    """

    type: Literal["number"]

    value: float

    key: Optional[str] = None
    """The field name to filter on."""


class ContactSourceEnrollmentFilterCustomFieldBooleanFilter(BaseModel):
    op: Literal["eq"]

    type: Literal["boolean"]

    value: bool

    key: Optional[str] = None
    """The field name to filter on."""


class ContactSourceEnrollmentFilterCustomFieldRangeFilter(BaseModel):
    op: Literal["bt"]
    """bt: between"""

    type: Literal["range"]

    value: List[float]
    """[lower_bound, upper_bound]"""

    key: Optional[str] = None
    """The field name to filter on."""


class ContactSourceEnrollmentFilterCustomFieldEnumFilter(BaseModel):
    op: Literal["in"]
    """in: value is one of the listed values"""

    type: Literal["enum"]

    value: List[str]

    key: Optional[str] = None
    """The field name to filter on."""


class ContactSourceEnrollmentFilterCustomFieldPresentFilter(BaseModel):
    op: Literal["pr", "np"]
    """pr: present (has value), np: not present"""

    type: Literal["present"]

    key: Optional[str] = None
    """The field name to filter on."""


ContactSourceEnrollmentFilterCustomField: TypeAlias = Union[
    ContactSourceEnrollmentFilterCustomFieldStringFilter,
    ContactSourceEnrollmentFilterCustomFieldNumberFilter,
    ContactSourceEnrollmentFilterCustomFieldBooleanFilter,
    ContactSourceEnrollmentFilterCustomFieldRangeFilter,
    ContactSourceEnrollmentFilterCustomFieldEnumFilter,
    ContactSourceEnrollmentFilterCustomFieldPresentFilter,
]


class ContactSourceEnrollmentFilterDoNotCall(BaseModel):
    op: Literal["eq"]

    type: Literal["boolean"]

    value: bool


class ContactSourceEnrollmentFilterExternalIDStringFilter(BaseModel):
    op: Literal["eq", "ne", "sw", "ew", "co"]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Literal["string"]

    value: str


class ContactSourceEnrollmentFilterExternalIDPresentFilter(BaseModel):
    op: Literal["pr", "np"]
    """pr: present (has value), np: not present"""

    type: Literal["present"]


ContactSourceEnrollmentFilterExternalID: TypeAlias = Union[
    ContactSourceEnrollmentFilterExternalIDStringFilter, ContactSourceEnrollmentFilterExternalIDPresentFilter
]


class ContactSourceEnrollmentFilterLastConversationTimestampNumberFilter(BaseModel):
    op: Literal["eq", "ne", "gt", "ge", "lt", "le"]
    """
    eq: equal, ne: not equal, gt: greater than, ge: greater than or equal, lt: less
    than, le: less than or equal
    """

    type: Literal["number"]

    value: float


class ContactSourceEnrollmentFilterLastConversationTimestampRangeFilter(BaseModel):
    op: Literal["bt"]
    """bt: between"""

    type: Literal["range"]

    value: List[float]
    """[lower_bound, upper_bound]"""


ContactSourceEnrollmentFilterLastConversationTimestamp: TypeAlias = Union[
    ContactSourceEnrollmentFilterLastConversationTimestampNumberFilter,
    ContactSourceEnrollmentFilterLastConversationTimestampRangeFilter,
]


class ContactSourceEnrollmentFilterPhoneNumber(BaseModel):
    op: Literal["eq", "ne", "sw", "ew", "co"]
    """eq: equal, ne: not equal, sw: starts with, ew: ends with, co: contains"""

    type: Literal["string"]

    value: str


class ContactSourceEnrollmentFilter(BaseModel):
    """Contact filter, same shape as list-contacts filter_criteria.

    All keys optional and AND'd together.
    """

    contact_id: Optional[ContactSourceEnrollmentFilterContactID] = None

    contact_tag_ids: Optional[ContactSourceEnrollmentFilterContactTagIDs] = None
    """Match contacts that have any of the listed tag IDs."""

    custom_fields: Optional[List[ContactSourceEnrollmentFilterCustomField]] = None

    do_not_call: Optional[ContactSourceEnrollmentFilterDoNotCall] = None

    external_id: Optional[ContactSourceEnrollmentFilterExternalID] = None

    last_conversation_timestamp: Optional[ContactSourceEnrollmentFilterLastConversationTimestamp] = None

    phone_number: Optional[ContactSourceEnrollmentFilterPhoneNumber] = None


class ContactSourceExclusionFilterCampaignConnected(BaseModel):
    """
    Whether the number engaged with any step of the campaign on any channel: a person answered a call (voicemail excluded) or replied to a message.
    """

    op: Literal["eq"]

    type: Literal["boolean"]

    value: bool


class ContactSourceExclusionFilterCampaignContacted(BaseModel):
    """
    Whether any step of the campaign reached out to the number on any channel, answered or not.
    """

    op: Literal["eq"]

    type: Literal["boolean"]

    value: bool


class ContactSourceExclusionFilterCampaign(BaseModel):
    """
    Phone numbers enrolled in a campaign, optionally narrowed by whether the campaign contacted or connected with them. Conditions are connected with AND.
    """

    campaign_id: str

    connected: Optional[ContactSourceExclusionFilterCampaignConnected] = None
    """
    Whether the number engaged with any step of the campaign on any channel: a
    person answered a call (voicemail excluded) or replied to a message.
    """

    contacted: Optional[ContactSourceExclusionFilterCampaignContacted] = None
    """
    Whether any step of the campaign reached out to the number on any channel,
    answered or not.
    """


class ContactSourceExclusionFilterContactID(BaseModel):
    """Contacts de-selected from filter-driven enrollment, at most 1,000."""

    op: Literal["in"]
    """in: value is one of the listed values"""

    type: Literal["enum"]

    value: object


class ContactSourceExclusionFilter(BaseModel):
    """Contacts the campaign never enrolls, whatever enrollment_filter matches.

    Conditions are connected with OR.
    """

    campaign: Optional[List[ContactSourceExclusionFilterCampaign]] = None
    """Skip phone numbers matching any of these entries."""

    contact_id: Optional[ContactSourceExclusionFilterContactID] = None
    """Contacts de-selected from filter-driven enrollment, at most 1,000."""


class ContactSource(BaseModel):
    """Which contacts the campaign enrolls."""

    enrollment_filter: Optional[ContactSourceEnrollmentFilter] = None
    """Contact filter, same shape as list-contacts filter_criteria.

    All keys optional and AND'd together.
    """

    type: Literal["contact"]

    exclusion_filter: Optional[ContactSourceExclusionFilter] = None
    """Contacts the campaign never enrolls, whatever enrollment_filter matches.

    Conditions are connected with OR.
    """


class NumberConfigNumberAutoFillConfigCa(BaseModel):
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


class NumberConfigNumberAutoFillConfigUs(BaseModel):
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


class NumberConfigNumberAutoFillConfig(BaseModel):
    """
    Counts keyed by ISO 3166-1 alpha-2 country code, then by area code, regular, or toll_free. Only US and CA are supported. The counts total at most 3000 numbers.
    """

    ca: Optional[NumberConfigNumberAutoFillConfigCa] = FieldInfo(alias="CA", default=None)
    """Counts keyed by area code, regular, or toll_free.

    Area codes are digit strings, so leading zeros are preserved. Omit a selection
    that buys no numbers.
    """

    us: Optional[NumberConfigNumberAutoFillConfigUs] = FieldInfo(alias="US", default=None)
    """Counts keyed by area code, regular, or toll_free.

    Area codes are digit strings, so leading zeros are preserved. Omit a selection
    that buys no numbers.
    """


class NumberConfigNumberPoolCoverage(BaseModel):
    area_codes: List[str]

    country: str


class NumberConfigNumberPool(BaseModel):
    coverage: List[NumberConfigNumberPoolCoverage]
    """Countries and area codes this number serves."""

    others: Optional[bool] = None
    """Whether this number also serves leads no coverage entry covers."""


class NumberConfig(BaseModel):
    """The numbers the campaign dials from, how it picks one, and how fast it dials.

    On update an omitted field is kept and null clears it.
    """

    max_concurrency: Optional[int] = None
    """Concurrent calls this campaign may hold.

    Absent means no per-campaign reservation and org limits apply.
    """

    max_cps_by_provider: Optional[Dict[str, float]] = None
    """Calls per second, keyed by telephony provider."""

    number_auto_fill_config: Optional[NumberConfigNumberAutoFillConfig] = None
    """
    Counts keyed by ISO 3166-1 alpha-2 country code, then by area code, regular, or
    toll_free. Only US and CA are supported. The counts total at most 3000 numbers.
    """

    number_pool: Optional[Dict[str, NumberConfigNumberPool]] = None
    """Source numbers to dial from, keyed by number.

    Every number must be owned by this organization. At most 3000 entries.
    """

    number_rotation_mode: Optional[Literal["round_robin", "local_presence"]] = None


class CampaignUploadAndLaunchResponse(BaseModel):
    """
    A campaign with its sequence, as create-campaign, get-campaign and update-campaign return it. list-campaign returns CampaignResponse.
    """

    campaign_id: str
    """Unique id of the campaign."""

    campaign_type: Literal["one_time", "always_on"]

    created_timestamp: float

    name: str
    """Name of the campaign."""

    sequence: Sequence

    status: Literal["draft", "launching", "scheduled", "running", "paused", "stopped", "completed"]
    """
    launching lasts from launch until enrollment ends, when the campaign becomes
    running or scheduled. stopped and completed are terminal. Re-running a campaign
    means duplicating it.
    """

    user_modified_timestamp: float

    campaign_contact_validation_config: Optional[CampaignContactValidationConfig] = None

    contact_source: Optional[ContactSource] = None
    """Which contacts the campaign enrolls."""

    draft_step: Optional[Literal["contacts", "validation", "setup", "sequence", "review"]] = None
    """Creation-wizard page the draft is parked on.

    Present only while status is draft, and only a bookmark - the server does not
    enforce step ordering.
    """

    number_config: Optional[NumberConfig] = None
    """The numbers the campaign dials from, how it picks one, and how fast it dials.

    On update an omitted field is kept and null clears it.
    """

    scheduled_timestamp: Optional[float] = None
    """When the campaign is armed to start, as a Unix timestamp in milliseconds.

    Written once by launch, so it is absent while the campaign is a draft.
    """
