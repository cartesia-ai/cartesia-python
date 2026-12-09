# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List
from datetime import datetime

from ..._models import BaseModel

__all__ = ["ConcurrencyRetrieveResponse", "Data"]


class Data(BaseModel):
    """
    The highest concurrency seen in one five-minute bucket.
    The requests and WebSockets counters overlap, because work over a WebSocket counts in both. Don't add them together.
    """

    agent_calls: int
    """Concurrent agent calls, inbound, web and outbound together."""

    end_ts: datetime
    """End of the five-minute bucket."""

    start_ts: datetime
    """Start of the five-minute bucket."""

    stt_requests: int
    """Concurrent transcription streams. Counts toward your STT concurrency limit."""

    stt_websockets: int
    """Open STT WebSocket connections."""

    tts_requests: int
    """Concurrent TTS generations. Counts toward your TTS concurrency limit."""

    tts_websockets: int
    """Open TTS WebSocket connections. Counts toward your TTS WebSocket limit."""


class ConcurrencyRetrieveResponse(BaseModel):
    data: List[Data]
    """Buckets in chronological order.

    Buckets with no recorded concurrency are left out, not returned as zeros.
    """
