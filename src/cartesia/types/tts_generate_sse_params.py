# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, Required, TypedDict

from .tts_model import TTSModel
from .model_speed import ModelSpeed
from .raw_encoding import RawEncoding
from .voice_specifier_param import VoiceSpecifierParam
from .generation_config_param import GenerationConfigParam
from .supported_language_param import SupportedLanguageParam

__all__ = ["TTSGenerateSSEParams", "OutputFormat", "TTSGenerateSseParams"]


class TTSGenerateSSEParams(TypedDict, total=False):
    model_id: Required[TTSModel]
    """Text-to-speech models.

    See [the docs](https://docs.cartesia.ai/build-with-cartesia/tts-models/latest)
    for all options.
    """

    output_format: Required[OutputFormat]

    transcript: Required[str]

    voice: Required[VoiceSpecifierParam]
    """The voice to use for generation.

    Pass either a voice ID string or an object with a required `id` (additional
    object fields may be added in future API versions). Embeddings are not accepted
    in this API version.
    """

    add_phoneme_timestamps: Optional[bool]
    """Whether to return phoneme-level timestamps.

    If `false` (default), no phoneme timestamps will be produced. If `true`, the
    server will return timestamp events containing phoneme-level timing information.
    """

    add_timestamps: Optional[bool]
    """Whether to return word-level timestamps.

    If `false` (default), no word timestamps will be produced at all. If `true`, the
    server will return timestamp events containing word-level timing information.
    """

    context_id: Optional[str]
    """A request identifier echoed in SSE events.

    To carry speech history across SSE requests, use `history`.
    """

    generation_config: GenerationConfigParam
    """Configure the various attributes of the generated speech.

    These are only for `sonic-3` and have no effect on earlier models.

    See
    [Volume, Speed, and Emotion in Sonic-3](https://docs.cartesia.ai/build-with-cartesia/sonic-3/volume-speed-emotion)
    for a guide on this option.
    """

    history: Optional[str]
    """
    The opaque `history` token from a previous SSE `done` event for the same model
    and voice. Supplying a token also requests a new one. If the token is invalid,
    expired, or bound to a different model or voice, generation starts without prior
    history.
    """

    include_history: bool
    """Request a continuation token in the final `done` event."""

    language: Optional[SupportedLanguageParam]
    """The transcript's language.

    A request may set `language` or `locale`, never both.
    """

    locale: Optional[str]
    """Language or locale for the generation (for example `en` or `en-GB`).

    Same accepted values as `language`. A request may set `language` or `locale`,
    never both.
    """

    normalization: Optional[str]
    """Text normalization.

    `auto` (default) runs the locale-aware normalizer, `off` skips it, or pass a
    locale code (for example `en-IN`) to pin the normalizer independently of the
    generation language.
    """

    pronunciation_dict_id: Optional[str]
    """The ID of a pronunciation dictionary to use for the generation.

    Pronunciation dictionaries are supported by `sonic-3` models and newer.
    """

    speed: ModelSpeed
    """Speed setting for the model.

    Defaults to `normal`. This feature is experimental and may not work for all
    voices. Influences the speed of the generated speech. Faster speeds may reduce
    hallucination rate.
    """

    use_normalized_timestamps: Optional[bool]
    """Whether to use normalized timestamps (True) or original timestamps (False)."""


class OutputFormat(TypedDict, total=False):
    container: Required[Literal["raw"]]

    encoding: Required[RawEncoding]

    sample_rate: Required[Literal[8000, 16000, 22050, 24000, 44100, 48000]]


TTSGenerateSseParams = TTSGenerateSSEParams  # Alias for backward compatibility
