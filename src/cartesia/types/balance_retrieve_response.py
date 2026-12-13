# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from datetime import datetime

from .._models import BaseModel

__all__ = ["BalanceRetrieveResponse"]


class BalanceRetrieveResponse(BaseModel):
    as_of: datetime
    """When the balance was read."""

    remaining_agent_cents: int
    """Voice agent balance remaining, in US cents.

    `4210` is $42.10. Can be negative when calls run past the balance.
    """

    remaining_credits: int
    """Model credits remaining."""
