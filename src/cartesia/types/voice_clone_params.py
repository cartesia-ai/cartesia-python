# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, Required, TypedDict

from .._types import FileTypes
from .voice_accent_param import VoiceAccentParam
from .supported_language_param import SupportedLanguageParam

__all__ = ["VoiceCloneParams"]


class VoiceCloneParams(TypedDict, total=False):
    clip: Required[FileTypes]

    language: Required[SupportedLanguageParam]
    """The language of the voice."""

    name: Required[str]
    """The name of the voice."""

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

    base_voice_id: Optional[str]
    """Deprecated. The API ignores this field."""

    description: Optional[str]
    """A description for the voice."""
