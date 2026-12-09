# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

__all__ = ["ManagedWebhookCreateParams"]


class ManagedWebhookCreateParams(TypedDict, total=False):
    url: Required[str]
    """Public HTTPS endpoint on port 443 that receives the webhook's requests.

    Embedded credentials are not allowed.
    """

    name: Optional[str]
    """Name shown for the webhook. A blank name is stored as `null`."""
