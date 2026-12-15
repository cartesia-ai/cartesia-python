# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel
from .pronunciation_dict_item import PronunciationDictItem

__all__ = ["PronunciationDict"]


class PronunciationDict(BaseModel):
    """A dictionary of text-to-pronunciation mappings"""

    id: str
    """Unique identifier for the pronunciation dictionary"""

    access: Literal["private", "public"]
    """Who can use the resource.

    `private` means only the owner can use the resource. `public` means everyone can
    use the resource.
    """

    created_at: str
    """ISO 8601 timestamp of when the dictionary was created"""

    description: str
    """Description of the pronunciation dictionary"""

    is_owner: bool
    """Whether your organization owns the pronunciation dictionary"""

    items: List[PronunciationDictItem]
    """List of text-to-pronunciation mappings"""

    name: str
    """Name of the pronunciation dictionary"""

    pinned: bool
    """Whether this dictionary is pinned for the user"""

    updated_at: str
    """ISO 8601 timestamp of when the dictionary was last updated"""

    visibility: Literal["owner", "all"]
    """When the resource is returned by the list endpoint.

    `owner` means the resource appears for the owner only. `all` means the resource
    appears for all users.
    """

    item_count: Optional[int] = None
    """Total number of entries in the dictionary"""
