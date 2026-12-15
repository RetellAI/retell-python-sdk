# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = [
    "PhoneNumberResponse",
    "InboundAgent",
    "InboundSMSAgent",
    "OutboundAgent",
    "OutboundSMSAgent",
    "SipOutboundTrunkConfig",
]


class InboundAgent(BaseModel):
    agent_id: str
    """Id of the agent to bind.

    Voice agents go in `inbound_agents` and `outbound_agents`, chat agents in
    `inbound_sms_agents` and `outbound_sms_agents`.
    """

    weight: float
    """The weight of the agent.

    When used in a list of agents, the total weights must add up to 1.
    """

    agent_version: Union[str, int, None] = None
    """Agent version reference.

    Supports a numeric version (for example 3) or a tag/environment name (for
    example "prod"). The string "latest" resolves to the most recently created
    version (the largest version number), and "latest_published" resolves to the
    most recently published version. When a tag is provided, resolution uses that
    exact tag assignment (including its dynamic variables). If the tag exists but is
    currently unassigned, it resolves to latest. When a numeric version, latest, or
    latest_published is provided, resolution applies dynamic variables from the
    preferred tag for that resolved version (most recently assigned), if any.
    """


class InboundSMSAgent(BaseModel):
    agent_id: str
    """Id of the agent to bind.

    Voice agents go in `inbound_agents` and `outbound_agents`, chat agents in
    `inbound_sms_agents` and `outbound_sms_agents`.
    """

    weight: float
    """The weight of the agent.

    When used in a list of agents, the total weights must add up to 1.
    """

    agent_version: Union[str, int, None] = None
    """Agent version reference.

    Supports a numeric version (for example 3) or a tag/environment name (for
    example "prod"). The string "latest" resolves to the most recently created
    version (the largest version number), and "latest_published" resolves to the
    most recently published version. When a tag is provided, resolution uses that
    exact tag assignment (including its dynamic variables). If the tag exists but is
    currently unassigned, it resolves to latest. When a numeric version, latest, or
    latest_published is provided, resolution applies dynamic variables from the
    preferred tag for that resolved version (most recently assigned), if any.
    """


class OutboundAgent(BaseModel):
    agent_id: str
    """Id of the agent to bind.

    Voice agents go in `inbound_agents` and `outbound_agents`, chat agents in
    `inbound_sms_agents` and `outbound_sms_agents`.
    """

    weight: float
    """The weight of the agent.

    When used in a list of agents, the total weights must add up to 1.
    """

    agent_version: Union[str, int, None] = None
    """Agent version reference.

    Supports a numeric version (for example 3) or a tag/environment name (for
    example "prod"). The string "latest" resolves to the most recently created
    version (the largest version number), and "latest_published" resolves to the
    most recently published version. When a tag is provided, resolution uses that
    exact tag assignment (including its dynamic variables). If the tag exists but is
    currently unassigned, it resolves to latest. When a numeric version, latest, or
    latest_published is provided, resolution applies dynamic variables from the
    preferred tag for that resolved version (most recently assigned), if any.
    """


class OutboundSMSAgent(BaseModel):
    agent_id: str
    """Id of the agent to bind.

    Voice agents go in `inbound_agents` and `outbound_agents`, chat agents in
    `inbound_sms_agents` and `outbound_sms_agents`.
    """

    weight: float
    """The weight of the agent.

    When used in a list of agents, the total weights must add up to 1.
    """

    agent_version: Union[str, int, None] = None
    """Agent version reference.

    Supports a numeric version (for example 3) or a tag/environment name (for
    example "prod"). The string "latest" resolves to the most recently created
    version (the largest version number), and "latest_published" resolves to the
    most recently published version. When a tag is provided, resolution uses that
    exact tag assignment (including its dynamic variables). If the tag exists but is
    currently unassigned, it resolves to latest. When a numeric version, latest, or
    latest_published is provided, resolution applies dynamic variables from the
    preferred tag for that resolved version (most recently assigned), if any.
    """


class SipOutboundTrunkConfig(BaseModel):
    auth_username: Optional[str] = None
    """The username used for authenticating the SIP trunk for the phone number."""

    codecs: Optional[List[str]] = None
    """
    SIP codec preferences for custom phone numbers and enterprise Bandwidth phone
    numbers, used for inbound and outbound gateway calls. Include AMR-WB first to
    prefer HD Voice, with standard codecs after it for fallback. Retell-managed
    Twilio and Telnyx phone numbers do not support this setting. An empty list uses
    the gateway's default codecs. Codec names are extensible and are not limited to
    the examples.
    """

    termination_uri: Optional[str] = None
    """The termination URI for the SIP trunk for the phone number."""

    transport: Optional[str] = None
    """Outbound transport protocol for the SIP trunk for the phone number.

    Valid values are "TLS", "TCP" and "UDP". Default is "TCP".
    """


