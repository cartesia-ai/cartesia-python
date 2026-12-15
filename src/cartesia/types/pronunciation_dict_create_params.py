# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Literal, Required, TypedDict

__all__ = ["PronunciationDictCreateParams", "Item"]


class PronunciationDictCreateParams(TypedDict, total=False):
    name: Required[str]
    """Name for the new pronunciation dictionary"""

    access: Literal["private", "public"]
    """Who can use the dictionary.

    `public` lets any Cartesia user with the dictionary ID use it. `private`
    restricts it to your organization.
    """

    description: str
    """Description of the pronunciation dictionary"""

    items: Optional[Iterable[Item]]
    """Optional initial list of pronunciation mappings"""


class Item(TypedDict, total=False):
    """A text-to-pronunciation mapping to add to a dictionary"""

    pronunciation: Required[str]
    """A phonetic representation or text to be said in place of the original text"""

    text: Required[str]
    """The original text to be replaced"""

    case_sensitive: bool
    """
    When omitted or true (default), keep existing matching: lowercase keys also
    match sentence-start capitalization (`cat`/`Cat`, not `CAT`). When false, match
    every capitalization of `text` (Sonic 3.6).
    """
