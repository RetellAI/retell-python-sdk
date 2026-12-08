# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable, Optional
from datetime import date
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from .._types import FileTypes, SequenceNotStr
from .._utils import PropertyInfo

__all__ = [
    "CampaignUploadAndLaunchParams",
    "Campaign",
    "CampaignUnionMember0",
    "CampaignUnionMember0CampaignContactValidationConfig",
    "CampaignUnionMember0CampaignContactValidationConfigDnc",
    "CampaignUnionMember0CampaignContactValidationConfigLineType",
    "CampaignUnionMember0CampaignContactValidationConfigRnd",
    "CampaignUnionMember0ColumnMapping",
    "CampaignUnionMember0NumberConfig",
    "CampaignUnionMember0NumberConfigNumberAutoFillConfig",
    "CampaignUnionMember0NumberConfigNumberAutoFillConfigCa",
    "CampaignUnionMember0NumberConfigNumberAutoFillConfigUs",
    "CampaignUnionMember0NumberConfigNumberPool",
    "CampaignUnionMember0NumberConfigNumberPoolCoverage",
    "CampaignUnionMember0Sequence",
    "CampaignUnionMember0SequenceContactWindow",
    "CampaignUnionMember0SequenceContactWindowExcludeHolidayDates",
    "CampaignUnionMember0SequenceContactWindowExcludeHolidayDatesCampaignSequenceHolidayExclusion",
    "CampaignUnionMember0SequenceContactWindowRule",
    "CampaignUnionMember0SequenceGlobalOutcome",
    "CampaignUnionMember0SequenceGlobalOutcomeTransitionCondition",
    "CampaignUnionMember0SequenceGlobalOutcomeTransitionConditionCampaignSequencePromptCondition",
    "CampaignUnionMember0SequenceGlobalOutcomeTransitionConditionEquationCondition",
    "CampaignUnionMember0SequenceGlobalOutcomeTransitionConditionEquationConditionEquation",
    "CampaignUnionMember0SequenceGlobalOutcomeContactFieldMapping",
    "CampaignUnionMember0SequenceNodes",
    "CampaignUnionMember0SequenceNodesCampaignSequenceNode",
    "CampaignUnionMember0SequenceNodesCampaignSequenceNodeAttempt",
    "CampaignUnionMember0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverride",
    "CampaignUnionMember0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideAction",
    "CampaignUnionMember0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionPrompt",
    "CampaignUnionMember0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionStaticText",
    "CampaignUnionMember0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionHangup",
    "CampaignUnionMember0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionBridgeTransfer",
    "CampaignUnionMember0SequenceNodesCampaignSequenceNodeElseOutcome",
    "CampaignUnionMember0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionCondition",
    "CampaignUnionMember0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionCampaignSequencePromptCondition",
    "CampaignUnionMember0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationCondition",
    "CampaignUnionMember0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationConditionEquation",
    "CampaignUnionMember0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionUnionMember2",
    "CampaignUnionMember0SequenceNodesCampaignSequenceNodeElseOutcomeContactFieldMapping",
    "CampaignUnionMember0SequenceNodesCampaignSequenceNodeOutcome",
    "CampaignUnionMember0SequenceNodesCampaignSequenceNodeOutcomeTransitionCondition",
    "CampaignUnionMember0SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionCampaignSequencePromptCondition",
    "CampaignUnionMember0SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationCondition",
    "CampaignUnionMember0SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationConditionEquation",
    "CampaignUnionMember0SequenceNodesCampaignSequenceNodeOutcomeContactFieldMapping",
    "CampaignUnionMember0SequenceNodesCampaignSequenceNodeInboundAgent",
    "CampaignUnionMember0SequenceNodesCampaignSequenceNodeOutboundAgent",
    "CampaignUnionMember0SequenceTimezoneSource",
    "CampaignUnionMember0SequenceTimezoneSourceType",
    "CampaignUnionMember0SequenceTimezoneSourceUnionMember1",
    "CampaignUnionMember0SequenceTimezoneSourceUnionMember2",
    "CampaignUnionMember1",
    "CampaignUnionMember1CampaignContactValidationConfig",
    "CampaignUnionMember1CampaignContactValidationConfigDnc",
    "CampaignUnionMember1CampaignContactValidationConfigLineType",
    "CampaignUnionMember1CampaignContactValidationConfigRnd",
    "CampaignUnionMember1ColumnMapping",
    "CampaignUnionMember1NumberConfig",
    "CampaignUnionMember1NumberConfigNumberAutoFillConfig",
    "CampaignUnionMember1NumberConfigNumberAutoFillConfigCa",
    "CampaignUnionMember1NumberConfigNumberAutoFillConfigUs",
    "CampaignUnionMember1NumberConfigNumberPool",
    "CampaignUnionMember1NumberConfigNumberPoolCoverage",
    "CampaignUnionMember1Sequence",
    "CampaignUnionMember1SequenceContactWindow",
    "CampaignUnionMember1SequenceContactWindowExcludeHolidayDates",
    "CampaignUnionMember1SequenceContactWindowExcludeHolidayDatesCampaignSequenceHolidayExclusion",
    "CampaignUnionMember1SequenceContactWindowRule",
    "CampaignUnionMember1SequenceGlobalOutcome",
    "CampaignUnionMember1SequenceGlobalOutcomeTransitionCondition",
    "CampaignUnionMember1SequenceGlobalOutcomeTransitionConditionCampaignSequencePromptCondition",
    "CampaignUnionMember1SequenceGlobalOutcomeTransitionConditionEquationCondition",
    "CampaignUnionMember1SequenceGlobalOutcomeTransitionConditionEquationConditionEquation",
    "CampaignUnionMember1SequenceGlobalOutcomeContactFieldMapping",
    "CampaignUnionMember1SequenceNodes",
    "CampaignUnionMember1SequenceNodesCampaignSequenceNode",
    "CampaignUnionMember1SequenceNodesCampaignSequenceNodeAttempt",
    "CampaignUnionMember1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverride",
    "CampaignUnionMember1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideAction",
    "CampaignUnionMember1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionPrompt",
    "CampaignUnionMember1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionStaticText",
    "CampaignUnionMember1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionHangup",
    "CampaignUnionMember1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionBridgeTransfer",
    "CampaignUnionMember1SequenceNodesCampaignSequenceNodeElseOutcome",
    "CampaignUnionMember1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionCondition",
    "CampaignUnionMember1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionCampaignSequencePromptCondition",
    "CampaignUnionMember1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationCondition",
    "CampaignUnionMember1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationConditionEquation",
    "CampaignUnionMember1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionUnionMember2",
    "CampaignUnionMember1SequenceNodesCampaignSequenceNodeElseOutcomeContactFieldMapping",
    "CampaignUnionMember1SequenceNodesCampaignSequenceNodeOutcome",
    "CampaignUnionMember1SequenceNodesCampaignSequenceNodeOutcomeTransitionCondition",
    "CampaignUnionMember1SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionCampaignSequencePromptCondition",
    "CampaignUnionMember1SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationCondition",
    "CampaignUnionMember1SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationConditionEquation",
    "CampaignUnionMember1SequenceNodesCampaignSequenceNodeOutcomeContactFieldMapping",
    "CampaignUnionMember1SequenceNodesCampaignSequenceNodeInboundAgent",
    "CampaignUnionMember1SequenceNodesCampaignSequenceNodeOutboundAgent",
    "CampaignUnionMember1SequenceTimezoneSource",
    "CampaignUnionMember1SequenceTimezoneSourceType",
    "CampaignUnionMember1SequenceTimezoneSourceUnionMember1",
    "CampaignUnionMember1SequenceTimezoneSourceUnionMember2",
]


