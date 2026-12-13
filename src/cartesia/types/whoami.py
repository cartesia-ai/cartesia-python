# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["Whoami"]


class Whoami(BaseModel):
    """The organization and API key a request authenticates with."""

    key_description: str
    """Description set when the key was created."""

    key_id: str
    """Stable identifier for the API key. Safe to expose."""

    key_type: Literal["standard", "admin"]
    """Which kind of API key authenticated the request."""

    org_id: str
    """ID of the organization the key belongs to."""

    org_name: str
    """Display name of the organization."""
