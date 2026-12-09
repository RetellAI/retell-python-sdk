# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["LlmRetrieveParams"]


class LlmRetrieveParams(TypedDict, total=False):
    version: int
    """
    Retell LLM version to retrieve, such as the `version` in an agent's
    `response_engine`. Defaults to the latest version.
    """
