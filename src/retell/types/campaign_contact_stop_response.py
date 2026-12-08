# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["CampaignContactStopResponse"]


class CampaignContactStopResponse(BaseModel):
    campaign_contact_id: str

    stage: Literal["stopped"]
