# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["PronunciationDictItem"]


class PronunciationDictItem(BaseModel):
    """A pronunciation dictionary item mapping text to a custom pronunciation"""

    pronunciation: str
    """A phonetic representation or text to be said in place of the original text"""

    text: str
    """The original text to be replaced"""

    case_sensitive: Optional[bool] = None
    """Present only when true.

    Omitted means false: match every capitalization of `text` (Sonic 3.6). When
    true, keep existing matching: lowercase keys also match sentence-start
    capitalization (`cat`/`Cat`, not `CAT`).
    """
