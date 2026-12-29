"""Small authenticated, loopback-only JSON-lines bridge.

This is a transport foundation, not an AI model or remote execution service.
"""
from __future__ import annotations

import asyncio
import json
import os
import secrets
import signal
from typing import Any

HOST = "127.0.0.1"
PORT = int(os.environ.get("ASHLINE_BRIDGE_PORT", "8765"))
TOKEN = os.environ.get("ASHLINE_BRIDGE_TOKEN", "")
PROTOCOL = 1
MAX_FRAME_BYTES = 64 * 1024
MAX_CLIENTS = 4
READ_TIMEOUT_SECONDS = 15


def encode_message(payload: dict[str, Any]) -> bytes:
    return (json.dumps(payload, separators=(",", ":"), ensure_ascii=False) + "\n").encode("utf-8")


async def send_json(writer: asyncio.StreamWriter, payload: dict[str, Any]) -> None:
    writer.write(encode_message(payload))
    await writer.drain()


async def read_frame(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> bytes | None:
    try:
        raw = await asyncio.wait_for(reader.readline(), timeout=READ_TIMEOUT_SECONDS)
    except ValueError:
        await send_json(writer, {"type": "error", "code": "frame_too_large"})
        return None
    except (asyncio.TimeoutError, asyncio.IncompleteReadError):
        return None
    if len(raw) > MAX_FRAME_BYTES:
        await send_json(writer, {"type": "error", "code": "frame_too_large"})
        return None
    return raw


class Bridge:
    def __init__(self) -> None:
        self._clients: set[asyncio.Task[Any]] = set()
        self._server: asyncio.AbstractServer | None = None

    async def start(self) -> None:
        if not TOKEN or len(TOKEN) < 64:
            raise RuntimeError("ASHLINE_BRIDGE_TOKEN must contain at least 64 characters")
        self._server = await asyncio.start_server(
            self.handle_client, host=HOST, port=PORT, limit=MAX_FRAME_BYTES + 1
        )
        print(f"ASHLINE AI STUDIO bridge listening on {HOST}:{PORT}", flush=True)

    async def close(self) -> None:
        if self._server:
            self._server.close()
            await self._server.wait_closed()
        tasks = [task for task in self._clients if task is not asyncio.current_task()]
        for task in tasks:
            task.cancel()
        if tasks:
            await asyncio.gather(*tasks, return_exceptions=True)

    async def handle_client(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        task = asyncio.current_task()
        if task:
            if len(self._clients) >= MAX_CLIENTS:
                await send_json(writer, {"type": "error", "code": "capacity"})
                writer.close()
                await writer.wait_closed()
                return
            self._clients.add(task)
        try:
            raw = await read_frame(reader, writer)
            if not raw:
                return
            try:
                hello = json.loads(raw)
            except (json.JSONDecodeError, UnicodeDecodeError):
                await send_json(writer, {"type": "error", "code": "bad_json"})
                return
            if not isinstance(hello, dict) or hello.get("type") != "hello":
                await send_json(writer, {"type": "error", "code": "bad_hello"})
                return
            supplied = hello.get("token", "")
            if not isinstance(supplied, str) or not secrets.compare_digest(supplied, TOKEN):
                await send_json(writer, {"type": "error", "code": "unauthorized"})
                return
            if hello.get("protocol") != PROTOCOL:
                await send_json(writer, {"type": "error", "code": "protocol_mismatch"})
                return
            await send_json(writer, {"type": "hello_ack", "protocol": PROTOCOL})

            while True:
                raw = await read_frame(reader, writer)
                if not raw:
                    break
                try:
                    message = json.loads(raw)
                except (json.JSONDecodeError, UnicodeDecodeError):
                    await send_json(writer, {"type": "error", "code": "bad_json"})
                    continue
                if not isinstance(message, dict):
                    await send_json(writer, {"type": "error", "code": "bad_message"})
                    continue
                command = message.get("command")
                request_id = message.get("id")
                if not isinstance(request_id, str) or not 1 <= len(request_id) <= 80:
                    await send_json(writer, {"type": "error", "code": "bad_id"})
                    continue
                if command == "ping":
                    result: dict[str, Any] = {"pong": True}
                    ok = True
                elif command == "bridge_status":
                    result = {"status": "ready", "protocol": PROTOCOL, "authenticated": True}
                    ok = True
                else:
                    result = {"code": "unknown_command"}
                    ok = False
                await send_json(writer, {"type": "response", "id": request_id, "ok": ok, "result": result})
        except (ConnectionError, asyncio.CancelledError):
            pass
        finally:
            if task:
                self._clients.discard(task)
            writer.close()
            try:
                await writer.wait_closed()
            except ConnectionError:
                pass


async def serve() -> None:
    bridge = Bridge()
    await bridge.start()
    stop = asyncio.Event()
    loop = asyncio.get_running_loop()
    for sig in (signal.SIGINT, signal.SIGTERM):
        try:
            loop.add_signal_handler(sig, stop.set)
        except NotImplementedError:
            pass
    await stop.wait()
    await bridge.close()


if __name__ == "__main__":
    asyncio.run(serve())
