# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union
from typing_extensions import Required, TypedDict

__all__ = ["ChatCreateSMSChatParams"]


class ChatCreateSMSChatParams(TypedDict, total=False):
    from_number: Required[str]
    """The phone number to send SMS from in E.164 format.

    Must be a number purchased from Retell or imported to Retell with SMS
    capability.
    """

    to_number: Required[str]
    """The phone number to send SMS to in E.164 format"""

    honor_internal_dnc: bool
    """
    If true, the chat is rejected with a 400 error when the contact for to_number is
    marked do_not_call. The check is skipped when the organization has opted out of
    contacts. If omitted, the default value is false.
    """

    metadata: object
    """An arbitrary object for storage purpose only.

    You can put anything here like your internal customer id associated with the
    chat. Not used for processing. You can later get this field from the chat
    object.
    """

    override_agent_id: str
    """For this particular chat, override the agent used with this agent id.

    This does not bind the agent to this number, this is for one time override.
    """

    override_agent_version: Union[str, int]
    """For this particular chat, override the agent version used with this version.

    This does not bind the agent version to this number, this is for one time
    override.
    """

    retell_llm_dynamic_variables: Dict[str, str]
    """
    Add optional dynamic variables in key value pairs of string that injects into
    your Response Engine prompt and tool description. Only applicable for Response
    Engine.
    """
