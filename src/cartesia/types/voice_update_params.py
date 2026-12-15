# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, TypedDict

from .voice_accent_param import VoiceAccentParam
from .gender_presentation import GenderPresentation

__all__ = ["VoiceUpdateParams"]


class VoiceUpdateParams(TypedDict, total=False):
    accent: Optional[VoiceAccentParam]
    """Catalog accent id from GET /accents (for example `southern-us` or `parisian`).

    Display names are rejected on this API version. The SDK lists the accents it was
    generated with; newer ids from GET /accents are accepted too.
    """

    access: Literal["private", "public"]
    """Who can use the voice.

    `public` lets any Cartesia user with the voice ID use it. `private` restricts it
    to your organization.
    """

    description: str
    """The description of the voice."""

    gender: Optional[GenderPresentation]

    name: str
    """The name of the voice."""
