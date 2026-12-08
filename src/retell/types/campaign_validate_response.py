# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from .._models import BaseModel

__all__ = ["CampaignValidateResponse"]


class CampaignValidateResponse(BaseModel):
    problems: List[str]
    """Reasons launch-campaign would reject this campaign.

    Empty when the campaign is ready to launch.
    """