class PhoneNumberResponse(BaseModel):
    custom_sms_enabled: bool
    """Whether the number has a custom SMS configuration."""

    last_modification_timestamp: int
    """Last modification timestamp (milliseconds since epoch).

    Either the time of last update or creation if no updates available.
    """

    phone_number: str
    """
    E.164 format of the number (+country code, then number with no space, no special
    characters), used as the unique identifier for phone number APIs.
    """

    phone_number_type: Literal["retell-twilio", "retell-telnyx", "retell-bandwidth", "custom"]
    """Type of the phone number."""

    allowed_inbound_country_list: Optional[List[str]] = None
    """List of ISO 3166-1 alpha-2 country codes from which inbound calls are allowed.

    If not set or empty, calls from all countries are allowed.
    """

    allowed_outbound_country_list: Optional[List[str]] = None
    """List of ISO 3166-1 alpha-2 country codes to which outbound calls are allowed.

    If not set or empty, calls to all countries are allowed.
    """

    area_code: Optional[int] = None
    """Area code of the number to obtain.

    Format is a 3 digit integer. Currently only supports US area code.
    """

    fallback_number: Optional[str] = None
    """
    When inbound call concurrency is reached and a slot does not free up after
    extended ringing, the call will fall back to this number. Can be either a Retell
    phone number or an external number. Cannot be the same as this phone number, and
    cannot be a number that already has its own fallback configured (prevents nested
    forwarding).
    """

    inbound_agents: Optional[List[InboundAgent]] = None
    """Inbound agents to bind to the number with weights.

    If set and non-empty, one agent will be picked randomly for each inbound call,
    with probability proportional to the weight. Total weights must add up to 1.
    """

    inbound_fallback_enabled: Optional[bool] = None
    """Whether inbound fallback is enabled for this phone number.

    When enabled, inbound calls are transferred to the fallback number.
    """

    inbound_sms_agents: Optional[List[InboundSMSAgent]] = None
    """Inbound SMS agents to bind to the number with weights.

    If set and non-empty, one agent will be picked randomly for each inbound SMS,
    with probability proportional to the weight. Total weights must add up to 1.
    """

    inbound_sms_webhook_url: Optional[str] = None
    """
    If set, Retell will send a webhook for inbound SMS, where you can override the
    agent ID, set dynamic variables, reject the SMS, and configure other fields
    specific to that chat. Includes chat_inbound.chat_id for deduplication across
    HTTP retries. Early setup failures may not create a chat history record.
    """

    inbound_webhook_url: Optional[str] = None
    """
    If set, Retell will send a webhook for inbound calls, where you can override the
    agent ID, set dynamic variables, reject the call, and configure other fields
    specific to that call. Includes call_inbound.call_id for deduplication across
    HTTP retries. Early setup failures may not create a call history record.
    """

    nickname: Optional[str] = None
    """Nickname of the number. This is for your reference only."""

    outbound_agents: Optional[List[OutboundAgent]] = None
    """Outbound agents to bind to the number with weights.

    If set and non-empty, one agent will be picked randomly for each outbound call,
    with probability proportional to the weight. Total weights must add up to 1.
    """

    outbound_sms_agents: Optional[List[OutboundSMSAgent]] = None
    """Outbound SMS agents to bind to the number with weights.

    If set and non-empty, one agent will be picked randomly for each outbound SMS,
    with probability proportional to the weight. Total weights must add up to 1.
    """

    phone_number_pretty: Optional[str] = None
    """Pretty printed phone number, provided for your reference."""

    sip_outbound_trunk_config: Optional[SipOutboundTrunkConfig] = None

    sms_enabled: Optional[bool] = None
    """
    Whether the number can send SMS, through a custom SMS configuration or an
    approved A2P application. Returned only by `GET` and `POST`
    `/v2/list-phone-numbers`.
    """

    spam_check_enabled: Optional[bool] = None
    """Whether this number is enrolled in daily spam testing."""

    spam_status: Optional[Literal["clean", "spam"]] = None
    """Latest spam test result for this number.

    Absent until the first vendor result arrives.
    """
