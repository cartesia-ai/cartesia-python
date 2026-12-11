from __future__ import annotations

import json
import asyncio
from typing import Any, List, Union, cast
from collections import deque

import pytest
from websockets.frames import Close
from websockets.exceptions import ConnectionClosedOK, ConnectionClosedError

from cartesia.lib._tts import TTSResourceConnection, AsyncTTSResourceConnection
from cartesia._exceptions import WebSocketConnectionClosedError
from cartesia.types.websocket_response import WebsocketResponse

RecvItem = Union[str, BaseException]

VOICE = "6ccbfb76-1fc6-48f7-b71d-91ac6298247b"


def _chunk(context_id: str) -> str:
    return json.dumps(
        {"type": "chunk", "context_id": context_id, "data": "", "done": False, "status_code": 206, "step_time": 1.0}
    )


def _done(context_id: str) -> str:
    return json.dumps({"type": "done", "context_id": context_id, "done": True, "status_code": 200})


def _contextless_error() -> str:
    return json.dumps({"type": "error", "done": True, "status_code": 401, "title": "Unauthorized", "message": "bad"})


class FakeAsyncWS:
    """Async websocket stand-in whose recv() blocks until an item is fed."""

    def __init__(self) -> None:
        self.sent: List[Any] = []
        self.closed = False
        self._items: asyncio.Queue[RecvItem] = asyncio.Queue()

    def feed(self, *items: RecvItem) -> None:
        for item in items:
            self._items.put_nowait(item)

    async def recv(self, decode: bool = True) -> Any:
        item = await self._items.get()
        if isinstance(item, BaseException):
            raise item
        return item.encode("utf-8") if decode is False else item

    async def send(self, data: Any) -> None:
        self.sent.append(data)

    async def close(self, *, code: int = 1000, reason: str = "") -> None:  # noqa: ARG002
        self.closed = True


class FakeSyncWS:
    def __init__(self, *items: RecvItem) -> None:
        self.sent: List[Any] = []
        self._items: "deque[RecvItem]" = deque(items)

    def recv(self, decode: bool = True, timeout: Any = None) -> Any:  # noqa: ARG002
        if not self._items:
            raise ConnectionClosedOK(rcvd=None, sent=None)
        item = self._items.popleft()
        if isinstance(item, BaseException):
            raise item
        return item.encode("utf-8") if decode is False else item

    def send(self, data: Any) -> None:
        self.sent.append(data)

    def close(self, *, code: int = 1000, reason: str = "") -> None:  # noqa: ARG002
        pass


async def _collect(it: Any) -> List[WebsocketResponse]:
    return [event async for event in it]


async def test_async_receive_raises_when_connection_drops() -> None:
    ws = FakeAsyncWS()
    connection = AsyncTTSResourceConnection(cast(Any, ws))
    ctx = connection.context(voice=VOICE)
    await ctx.push("Hello")

    ws.feed(_chunk(ctx._context_id), ConnectionClosedError(rcvd=Close(code=1006, reason="boom"), sent=None))

    events: List[WebsocketResponse] = []

    async def consume() -> None:
        async for event in ctx.receive():
            events.append(event)

    with pytest.raises(WebSocketConnectionClosedError):
        await asyncio.wait_for(consume(), timeout=2)

    assert [e.type for e in events] == ["chunk"]
    assert ctx._context_id not in connection._context_queues


async def test_async_receive_ends_on_clean_close() -> None:
    ws = FakeAsyncWS()
    connection = AsyncTTSResourceConnection(cast(Any, ws))
    ctx = connection.context(voice=VOICE)
    await ctx.push("Hello")

    ws.feed(_chunk(ctx._context_id), ConnectionClosedOK(rcvd=None, sent=None))

    events = await asyncio.wait_for(_collect(ctx.receive()), timeout=2)
    assert [e.type for e in events] == ["chunk"]


async def test_async_receive_raises_when_listener_fails() -> None:
    ws = FakeAsyncWS()
    connection = AsyncTTSResourceConnection(cast(Any, ws))
    ctx = connection.context(voice=VOICE)
    await ctx.push("Hello")

    ws.feed("not json")

    with pytest.raises(WebSocketConnectionClosedError):
        await asyncio.wait_for(_collect(ctx.receive()), timeout=2)


async def test_async_contextless_error_reaches_every_context() -> None:
    ws = FakeAsyncWS()
    connection = AsyncTTSResourceConnection(cast(Any, ws))
    ctx1 = connection.context(voice=VOICE)
    ctx2 = connection.context(voice=VOICE)
    await ctx1.push("one")
    await ctx2.push("two")

    ws.feed(_contextless_error())

    events1, events2 = await asyncio.wait_for(
        asyncio.gather(_collect(ctx1.receive()), _collect(ctx2.receive())), timeout=2
    )
    assert [e.type for e in events1] == ["error"]
    assert [e.type for e in events2] == ["error"]


async def test_async_receive_ends_when_connection_is_closed_by_client() -> None:
    ws = FakeAsyncWS()
    connection = AsyncTTSResourceConnection(cast(Any, ws))
    ctx = connection.context(voice=VOICE)
    await ctx.push("Hello")

    receiver = asyncio.ensure_future(_collect(ctx.receive()))
    await asyncio.sleep(0)
    await connection.close()

    assert await asyncio.wait_for(receiver, timeout=2) == []
    assert ws.closed


async def test_async_receive_still_routes_normal_events() -> None:
    ws = FakeAsyncWS()
    connection = AsyncTTSResourceConnection(cast(Any, ws))
    ctx = connection.context(voice=VOICE)
    await ctx.push("Hello")

    ws.feed(_chunk(ctx._context_id), _done(ctx._context_id))

    events = await asyncio.wait_for(_collect(ctx.receive()), timeout=2)
    assert [e.type for e in events] == ["chunk", "done"]


def test_sync_contextless_error_ends_receive_for_every_context() -> None:
    ws = FakeSyncWS(_contextless_error(), _chunk("unrelated"))
    connection = TTSResourceConnection(cast(Any, ws))
    ctx1 = connection.context(voice=VOICE)
    ctx2 = connection.context(voice=VOICE)

    # Before the fix, receive() yielded the error but kept reading from the socket.
    assert [e.type for e in ctx1.receive()] == ["error"]
    assert [e.type for e in ctx2.receive()] == ["error"]
    assert ctx1._context_id not in connection._context_queues
    assert ctx2._context_id not in connection._context_queues
