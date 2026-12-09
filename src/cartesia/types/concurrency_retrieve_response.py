# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from .._models import BaseModel

__all__ = [
    "ConcurrencyRetrieveResponse",
    "AgentCalls",
    "AgentInboundCalls",
    "AgentOutboundCalls",
    "STTRequests",
    "STTWebsockets",
    "TTSRequests",
    "TTSWebsockets",
]


class AgentCalls(BaseModel):
    """Inbound, web and outbound agent calls together, as in Get Concurrency History.

    `limit` is always null, because each direction has its own limit. Null when either direction is null.
    """

    active: int
    """How many are open now."""

    limit: Optional[int] = None
    """The limit `active` counts against. Null when no limit applies."""


class AgentInboundCalls(BaseModel):
    """
    Inbound and web agent calls, including calls still connecting, against your inbound call limit. Null when these calls can't be counted, such as when your account has no inbound call limit.
    """

    active: int
    """How many are open now."""

    limit: Optional[int] = None
    """The limit `active` counts against. Null when no limit applies."""


class AgentOutboundCalls(BaseModel):
    """
    Outbound agent calls, including calls still connecting, against your outbound call limit. Null when these calls can't be counted, such as when your account has no outbound call limit.
    """

    active: int
    """How many are open now."""

    limit: Optional[int] = None
    """The limit `active` counts against. Null when no limit applies."""


class STTRequests(BaseModel):
    """Concurrent transcription streams, against your STT concurrency limit."""

    active: int
    """How many are open now."""

    limit: Optional[int] = None
    """The limit `active` counts against. Null when no limit applies."""


class STTWebsockets(BaseModel):
    """Open STT WebSocket connections."""

    active: int
    """How many are open now."""

    limit: Optional[int] = None
    """The limit `active` counts against. Null when no limit applies."""


class TTSRequests(BaseModel):
    """Concurrent TTS generations, against your TTS concurrency limit."""

    active: int
    """How many are open now."""

    limit: Optional[int] = None
    """The limit `active` counts against. Null when no limit applies."""


class TTSWebsockets(BaseModel):
    """Open TTS WebSocket connections, against your TTS WebSocket limit."""

    active: int
    """How many are open now."""

    limit: Optional[int] = None
    """The limit `active` counts against. Null when no limit applies."""


class ConcurrencyRetrieveResponse(BaseModel):
    """
    Your concurrency now, with the limit each counter counts against.
    The requests and WebSockets counters overlap, because work over a WebSocket counts in both. Don't add them together.
    """

    agent_calls: Optional[AgentCalls] = None
    """Inbound, web and outbound agent calls together, as in Get Concurrency History.

    `limit` is always null, because each direction has its own limit. Null when
    either direction is null.
    """

    agent_inbound_calls: Optional[AgentInboundCalls] = None
    """
    Inbound and web agent calls, including calls still connecting, against your
    inbound call limit. Null when these calls can't be counted, such as when your
    account has no inbound call limit.
    """

    agent_outbound_calls: Optional[AgentOutboundCalls] = None
    """
    Outbound agent calls, including calls still connecting, against your outbound
    call limit. Null when these calls can't be counted, such as when your account
    has no outbound call limit.
    """

    as_of: datetime
    """When the reading was taken."""

    stt_requests: STTRequests
    """Concurrent transcription streams, against your STT concurrency limit."""

    stt_websockets: STTWebsockets
    """Open STT WebSocket connections."""

    tts_requests: TTSRequests
    """Concurrent TTS generations, against your TTS concurrency limit."""

    tts_websockets: TTSWebsockets
    """Open TTS WebSocket connections, against your TTS WebSocket limit."""
