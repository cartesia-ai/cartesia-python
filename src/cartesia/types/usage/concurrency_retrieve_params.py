# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import datetime
from typing_extensions import Required, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["ConcurrencyRetrieveParams"]


class ConcurrencyRetrieveParams(TypedDict, total=False):
    end_ts: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """End of the time window, as an RFC 3339 datetime (with timezone).

    Buckets that start before this time are returned. Must be after `start_ts`, and
    `start_ts` to `end_ts` cannot span more than 31 days.
    """

    start_ts: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """Start of the time window, as an RFC 3339 datetime (with timezone).

    Buckets that start at or after this time are returned. History is kept for 31
    days, so buckets older than that aren't returned.
    """
