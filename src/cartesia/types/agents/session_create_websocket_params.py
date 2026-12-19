# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Optional
from typing_extensions import Literal, TypedDict

from ..._types import SequenceNotStr
from ..emotion import Emotion

__all__ = [
    "SessionCreateWebsocketParams",
    "ConfigOverrides",
    "ConfigOverridesAudio",
    "ConfigOverridesAudioInput",
    "ConfigOverridesAudioOutput",
    "ConfigOverridesLanguage",
    "ConfigOverridesLanguagePresets",
]


class SessionCreateWebsocketParams(TypedDict, total=False):
    config_overrides: ConfigOverrides
    """Override a managed agent's settings for this call.

    Only the fields listed here can be overridden. Omitted fields inherit their
    values from the selected agent version.
    """

    dynamic_variables: Dict[str, Union[str, float, bool]]
    """Trusted values that Cartesia stores on the call and supplies to the agent."""


class ConfigOverridesAudioInput(TypedDict, total=False):
    noise_suppression: Literal["off", "auto", "max"]
    """Noise suppression applied to incoming audio during this call.

    Use `off` to disable it, `auto` for the default level, or `max` for stronger
    suppression.
    """


class ConfigOverridesAudioOutput(TypedDict, total=False):
    emotion: Optional[Emotion]
    """The primary emotions are `neutral`, `calm`, `angry`, `content`, `sad`, `scared`.

    For more options, see
    [Prompting Sonic-3](https://docs.cartesia.ai/build-with-cartesia/sonic-3/volume-speed-emotion#emotion-controls-beta).
    """

    speed: Optional[float]
    """Speech speed multiplier from `0.6` to `1.5`.

    Set to `null` to use the default speed.
    """

    voice_id: str
    """ID of the voice used for agent speech during this call."""


class ConfigOverridesAudio(TypedDict, total=False):
    input: ConfigOverridesAudioInput

    output: ConfigOverridesAudioOutput


class ConfigOverridesLanguagePresets(TypedDict, total=False):
    initial_message: str
    """
    Message the agent says first when this call starts in this language, in place of
    the top-level `initial_message`, including one set in these overrides. Set it to
    `""` for no introduction, so the agent stays silent until the user speaks. May
    include dynamic variables, such as `{{customer_name}}`. If a variable used here
    has no value when the call starts, the call is refused with a
    missing_dynamic_variables error.
    """

    normalization: str
    """
    Locale the agent uses to read this language's numbers, dates and currencies,
    such as `en-IN`. Omit to use the language's own rules.
    """

    voice_id: str
    """
    ID of the voice the agent speaks this language with, instead of
    `audio.output.voice_id`.
    """


class ConfigOverridesLanguage(TypedDict, total=False):
    additional: SequenceNotStr[str]
    """Other languages the caller can switch to during this call, in order.

    Each is a language, such as `fr`, or a locale, such as `es-MX`. Replaces the
    published list; `[]` allows none. Omit to inherit the published list. Each base
    language may appear only once, except that the primary may repeat here.
    """

    presets: Dict[str, ConfigOverridesLanguagePresets]
    """
    Settings for each language during this call, keyed by a language, such as `es`,
    or a locale, such as `es-MX`. Replaces the published presets; `{}` clears them.
    Omit to inherit the published presets. A preset applies whenever the agent
    speaks exactly its tag, the primary included.
    """

    primary: Optional[
        Literal[
            "en",
            "fr",
            "de",
            "es",
            "pt",
            "zh",
            "ja",
            "hi",
            "it",
            "ko",
            "nl",
            "pl",
            "ru",
            "sv",
            "tr",
            "tl",
            "bg",
            "ro",
            "ar",
            "cs",
            "el",
            "fi",
            "hr",
            "ms",
            "sk",
            "da",
            "ta",
            "uk",
            "hu",
            "no",
            "vi",
            "bn",
            "th",
            "he",
            "ka",
            "id",
            "te",
            "gu",
            "kn",
            "ml",
            "mr",
            "pa",
            "or",
            "ur",
            "bg-BG",
            "bn-IN",
            "cs-CZ",
            "da-DK",
            "de-DE",
            "el-GR",
            "en-AU",
            "en-CA",
            "en-GB",
            "en-IE",
            "en-IN",
            "en-NZ",
            "en-SG",
            "en-US",
            "en-ZA",
            "es-ES",
            "es-MX",
            "es-US",
            "fi-FI",
            "fr-CA",
            "fr-FR",
            "gu-IN",
            "he-IL",
            "hi-IN",
            "hr-HR",
            "hu-HU",
            "id-ID",
            "it-IT",
            "ja-JP",
            "ka-GE",
            "kn-IN",
            "ko-KR",
            "ml-IN",
            "mr-IN",
            "ms-MY",
            "nl-BE",
            "nl-NL",
            "no-NO",
            "or-IN",
            "pa-IN",
            "pl-PL",
            "pt-BR",
            "pt-PT",
            "ro-RO",
            "ru-RU",
            "sk-SK",
            "sv-SE",
            "ta-IN",
            "te-IN",
            "th-TH",
            "tl-PH",
            "tr-TR",
            "uk-UA",
            "ur-IN",
            "vi-VN",
            "zh-CN",
        ]
    ]
    """Primary language used for this call.

    Omit to inherit the published language or set to `null` to use English (`en`).
    """


class ConfigOverrides(TypedDict, total=False):
    """Override a managed agent's settings for this call.

    Only the fields listed here can be overridden. Omitted fields inherit their values from the selected agent version.
    """

    audio: ConfigOverridesAudio

    initial_message: Optional[str]
    """Message spoken when the call begins.

    Set to `null` to wait for the caller to speak first. If the call's primary
    language has a preset with its own `initial_message`, that message is used
    instead.
    """

    initial_message_interruptions: Literal["allow", "ignore", "respond_after"]
    """
    Controls how the agent handles interruptions while `initial_message` plays
    during this call. `allow` lets the caller interrupt it, `ignore` plays it in
    full without replying, and `respond_after` plays it in full, then replies.
    """

    instructions: str
    """Instructions that define the agent's behavior for this call."""

    language: ConfigOverridesLanguage

    speculative_generation: bool
    """
    When enabled, starts generating an LLM response eagerly during this call to
    reduce perceived latency, before confirming that the user's turn has ended. May
    increase LLM costs.
    """
