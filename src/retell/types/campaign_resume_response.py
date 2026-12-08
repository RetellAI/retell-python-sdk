# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["CampaignResumeResponse"]


class CampaignResumeResponse(BaseModel):
    campaign_id: Optional[str] = None

    status: Optional[Literal["running", "scheduled"]] = None
