# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ..._models import BaseModel
from .managed_webhook import ManagedWebhook

__all__ = ["ManagedWebhookListResponse"]


class ManagedWebhookListResponse(BaseModel):
    data: List[ManagedWebhook]
    """The requested page of results"""

    has_more: bool
    """Whether more results are available after this page"""

    next_page: Optional[str] = None
    """An ID to pass as `starting_after` to get the next page of data"""
