# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Literal, Required, TypedDict

__all__ = ["TrafficAllocationUpdateParams", "Target"]


class TrafficAllocationUpdateParams(TypedDict, total=False):
    targets: Required[Iterable[Target]]
    """One to five unique versions whose percentages total exactly 100."""

    assignment_strategy: Literal["sticky_by_caller", "random_per_call"]
    """How Cartesia assigns phone calls to version targets.

    `sticky_by_caller` keeps an external phone number on the same version while the
    traffic split stays the same. It uses the caller number for inbound calls and
    the destination number for outbound calls. `random_per_call` assigns each new
    phone call separately. Web calls that use traffic allocation are always assigned
    per call, so this setting does not affect them.
    """


class Target(TypedDict, total=False):
    percentage: Required[float]
    """The percentage of new calls assigned to this version."""

    version_id: Required[str]
    """The ID of an immutable version of this agent."""
