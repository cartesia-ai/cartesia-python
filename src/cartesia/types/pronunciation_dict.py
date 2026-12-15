# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List
from typing_extensions import Literal

from .._models import BaseModel
from .pronunciation_dict_item import PronunciationDictItem

__all__ = ["PronunciationDict"]


class PronunciationDict(BaseModel):
    """A dictionary of text-to-alias mappings"""

    id: str
    """Unique identifier for the pronunciation dictionary"""

    access: Literal["private", "public"]
    """Who can use the resource.

    `private` means only the owner can use the resource. `public` means everyone can
    use the resource.
    """

    created_at: str
    """ISO 8601 timestamp of when the dictionary was created"""

    items: List[PronunciationDictItem]
    """List of text-to-pronunciation mappings"""

    name: str
    """Name of the pronunciation dictionary"""

    owner_id: str
    """ID of the user who owns this dictionary"""

    pinned: bool
    """Whether this dictionary is pinned for the user"""

    visibility: Literal["owner", "all"]
    """When the resource is returned by the list endpoint.

    `owner` means the resource appears for the owner only. `all` means the resource
    appears for all users.
    """
