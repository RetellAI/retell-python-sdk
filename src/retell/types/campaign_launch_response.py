# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["CampaignLaunchResponse"]


class CampaignLaunchResponse(BaseModel):
    campaign_id: Optional[str] = None