class CampaignUploadAndLaunchParams(TypedDict, total=False):
    campaign: Required[Campaign]
    """The campaign, as JSON.

    The create-campaign body without campaign_type and contact_source, plus the
    column mapping and the launch schedule. number_config needs number_pool and
    number_rotation_mode.
    """

    file: Required[FileTypes]
    """The CSV, with a header row."""


class CampaignUnionMember0CampaignContactValidationConfigDnc(TypedDict, total=False):
    """Do-not-call registry scrub scope."""

    federal: bool

    states: bool


class CampaignUnionMember0CampaignContactValidationConfigLineType(TypedDict, total=False):
    """Mobile is never filterable."""

    filter_landline: bool

    filter_voip: bool


class CampaignUnionMember0CampaignContactValidationConfigRnd(TypedDict, total=False):
    consent_age_days: Required[int]


class CampaignUnionMember0CampaignContactValidationConfig(TypedDict, total=False):
    additional_dedup: SequenceNotStr[str]
    """Extra contact fields to dedup on."""

    dnc: CampaignUnionMember0CampaignContactValidationConfigDnc
    """Do-not-call registry scrub scope."""

    internal_dnc: bool
    """Exclude contacts marked do not call in Retell Contacts."""

    line_type: CampaignUnionMember0CampaignContactValidationConfigLineType
    """Mobile is never filterable."""

    rnd: CampaignUnionMember0CampaignContactValidationConfigRnd

    tcpa: bool
    """Cross-check against TCPA litigation databases."""


class CampaignUnionMember0ColumnMapping(TypedDict, total=False):
    external_field_name: Required[str]
    """Field on the CRM's contact object to map to.

    A name that does not exist there surfaces as an error on the sync job rather
    than at configuration time.
    """

    field_name: Required[str]
    """Retell contact field, built-in or custom, to map.

    Types must be compatible with the CRM field on both sides of the sync.
    """


