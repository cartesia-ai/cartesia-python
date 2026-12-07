# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["ManagedWebhookUpdateParams"]


class ManagedWebhookUpdateParams(TypedDict, total=False):
    disabled: bool
    """Whether the webhook is disabled. A disabled webhook receives no requests."""

    name: Optional[str]
    """Name shown for the webhook. A blank name is stored as `null`."""

    url: str
    """Public HTTPS endpoint on port 443 that receives the webhook's requests.

    Embedded credentials are not allowed.
    """
