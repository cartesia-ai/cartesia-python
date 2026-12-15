# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Literal, Required, TypedDict

from .pronunciation_dict_item_param import PronunciationDictItemParam

__all__ = ["PronunciationDictCreateParams"]


class PronunciationDictCreateParams(TypedDict, total=False):
    name: Required[str]
    """Name for the new pronunciation dictionary"""

    access: Literal["private", "public"]
    """Who can use the dictionary.

    `public` lets any Cartesia user with the dictionary ID use it. `private`
    restricts it to your organization.
    """

    items: Optional[Iterable[PronunciationDictItemParam]]
    """Optional initial list of pronunciation mappings"""
