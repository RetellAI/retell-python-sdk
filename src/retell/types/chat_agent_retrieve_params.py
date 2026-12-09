# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import TypedDict

__all__ = ["ChatAgentRetrieveParams"]


class ChatAgentRetrieveParams(TypedDict, total=False):
    version: Union[str, int]
    """Chat agent version to retrieve.

    Accepts a version number from list-agent-versions, `latest`, `latest_published`
    or a version tag. Defaults to the latest version.
    """
