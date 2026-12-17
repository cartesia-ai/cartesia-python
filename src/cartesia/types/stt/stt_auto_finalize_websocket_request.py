# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from typing_extensions import Literal, TypeAlias

from ..._models import BaseModel
from ..stt_language import STTLanguage

__all__ = [
    "STTAutoFinalizeWebsocketRequest",
    "STTAutoFinalizeCloseCommand",
    "STTAutoFinalizeConfigCommand",
    "STTAutoFinalizeConfigCommandTurn",
]


class STTAutoFinalizeCloseCommand(BaseModel):
    """Sent as a JSON-encoded WebSocket text frame to close the session cleanly.

    All buffered audio will be processed by the model into events before the connection closes.
    """

    type: Literal["close"]
    """Command type.

    Send this as a JSON-encoded WebSocket text frame to close the session.
    """


class STTAutoFinalizeConfigCommandTurn(BaseModel):
    """Turn detection settings."""

    eager_end_threshold: Optional[float] = None
    """Threshold below which to eager end the turn.

    Default: 0.6. Range: 0.3-0.8. Must stay between the end and start thresholds.

    See
    [Configuring turn detection](https://docs.cartesia.ai/use-the-api/stt/turns#configuring-turn-detection)
    for details.
    """

    end_threshold: Optional[float] = None
    """Threshold below which to end the turn.

    Default: 0.3. Range: 0.05-0.5. Must stay below the eager end threshold.

    See
    [Configuring turn detection](https://docs.cartesia.ai/use-the-api/stt/turns#configuring-turn-detection)
    for details.
    """

    end_timeout_ms: Optional[float] = None
    """
    The longest a turn can go without new transcript text before the model ends it,
    in milliseconds. The clock restarts each time new text arrives, so low values
    can end a turn while the user is still talking. We highly recommend not setting
    it below the default, 5600. Lower values can cut users off mid-sentence. For
    lower latency, use `turn.eager_end` instead. Default: 5600. Range: 640-11200.

    See
    [Configuring turn detection](https://docs.cartesia.ai/use-the-api/stt/turns#configuring-turn-detection)
    for details.
    """

    start_threshold: Optional[float] = None
    """Threshold above which to start the turn.

    Default: 0.8. Range: 0.5-0.9. Must stay above the eager end threshold.

    See
    [Configuring turn detection](https://docs.cartesia.ai/use-the-api/stt/turns#configuring-turn-detection)
    for details.
    """


class STTAutoFinalizeConfigCommand(BaseModel):
    """
    Sent as a JSON-encoded WebSocket text frame to update model settings mid-session.
    """

    type: Literal["config"]
    """Command type.

    Send this as a JSON-encoded WebSocket text frame to update model settings.
    """

    keyterms: Optional[List[str]] = None
    """Replaces the session's keyterms.

    Pass an empty list to clear them; omit the field to keep them. Accepts up to 500
    keyterms totaling 5000 characters.

    See [Keyterm prompting](https://docs.cartesia.ai/use-the-api/stt/keyterms) for
    details.
    """

    language_hints: Optional[List[STTLanguage]] = None
    """Replaces the session's language hints.

    Pass an empty list to clear them; omit the field to keep them. Accepts up to 6
    hints.

    Transcription accuracy improves when language hints match the audio. Hinting
    more languages reduces efficacy.
    """

    turn: Optional[STTAutoFinalizeConfigCommandTurn] = None
    """Turn detection settings."""


STTAutoFinalizeWebsocketRequest: TypeAlias = Union[STTAutoFinalizeCloseCommand, STTAutoFinalizeConfigCommand]