class CampaignUnionMember0NumberConfigNumberAutoFillConfigCa(  # type: ignore[call-arg]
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


class CampaignUnionMember0NumberConfigNumberAutoFillConfigUs(  # type: ignore[call-arg]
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


class CampaignUnionMember0NumberConfigNumberAutoFillConfig(TypedDict, total=False):
    """
    Counts keyed by ISO 3166-1 alpha-2 country code, then by area code, regular, or toll_free. Only US and CA are supported. The counts total at most 3000 numbers.
    """

    ca: Annotated[CampaignUnionMember0NumberConfigNumberAutoFillConfigCa, PropertyInfo(alias="CA")]
    """Counts keyed by area code, regular, or toll_free.

    Area codes are digit strings, so leading zeros are preserved. Omit a selection
    that buys no numbers.
    """

    us: Annotated[CampaignUnionMember0NumberConfigNumberAutoFillConfigUs, PropertyInfo(alias="US")]
    """Counts keyed by area code, regular, or toll_free.

    Area codes are digit strings, so leading zeros are preserved. Omit a selection
    that buys no numbers.
    """


class CampaignUnionMember0NumberConfigNumberPoolCoverage(TypedDict, total=False):
    area_codes: Required[SequenceNotStr[str]]

    country: Required[str]


class CampaignUnionMember0NumberConfigNumberPool(TypedDict, total=False):
    coverage: Required[Iterable[CampaignUnionMember0NumberConfigNumberPoolCoverage]]
    """Countries and area codes this number serves."""

    others: bool
    """Whether this number also serves leads no coverage entry covers."""


class CampaignUnionMember0NumberConfig(TypedDict, total=False):
    """The numbers the campaign dials from, how it picks one, and how fast it dials.

    On update an omitted field is kept and null clears it.
    """

    max_concurrency: Optional[int]
    """Concurrent calls this campaign may hold.

    Absent means no per-campaign reservation and org limits apply.
    """

    max_cps_by_provider: Optional[Dict[str, float]]
    """Calls per second, keyed by telephony provider."""

    number_auto_fill_config: Optional[CampaignUnionMember0NumberConfigNumberAutoFillConfig]
    """
    Counts keyed by ISO 3166-1 alpha-2 country code, then by area code, regular, or
    toll_free. Only US and CA are supported. The counts total at most 3000 numbers.
    """

    number_pool: Optional[Dict[str, CampaignUnionMember0NumberConfigNumberPool]]
    """Source numbers to dial from, keyed by number.

    Every number must be owned by this organization. At most 3000 entries.
    """

    number_rotation_mode: Optional[Literal["round_robin", "local_presence"]]


class CampaignUnionMember0SequenceContactWindowExcludeHolidayDatesCampaignSequenceHolidayExclusion(
    TypedDict, total=False
):
    dates: Required[Annotated[SequenceNotStr[Union[str, date]], PropertyInfo(format="iso8601")]]

    type: Required[Literal["static"]]


CampaignUnionMember0SequenceContactWindowExcludeHolidayDates: TypeAlias = Union[
    CampaignUnionMember0SequenceContactWindowExcludeHolidayDatesCampaignSequenceHolidayExclusion, Optional[object]
]


class CampaignUnionMember0SequenceContactWindowRule(TypedDict, total=False):
    """A window on one day of the week, from start to end in minutes after midnight.

    1440 is the end of the day, and start must be less than end.
    """

    day: Required[Literal["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]]
    """Day of week. Matches server-side DayOfWeek enum."""

    end: Required[int]

    start: Required[int]


class CampaignUnionMember0SequenceContactWindow(TypedDict, total=False):
    """When the sequence may reach a contact, in the contact's local time.

    In a sequence patch, omitted fields stay unchanged and null clears exclude_holiday_dates.
    """

    exclude_holiday_dates: CampaignUnionMember0SequenceContactWindowExcludeHolidayDates

    rules: Iterable[CampaignUnionMember0SequenceContactWindowRule]
    """Launch requires at least one rule."""


class CampaignUnionMember0SequenceGlobalOutcomeTransitionConditionCampaignSequencePromptCondition(
    TypedDict, total=False
):
    prompt: Required[str]
    """Prompt condition text. Must be non-empty to launch."""

    type: Required[Literal["prompt"]]


class CampaignUnionMember0SequenceGlobalOutcomeTransitionConditionEquationConditionEquation(TypedDict, total=False):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class CampaignUnionMember0SequenceGlobalOutcomeTransitionConditionEquationCondition(TypedDict, total=False):
    equations: Required[Iterable[CampaignUnionMember0SequenceGlobalOutcomeTransitionConditionEquationConditionEquation]]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]


CampaignUnionMember0SequenceGlobalOutcomeTransitionCondition: TypeAlias = Union[
    CampaignUnionMember0SequenceGlobalOutcomeTransitionConditionCampaignSequencePromptCondition,
    CampaignUnionMember0SequenceGlobalOutcomeTransitionConditionEquationCondition,
]


class CampaignUnionMember0SequenceGlobalOutcomeContactFieldMapping(TypedDict, total=False):
    contact_field_name: Required[str]
    """Contact field to set.

    Any contact field except phone_number and contact_memory. do_not_call can only
    be set to true.
    """

    value: Required[Union[str, float, bool]]


class CampaignUnionMember0SequenceGlobalOutcome(TypedDict, total=False):
    destination_node_id: Required[str]
    """Target node id, or one of the exit sentinels "exit" / "successful-exit".

    A draft campaign may leave it empty or unresolved until launch.
    """

    name: Required[str]

    outcome_id: Required[str]

    transition_condition: Required[CampaignUnionMember0SequenceGlobalOutcomeTransitionCondition]

    contact_field_mapping: Iterable[CampaignUnionMember0SequenceGlobalOutcomeContactFieldMapping]

    delay_ms: float


class CampaignUnionMember0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionPrompt(
    TypedDict, total=False
):
    text: Required[str]
    """
    The prompt used to generate the text to be spoken when the call is detected to
    be in voicemail.
    """

    type: Required[Literal["prompt"]]


class CampaignUnionMember0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionStaticText(
    TypedDict, total=False
):
    text: Required[str]
    """The text to be spoken when the call is detected to be in voicemail."""

    type: Required[Literal["static_text"]]


class CampaignUnionMember0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionHangup(
    TypedDict, total=False
):
    type: Required[Literal["hangup"]]


class CampaignUnionMember0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionBridgeTransfer(
    TypedDict, total=False
):
    type: Required[Literal["bridge_transfer"]]


CampaignUnionMember0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideAction: TypeAlias = Union[
    CampaignUnionMember0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionPrompt,
    CampaignUnionMember0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionStaticText,
    CampaignUnionMember0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionHangup,
    CampaignUnionMember0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionBridgeTransfer,
]


class CampaignUnionMember0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverride(TypedDict, total=False):
    """Voice-only; ignored on sms nodes."""

    action: Required[CampaignUnionMember0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideAction]

    detection_prompt: Optional[str]


class CampaignUnionMember0SequenceNodesCampaignSequenceNodeAttempt(TypedDict, total=False):
    delay_ms: Required[float]

    voicemail_override: Optional[CampaignUnionMember0SequenceNodesCampaignSequenceNodeAttemptVoicemailOverride]
    """Voice-only; ignored on sms nodes."""


class CampaignUnionMember0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionCampaignSequencePromptCondition(
    TypedDict, total=False
):
    prompt: Required[str]
    """Prompt condition text. Must be non-empty to launch."""

    type: Required[Literal["prompt"]]


class CampaignUnionMember0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationConditionEquation(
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


class CampaignUnionMember0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationCondition(
    TypedDict, total=False
):
    equations: Required[
        Iterable[
            CampaignUnionMember0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationConditionEquation
        ]
    ]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]

    prompt: Literal["Else"]


class CampaignUnionMember0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionUnionMember2(
    TypedDict, total=False
):
    prompt: Required[Literal["Else"]]

    type: Required[Literal["prompt"]]


CampaignUnionMember0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionCondition: TypeAlias = Union[
    CampaignUnionMember0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionCampaignSequencePromptCondition,
    CampaignUnionMember0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationCondition,
    CampaignUnionMember0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionUnionMember2,
]


class CampaignUnionMember0SequenceNodesCampaignSequenceNodeElseOutcomeContactFieldMapping(TypedDict, total=False):
    contact_field_name: Required[str]
    """Contact field to set.

    Any contact field except phone_number and contact_memory. do_not_call can only
    be set to true.
    """

    value: Required[Union[str, float, bool]]


class CampaignUnionMember0SequenceNodesCampaignSequenceNodeElseOutcome(TypedDict, total=False):
    destination_node_id: Required[str]
    """Target node id, or one of the exit sentinels "exit" / "successful-exit".

    A draft campaign may leave it empty or unresolved until launch.
    """

    name: Required[str]

    outcome_id: Required[str]

    transition_condition: Required[CampaignUnionMember0SequenceNodesCampaignSequenceNodeElseOutcomeTransitionCondition]

    contact_field_mapping: Iterable[CampaignUnionMember0SequenceNodesCampaignSequenceNodeElseOutcomeContactFieldMapping]

    delay_ms: float


class CampaignUnionMember0SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionCampaignSequencePromptCondition(
    TypedDict, total=False
):
    prompt: Required[str]
    """Prompt condition text. Must be non-empty to launch."""

    type: Required[Literal["prompt"]]


class CampaignUnionMember0SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationConditionEquation(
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


class CampaignUnionMember0SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationCondition(
    TypedDict, total=False
):
    equations: Required[
        Iterable[
            CampaignUnionMember0SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationConditionEquation
        ]
    ]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]


CampaignUnionMember0SequenceNodesCampaignSequenceNodeOutcomeTransitionCondition: TypeAlias = Union[
    CampaignUnionMember0SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionCampaignSequencePromptCondition,
    CampaignUnionMember0SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationCondition,
]


class CampaignUnionMember0SequenceNodesCampaignSequenceNodeOutcomeContactFieldMapping(TypedDict, total=False):
    contact_field_name: Required[str]
    """Contact field to set.

    Any contact field except phone_number and contact_memory. do_not_call can only
    be set to true.
    """

    value: Required[Union[str, float, bool]]


class CampaignUnionMember0SequenceNodesCampaignSequenceNodeOutcome(TypedDict, total=False):
    destination_node_id: Required[str]
    """Target node id, or one of the exit sentinels "exit" / "successful-exit".

    A draft campaign may leave it empty or unresolved until launch.
    """

    name: Required[str]

    outcome_id: Required[str]

    transition_condition: Required[CampaignUnionMember0SequenceNodesCampaignSequenceNodeOutcomeTransitionCondition]

    contact_field_mapping: Iterable[CampaignUnionMember0SequenceNodesCampaignSequenceNodeOutcomeContactFieldMapping]

    delay_ms: float


class CampaignUnionMember0SequenceNodesCampaignSequenceNodeInboundAgent(TypedDict, total=False):
    agent_id: Required[str]

    type: Required[Literal["const"]]

    version: Union[str, int]


class CampaignUnionMember0SequenceNodesCampaignSequenceNodeOutboundAgent(TypedDict, total=False):
    agent_id: Required[str]

    type: Required[Literal["const"]]

    version: Union[str, int]


class CampaignUnionMember0SequenceNodesCampaignSequenceNode(TypedDict, total=False):
    attempts: Required[Iterable[CampaignUnionMember0SequenceNodesCampaignSequenceNodeAttempt]]

    campaign_sequence_node_id: Required[str]

    else_outcome: Required[CampaignUnionMember0SequenceNodesCampaignSequenceNodeElseOutcome]

    name: Required[str]

    node_type: Required[Literal["phone_call", "sms"]]

    outcomes: Required[Iterable[CampaignUnionMember0SequenceNodesCampaignSequenceNodeOutcome]]

    inbound_agent: CampaignUnionMember0SequenceNodesCampaignSequenceNodeInboundAgent

    outbound_agent: CampaignUnionMember0SequenceNodesCampaignSequenceNodeOutboundAgent


CampaignUnionMember0SequenceNodes: TypeAlias = Union[
    CampaignUnionMember0SequenceNodesCampaignSequenceNode, Optional[object]
]


class CampaignUnionMember0SequenceTimezoneSourceType(TypedDict, total=False):
    type: Required[Literal["auto_detect"]]


class CampaignUnionMember0SequenceTimezoneSourceUnionMember1(TypedDict, total=False):
    type: Required[Literal["dynamic_variable"]]

    variable_name: Required[str]


class CampaignUnionMember0SequenceTimezoneSourceUnionMember2(TypedDict, total=False):
    timezone: Required[str]

    type: Required[Literal["const"]]


CampaignUnionMember0SequenceTimezoneSource: TypeAlias = Union[
    CampaignUnionMember0SequenceTimezoneSourceType,
    CampaignUnionMember0SequenceTimezoneSourceUnionMember1,
    CampaignUnionMember0SequenceTimezoneSourceUnionMember2,
]


class CampaignUnionMember0Sequence(TypedDict, total=False):
    """Sequence fields, all optional.

    Omitted fields stay unchanged, null clears an optional field.
    """

    contact_window: CampaignUnionMember0SequenceContactWindow
    """When the sequence may reach a contact, in the contact's local time.

    In a sequence patch, omitted fields stay unchanged and null clears
    exclude_holiday_dates.
    """

    enable_callback: bool

    enable_double_dial: bool

    fallback_timezone: str

    global_outcomes: Iterable[CampaignUnionMember0SequenceGlobalOutcome]

    nodes: Dict[str, CampaignUnionMember0SequenceNodes]
    """Nodes keyed by campaign_sequence_node_id.

    A complete node replaces or adds that node, null deletes it, and omitted nodes
    remain unchanged.
    """

    start_node_id: str

    timezone_source: CampaignUnionMember0SequenceTimezoneSource


class CampaignUnionMember0(TypedDict, total=False):
    campaign_contact_validation_config: Optional[CampaignUnionMember0CampaignContactValidationConfig]

    column_mapping: Iterable[CampaignUnionMember0ColumnMapping]
    """CSV headers mapped to contact fields.

    field_name is the contact field and external_field_name is the CSV header.
    Exactly one mapping must target phone_number. Unmapped columns become per-row
    dynamic variables.
    """

    default_country: str
    """Country for parsing phone numbers without a country code. Defaults to US."""

    name: str
    """Name of the campaign. Only used for your own reference."""

    number_config: CampaignUnionMember0NumberConfig
    """The numbers the campaign dials from, how it picks one, and how fast it dials.

    On update an omitted field is kept and null clears it.
    """

    schedule_timestamp: float
    """Unix timestamp in milliseconds.

    Required when schedule_type is scheduled; must be in the future.
    """

    schedule_type: Literal["now"]

    sequence: CampaignUnionMember0Sequence
    """Sequence fields, all optional.

    Omitted fields stay unchanged, null clears an optional field.
    """


class CampaignUnionMember1CampaignContactValidationConfigDnc(TypedDict, total=False):
    """Do-not-call registry scrub scope."""

    federal: bool

    states: bool


class CampaignUnionMember1CampaignContactValidationConfigLineType(TypedDict, total=False):
    """Mobile is never filterable."""

    filter_landline: bool

    filter_voip: bool


class CampaignUnionMember1CampaignContactValidationConfigRnd(TypedDict, total=False):
    consent_age_days: Required[int]


class CampaignUnionMember1CampaignContactValidationConfig(TypedDict, total=False):
    additional_dedup: SequenceNotStr[str]
    """Extra contact fields to dedup on."""

    dnc: CampaignUnionMember1CampaignContactValidationConfigDnc
    """Do-not-call registry scrub scope."""

    internal_dnc: bool
    """Exclude contacts marked do not call in Retell Contacts."""

    line_type: CampaignUnionMember1CampaignContactValidationConfigLineType
    """Mobile is never filterable."""

    rnd: CampaignUnionMember1CampaignContactValidationConfigRnd

    tcpa: bool
    """Cross-check against TCPA litigation databases."""


class CampaignUnionMember1ColumnMapping(TypedDict, total=False):
    external_field_name: Required[str]
    """Field on the CRM's contact object to map to.

    A name that does not exist there surfaces as an error on the sync job rather
    than at configuration time.
    """

    field_name: Required[str]
    """Retell contact field, built-in or custom, to map.

    Types must be compatible with the CRM field on both sides of the sync.
    """


class CampaignUnionMember1NumberConfigNumberAutoFillConfigCa(  # type: ignore[call-arg]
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


class CampaignUnionMember1NumberConfigNumberAutoFillConfigUs(  # type: ignore[call-arg]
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


class CampaignUnionMember1NumberConfigNumberAutoFillConfig(TypedDict, total=False):
    """
    Counts keyed by ISO 3166-1 alpha-2 country code, then by area code, regular, or toll_free. Only US and CA are supported. The counts total at most 3000 numbers.
    """

    ca: Annotated[CampaignUnionMember1NumberConfigNumberAutoFillConfigCa, PropertyInfo(alias="CA")]
    """Counts keyed by area code, regular, or toll_free.

    Area codes are digit strings, so leading zeros are preserved. Omit a selection
    that buys no numbers.
    """

    us: Annotated[CampaignUnionMember1NumberConfigNumberAutoFillConfigUs, PropertyInfo(alias="US")]
    """Counts keyed by area code, regular, or toll_free.

    Area codes are digit strings, so leading zeros are preserved. Omit a selection
    that buys no numbers.
    """


class CampaignUnionMember1NumberConfigNumberPoolCoverage(TypedDict, total=False):
    area_codes: Required[SequenceNotStr[str]]

    country: Required[str]


class CampaignUnionMember1NumberConfigNumberPool(TypedDict, total=False):
    coverage: Required[Iterable[CampaignUnionMember1NumberConfigNumberPoolCoverage]]
    """Countries and area codes this number serves."""

    others: bool
    """Whether this number also serves leads no coverage entry covers."""


class CampaignUnionMember1NumberConfig(TypedDict, total=False):
    """The numbers the campaign dials from, how it picks one, and how fast it dials.

    On update an omitted field is kept and null clears it.
    """

    max_concurrency: Optional[int]
    """Concurrent calls this campaign may hold.

    Absent means no per-campaign reservation and org limits apply.
    """

    max_cps_by_provider: Optional[Dict[str, float]]
    """Calls per second, keyed by telephony provider."""

    number_auto_fill_config: Optional[CampaignUnionMember1NumberConfigNumberAutoFillConfig]
    """
    Counts keyed by ISO 3166-1 alpha-2 country code, then by area code, regular, or
    toll_free. Only US and CA are supported. The counts total at most 3000 numbers.
    """

    number_pool: Optional[Dict[str, CampaignUnionMember1NumberConfigNumberPool]]
    """Source numbers to dial from, keyed by number.

    Every number must be owned by this organization. At most 3000 entries.
    """

    number_rotation_mode: Optional[Literal["round_robin", "local_presence"]]


class CampaignUnionMember1SequenceContactWindowExcludeHolidayDatesCampaignSequenceHolidayExclusion(
    TypedDict, total=False
):
    dates: Required[Annotated[SequenceNotStr[Union[str, date]], PropertyInfo(format="iso8601")]]

    type: Required[Literal["static"]]


CampaignUnionMember1SequenceContactWindowExcludeHolidayDates: TypeAlias = Union[
    CampaignUnionMember1SequenceContactWindowExcludeHolidayDatesCampaignSequenceHolidayExclusion, Optional[object]
]


class CampaignUnionMember1SequenceContactWindowRule(TypedDict, total=False):
    """A window on one day of the week, from start to end in minutes after midnight.

    1440 is the end of the day, and start must be less than end.
    """

    day: Required[Literal["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]]
    """Day of week. Matches server-side DayOfWeek enum."""

    end: Required[int]

    start: Required[int]


class CampaignUnionMember1SequenceContactWindow(TypedDict, total=False):
    """When the sequence may reach a contact, in the contact's local time.

    In a sequence patch, omitted fields stay unchanged and null clears exclude_holiday_dates.
    """

    exclude_holiday_dates: CampaignUnionMember1SequenceContactWindowExcludeHolidayDates

    rules: Iterable[CampaignUnionMember1SequenceContactWindowRule]
    """Launch requires at least one rule."""


class CampaignUnionMember1SequenceGlobalOutcomeTransitionConditionCampaignSequencePromptCondition(
    TypedDict, total=False
):
    prompt: Required[str]
    """Prompt condition text. Must be non-empty to launch."""

    type: Required[Literal["prompt"]]


class CampaignUnionMember1SequenceGlobalOutcomeTransitionConditionEquationConditionEquation(TypedDict, total=False):
    """Deterministic comparison of dynamic variables."""

    left: Required[str]
    """Left side of the equation"""

    operator: Required[Literal["==", "!=", ">", ">=", "<", "<=", "contains", "not_contains", "exists", "not_exist"]]

    right: str
    """Right side of the equation.

    The right side of the equation not required when "exists" or "not_exist" are
    selected.
    """


class CampaignUnionMember1SequenceGlobalOutcomeTransitionConditionEquationCondition(TypedDict, total=False):
    equations: Required[Iterable[CampaignUnionMember1SequenceGlobalOutcomeTransitionConditionEquationConditionEquation]]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]


CampaignUnionMember1SequenceGlobalOutcomeTransitionCondition: TypeAlias = Union[
    CampaignUnionMember1SequenceGlobalOutcomeTransitionConditionCampaignSequencePromptCondition,
    CampaignUnionMember1SequenceGlobalOutcomeTransitionConditionEquationCondition,
]


class CampaignUnionMember1SequenceGlobalOutcomeContactFieldMapping(TypedDict, total=False):
    contact_field_name: Required[str]
    """Contact field to set.

    Any contact field except phone_number and contact_memory. do_not_call can only
    be set to true.
    """

    value: Required[Union[str, float, bool]]


class CampaignUnionMember1SequenceGlobalOutcome(TypedDict, total=False):
    destination_node_id: Required[str]
    """Target node id, or one of the exit sentinels "exit" / "successful-exit".

    A draft campaign may leave it empty or unresolved until launch.
    """

    name: Required[str]

    outcome_id: Required[str]

    transition_condition: Required[CampaignUnionMember1SequenceGlobalOutcomeTransitionCondition]

    contact_field_mapping: Iterable[CampaignUnionMember1SequenceGlobalOutcomeContactFieldMapping]

    delay_ms: float


class CampaignUnionMember1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionPrompt(
    TypedDict, total=False
):
    text: Required[str]
    """
    The prompt used to generate the text to be spoken when the call is detected to
    be in voicemail.
    """

    type: Required[Literal["prompt"]]


class CampaignUnionMember1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionStaticText(
    TypedDict, total=False
):
    text: Required[str]
    """The text to be spoken when the call is detected to be in voicemail."""

    type: Required[Literal["static_text"]]


class CampaignUnionMember1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionHangup(
    TypedDict, total=False
):
    type: Required[Literal["hangup"]]


class CampaignUnionMember1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionBridgeTransfer(
    TypedDict, total=False
):
    type: Required[Literal["bridge_transfer"]]


CampaignUnionMember1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideAction: TypeAlias = Union[
    CampaignUnionMember1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionPrompt,
    CampaignUnionMember1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionStaticText,
    CampaignUnionMember1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionHangup,
    CampaignUnionMember1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideActionVoicemailActionBridgeTransfer,
]


class CampaignUnionMember1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverride(TypedDict, total=False):
    """Voice-only; ignored on sms nodes."""

    action: Required[CampaignUnionMember1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverrideAction]

    detection_prompt: Optional[str]


class CampaignUnionMember1SequenceNodesCampaignSequenceNodeAttempt(TypedDict, total=False):
    delay_ms: Required[float]

    voicemail_override: Optional[CampaignUnionMember1SequenceNodesCampaignSequenceNodeAttemptVoicemailOverride]
    """Voice-only; ignored on sms nodes."""


class CampaignUnionMember1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionCampaignSequencePromptCondition(
    TypedDict, total=False
):
    prompt: Required[str]
    """Prompt condition text. Must be non-empty to launch."""

    type: Required[Literal["prompt"]]


class CampaignUnionMember1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationConditionEquation(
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


class CampaignUnionMember1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationCondition(
    TypedDict, total=False
):
    equations: Required[
        Iterable[
            CampaignUnionMember1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationConditionEquation
        ]
    ]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]

    prompt: Literal["Else"]


class CampaignUnionMember1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionUnionMember2(
    TypedDict, total=False
):
    prompt: Required[Literal["Else"]]

    type: Required[Literal["prompt"]]


CampaignUnionMember1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionCondition: TypeAlias = Union[
    CampaignUnionMember1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionCampaignSequencePromptCondition,
    CampaignUnionMember1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionEquationCondition,
    CampaignUnionMember1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionConditionUnionMember2,
]


class CampaignUnionMember1SequenceNodesCampaignSequenceNodeElseOutcomeContactFieldMapping(TypedDict, total=False):
    contact_field_name: Required[str]
    """Contact field to set.

    Any contact field except phone_number and contact_memory. do_not_call can only
    be set to true.
    """

    value: Required[Union[str, float, bool]]


class CampaignUnionMember1SequenceNodesCampaignSequenceNodeElseOutcome(TypedDict, total=False):
    destination_node_id: Required[str]
    """Target node id, or one of the exit sentinels "exit" / "successful-exit".

    A draft campaign may leave it empty or unresolved until launch.
    """

    name: Required[str]

    outcome_id: Required[str]

    transition_condition: Required[CampaignUnionMember1SequenceNodesCampaignSequenceNodeElseOutcomeTransitionCondition]

    contact_field_mapping: Iterable[CampaignUnionMember1SequenceNodesCampaignSequenceNodeElseOutcomeContactFieldMapping]

    delay_ms: float


class CampaignUnionMember1SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionCampaignSequencePromptCondition(
    TypedDict, total=False
):
    prompt: Required[str]
    """Prompt condition text. Must be non-empty to launch."""

    type: Required[Literal["prompt"]]


class CampaignUnionMember1SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationConditionEquation(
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


class CampaignUnionMember1SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationCondition(
    TypedDict, total=False
):
    equations: Required[
        Iterable[
            CampaignUnionMember1SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationConditionEquation
        ]
    ]

    operator: Required[Literal["||", "&&"]]

    type: Required[Literal["equation"]]


CampaignUnionMember1SequenceNodesCampaignSequenceNodeOutcomeTransitionCondition: TypeAlias = Union[
    CampaignUnionMember1SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionCampaignSequencePromptCondition,
    CampaignUnionMember1SequenceNodesCampaignSequenceNodeOutcomeTransitionConditionEquationCondition,
]


class CampaignUnionMember1SequenceNodesCampaignSequenceNodeOutcomeContactFieldMapping(TypedDict, total=False):
    contact_field_name: Required[str]
    """Contact field to set.

    Any contact field except phone_number and contact_memory. do_not_call can only
    be set to true.
    """

    value: Required[Union[str, float, bool]]


class CampaignUnionMember1SequenceNodesCampaignSequenceNodeOutcome(TypedDict, total=False):
    destination_node_id: Required[str]
    """Target node id, or one of the exit sentinels "exit" / "successful-exit".

    A draft campaign may leave it empty or unresolved until launch.
    """

    name: Required[str]

    outcome_id: Required[str]

    transition_condition: Required[CampaignUnionMember1SequenceNodesCampaignSequenceNodeOutcomeTransitionCondition]

    contact_field_mapping: Iterable[CampaignUnionMember1SequenceNodesCampaignSequenceNodeOutcomeContactFieldMapping]

    delay_ms: float


class CampaignUnionMember1SequenceNodesCampaignSequenceNodeInboundAgent(TypedDict, total=False):
    agent_id: Required[str]

    type: Required[Literal["const"]]

    version: Union[str, int]


class CampaignUnionMember1SequenceNodesCampaignSequenceNodeOutboundAgent(TypedDict, total=False):
    agent_id: Required[str]

    type: Required[Literal["const"]]

    version: Union[str, int]


class CampaignUnionMember1SequenceNodesCampaignSequenceNode(TypedDict, total=False):
    attempts: Required[Iterable[CampaignUnionMember1SequenceNodesCampaignSequenceNodeAttempt]]

    campaign_sequence_node_id: Required[str]

    else_outcome: Required[CampaignUnionMember1SequenceNodesCampaignSequenceNodeElseOutcome]

    name: Required[str]

    node_type: Required[Literal["phone_call", "sms"]]

    outcomes: Required[Iterable[CampaignUnionMember1SequenceNodesCampaignSequenceNodeOutcome]]

    inbound_agent: CampaignUnionMember1SequenceNodesCampaignSequenceNodeInboundAgent

    outbound_agent: CampaignUnionMember1SequenceNodesCampaignSequenceNodeOutboundAgent


CampaignUnionMember1SequenceNodes: TypeAlias = Union[
    CampaignUnionMember1SequenceNodesCampaignSequenceNode, Optional[object]
]


class CampaignUnionMember1SequenceTimezoneSourceType(TypedDict, total=False):
    type: Required[Literal["auto_detect"]]


class CampaignUnionMember1SequenceTimezoneSourceUnionMember1(TypedDict, total=False):
    type: Required[Literal["dynamic_variable"]]

    variable_name: Required[str]


class CampaignUnionMember1SequenceTimezoneSourceUnionMember2(TypedDict, total=False):
    timezone: Required[str]

    type: Required[Literal["const"]]


CampaignUnionMember1SequenceTimezoneSource: TypeAlias = Union[
    CampaignUnionMember1SequenceTimezoneSourceType,
    CampaignUnionMember1SequenceTimezoneSourceUnionMember1,
    CampaignUnionMember1SequenceTimezoneSourceUnionMember2,
]


class CampaignUnionMember1Sequence(TypedDict, total=False):
    """Sequence fields, all optional.

    Omitted fields stay unchanged, null clears an optional field.
    """

    contact_window: CampaignUnionMember1SequenceContactWindow
    """When the sequence may reach a contact, in the contact's local time.

    In a sequence patch, omitted fields stay unchanged and null clears
    exclude_holiday_dates.
    """

    enable_callback: bool

    enable_double_dial: bool

    fallback_timezone: str

    global_outcomes: Iterable[CampaignUnionMember1SequenceGlobalOutcome]

    nodes: Dict[str, CampaignUnionMember1SequenceNodes]
    """Nodes keyed by campaign_sequence_node_id.

    A complete node replaces or adds that node, null deletes it, and omitted nodes
    remain unchanged.
    """

    start_node_id: str

    timezone_source: CampaignUnionMember1SequenceTimezoneSource


class CampaignUnionMember1(TypedDict, total=False):
    schedule_timestamp: Required[float]
    """Unix timestamp in milliseconds.

    Required when schedule_type is scheduled; must be in the future.
    """

    campaign_contact_validation_config: Optional[CampaignUnionMember1CampaignContactValidationConfig]

    column_mapping: Iterable[CampaignUnionMember1ColumnMapping]
    """CSV headers mapped to contact fields.

    field_name is the contact field and external_field_name is the CSV header.
    Exactly one mapping must target phone_number. Unmapped columns become per-row
    dynamic variables.
    """

    default_country: str
    """Country for parsing phone numbers without a country code. Defaults to US."""

    name: str
    """Name of the campaign. Only used for your own reference."""

    number_config: CampaignUnionMember1NumberConfig
    """The numbers the campaign dials from, how it picks one, and how fast it dials.

    On update an omitted field is kept and null clears it.
    """

    schedule_type: Literal["scheduled"]

    sequence: CampaignUnionMember1Sequence
    """Sequence fields, all optional.

    Omitted fields stay unchanged, null clears an optional field.
    """


Campaign: TypeAlias = Union[CampaignUnionMember0, CampaignUnionMember1]
