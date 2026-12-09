# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["TrafficAllocation", "Target"]


class Target(BaseModel):
    percentage: float
    """The percentage of new calls assigned to this version."""

    version_id: str
    """The ID of an immutable version of this agent."""


class TrafficAllocation(BaseModel):
    id: str
    """The unique ID of this immutable allocation revision."""

    agent_id: str
    """The agent whose calls use this allocation."""

    assignment_strategy: Literal["sticky_by_caller", "random_per_call"]
    """How Cartesia assigns phone calls to version targets.

    `sticky_by_caller` keeps an external phone number on the same version while the
    traffic split stays the same. It uses the caller number for inbound calls and
    the destination number for outbound calls. `random_per_call` assigns each new
    phone call separately. Web calls that use traffic allocation are always assigned
    per call, so this setting does not affect them.
    """

    created_at: datetime
    """When this allocation revision was created."""

    created_by: str
    """ID of the user or API key that created this allocation revision."""

    revision: int
    """The agent's monotonically increasing allocation revision."""

    targets: List[Target]
    """Version targets in deterministic routing order.

    An empty list marks a cleared revision in allocation history.
    """
