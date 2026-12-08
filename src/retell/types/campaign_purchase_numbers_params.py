# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["CampaignPurchaseNumbersParams"]


class CampaignPurchaseNumbersParams(TypedDict, total=False):
    number_provider: Required[Literal["twilio", "telnyx"]]
    """The provider to buy every number from."""
