# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable, Optional
from datetime import datetime
from typing_extensions import Literal, Required, Annotated, TypedDict

from ...._types import SequenceNotStr
from ...._utils import PropertyInfo
from ...emotion import Emotion

__all__ = [
    "BatchCreateParams",
    "Recipient",
    "RecipientConfigOverrides",
    "RecipientConfigOverridesAudio",
    "RecipientConfigOverridesAudioInput",
    "RecipientConfigOverridesAudioOutput",
    "RecipientConfigOverridesLanguage",
    "RecipientConfigOverridesLanguagePresets",
]


class BatchCreateParams(TypedDict, total=False):
    agent_id: Required[str]
    """The identifier of the agent that handles the batch's calls."""

    from_number_id: Required[str]
    """The identifier of the phone number to place calls from.

    The attached provider handles outbound calling for this number.
    """

    name: Required[str]
    """A label for the batch."""

    recipients: Required[Iterable[Recipient]]
    """Destinations, each with optional dynamic variables and configuration overrides.

    Each recipient's `config_overrides` are validated when the batch is created and
    again when its call is dialed.
    """

    max_call_duration_minutes: int
    """Maximum call duration in minutes. Omit to use the default (480 minutes)."""

    region: Literal["US", "EU", "APAC"]
    """The region from which the batch's outbound calls are dispatched.

    Valid only when `from_number_id` is a SIP-trunk number; rejected for other
    telephony account types. Omit to derive the region from the telephony account.
    """

    ringing_timeout_seconds: int
    """Seconds to wait for the callee to answer before giving up.

    Omit to use the default (60 seconds).
    """

    scheduled_at: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """
    When to start dispatching the batch, as an RFC3339 timestamp with a timezone
    offset (e.g. `2026-06-15T16:00:00Z`). Must be in the future and within 30 days.
    Omit to dispatch immediately.
    """

    target_concurrency_limit: int
    """Maximum number of calls from this batch to dial concurrently.

    Must not exceed the organization's concurrency limit. Omit to default to half of
    the organization's agent-call concurrency limit, leaving headroom for other
    calls.
    """


class RecipientConfigOverridesAudioInput(TypedDict, total=False):
    noise_suppression: Literal["off", "auto", "max"]
    """Noise suppression applied to incoming audio during this call.

    Use `off` to disable it, `auto` for the default level, or `max` for stronger
    suppression.
    """


class RecipientConfigOverridesAudioOutput(TypedDict, total=False):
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


class RecipientConfigOverridesAudio(TypedDict, total=False):
    input: RecipientConfigOverridesAudioInput

    output: RecipientConfigOverridesAudioOutput


class RecipientConfigOverridesLanguagePresets(TypedDict, total=False):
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


class RecipientConfigOverridesLanguage(TypedDict, total=False):
    additional: SequenceNotStr[str]
    """Other languages the caller can switch to during this call, in order.

    Each is a language, such as `fr`, or a locale, such as `es-MX`. Replaces the
    published list; `[]` allows none. Omit to inherit the published list. Each base
    language may appear only once, except that the primary may repeat here.
    """

    presets: Dict[str, RecipientConfigOverridesLanguagePresets]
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


class RecipientConfigOverrides(TypedDict, total=False):
    """Override a managed agent's settings for this call.

    Only the fields listed here can be overridden. Omitted fields inherit their values from the selected agent version.
    """

    audio: RecipientConfigOverridesAudio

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

    language: RecipientConfigOverridesLanguage

    speculative_generation: bool
    """
    When enabled, starts generating an LLM response eagerly during this call to
    reduce perceived latency, before confirming that the user's turn has ended. May
    increase LLM costs.
    """


class Recipient(TypedDict, total=False):
    """
    Destination, dynamic variables and configuration overrides for one outbound call
    """

    to_number: Required[str]
    """
    Destination phone number for this outbound call, in E.164 format (e.g.,
    `+14155559876`).
    """

    config_overrides: RecipientConfigOverrides
    """Override a managed agent's settings for this call.

    Only the fields listed here can be overridden. Omitted fields inherit their
    values from the selected agent version.
    """

    dynamic_variables: Dict[str, Union[str, float, bool]]
    """Custom values for this call.

    Supply values for variables used in the welcome message.

    Names are case-sensitive, up to 64 characters, and use letters, digits, or
    underscores. Start with a letter or underscore; `system__` and `secret__`
    prefixes are reserved. Limited to 16 KiB of UTF-8 JSON.
    """
