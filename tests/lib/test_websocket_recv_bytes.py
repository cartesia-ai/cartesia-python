from __future__ import annotations

import threading
from typing import Any, Union, cast

import pytest
from websockets.sync.client import connect as ws_connect
from websockets.sync.server import ServerConnection, serve as ws_serve

from cartesia.lib._tts import TTSResourceConnection
from cartesia.resources.stt.auto_finalize import AutoFinalizeResourceConnection
from cartesia.resources.stt.manual_finalize import ManualFinalizeResourceConnection


class _Websockets13FakeConnection:
    """Mirrors websockets 13.x sync Connection.recv(self, timeout=None), which rejects decode=."""

    def __init__(self, messages: list[Union[str, bytes]]) -> None:
        self._messages = list(messages)
        self.received_timeouts: list[float | None] = []

    def recv(self, timeout: float | None = None) -> Union[str, bytes]:
        self.received_timeouts.append(timeout)
        return self._messages.pop(0)


@pytest.mark.parametrize(
    ("cls", "pass_timeout"),
    [
        (TTSResourceConnection, True),
        (AutoFinalizeResourceConnection, False),
        (ManualFinalizeResourceConnection, False),
    ],
)
def test_sync_recv_bytes_without_decode_kwarg_decodes_str_and_keeps_bytes(
    cls: type[Any],
    pass_timeout: bool,
) -> None:
    fake_conn = _Websockets13FakeConnection(['{"msg": "café"}', b"\x00\x01\xff"])
    conn = cls(cast(Any, fake_conn))

    if pass_timeout:
        assert conn.recv_bytes(timeout=1.5) == '{"msg": "café"}'.encode("utf-8")
        assert conn.recv_bytes() == b"\x00\x01\xff"
        assert fake_conn.received_timeouts == [1.5, None]
    else:
        assert conn.recv_bytes() == '{"msg": "café"}'.encode("utf-8")
        assert conn.recv_bytes() == b"\x00\x01\xff"
        assert fake_conn.received_timeouts == [None, None]


@pytest.mark.parametrize(
    ("cls", "pass_timeout"),
    [
        (TTSResourceConnection, True),
        (AutoFinalizeResourceConnection, False),
        (ManualFinalizeResourceConnection, False),
    ],
)
def test_sync_recv_bytes_against_local_websocket_server(
    cls: type[Any],
    pass_timeout: bool,
) -> None:
    done = threading.Event()

    def handler(websocket: ServerConnection) -> None:
        websocket.send('{"msg": "café"}')
        websocket.send(b"\x00\x01\xff")
        done.wait(timeout=2.0)

    with ws_serve(handler, "127.0.0.1", 0) as server:
        port = server.socket.getsockname()[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with ws_connect(f"ws://127.0.0.1:{port}") as ws:
                conn = cls(ws)
                if pass_timeout:
                    assert conn.recv_bytes(timeout=2.0) == '{"msg": "café"}'.encode("utf-8")
                    assert conn.recv_bytes(timeout=2.0) == b"\x00\x01\xff"
                else:
                    assert conn.recv_bytes() == '{"msg": "café"}'.encode("utf-8")
                    assert conn.recv_bytes() == b"\x00\x01\xff"
        finally:
            done.set()
            server.shutdown()
            thread.join(timeout=2.0)
