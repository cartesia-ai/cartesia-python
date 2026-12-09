# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["TrafficAllocationListParams"]


class TrafficAllocationListParams(TypedDict, total=False):
    ending_before: str
    """The allocation ID before which to end the page.

    Cannot be combined with `starting_after`.
    """

    limit: int
    """The number of allocation revisions to return, from 1 to 100."""

    starting_after: str
    """The allocation ID after which to start the page."""
