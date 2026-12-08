# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, Required, TypeAlias, TypedDict

__all__ = ["CampaignLaunchParams", "Variant0", "Variant1"]


class Variant0(TypedDict, total=False):
    schedule_timestamp: float
    """Unix timestamp in milliseconds.

    Required when schedule_type is scheduled; must be in the future.
    """

    schedule_type: Literal["now"]


class Variant1(TypedDict, total=False):
    schedule_timestamp: Required[float]
    """Unix timestamp in milliseconds.

    Required when schedule_type is scheduled; must be in the future.
    """

    schedule_type: Literal["scheduled"]


CampaignLaunchParams: TypeAlias = Union[Variant0, Variant1]
