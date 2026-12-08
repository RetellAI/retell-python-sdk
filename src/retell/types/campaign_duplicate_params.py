# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

__all__ = ["CampaignDuplicateParams"]


class CampaignDuplicateParams(TypedDict, total=False):
    mode: Literal["settings_only", "settings_and_contacts", "settings_and_uncontacted_contacts"]
    """What the copy takes besides settings.

    `settings_only` starts the contacts step empty. `settings_and_contacts` also
    keeps the contact selection. `settings_and_uncontacted_contacts` excludes
    numbers has been called or texted in the previous campaign.
    """
