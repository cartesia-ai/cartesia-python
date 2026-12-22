# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["ManagedWebhookTestResult"]


class ManagedWebhookTestResult(BaseModel):
    id: str
    """The test event's `webhook-id` header."""

    attempted_at: Optional[datetime] = None
    """When the delivery attempt started, or null if no attempt was made."""

    created_at: datetime
    """An RFC 3339 / ISO 8601 date-time string with timezone (e.g.

    `2025-04-16T12:34:56.789Z`).
    """

    duration_ms: Optional[int] = None
    """
    Duration of the delivery attempt in milliseconds, or null if no attempt was
    made.
    """

    error: Optional[str] = None
    """Why the delivery attempt failed.

    Null if delivery succeeded or no attempt was made.
    """

    response_body: Optional[str] = None
    """The first 1 KiB of the endpoint's response body, or null when it didn't answer."""

    status: Literal["delivered", "failed"]
    """`delivered` if the endpoint returned a 2xx status, `failed` otherwise."""

    status_code: Optional[int] = None
    """The HTTP status the endpoint answered with, or null when it didn't answer."""

    webhook_id: str
    """Unique identifier for the webhook"""
