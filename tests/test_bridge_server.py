import asyncio
import json
import os
import unittest
from unittest import IsolatedAsyncioTestCase

os.environ.setdefault("ASHLINE_BRIDGE_TOKEN", "a" * 64)

from server.bridge_server import Bridge, MAX_FRAME_BYTES  # noqa: E402


class BridgeTests(IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.bridge = Bridge()
        self.server = await asyncio.start_server(
            self.bridge.handle_client, "127.0.0.1", 0, limit=MAX_FRAME_BYTES + 1
        )
        self.port = self.server.sockets[0].getsockname()[1]
        self.server_token = os.environ["ASHLINE_BRIDGE_TOKEN"]

    async def asyncTearDown(self):
        self.server.close()
        await self.server.wait_closed()
        await self.bridge.close()

    async def connect_authenticated(self):
        reader, writer = await asyncio.open_connection("127.0.0.1", self.port)
        writer.write((json.dumps({"type": "hello", "token": self.server_token, "protocol": 1}) + "\n").encode())
        await writer.drain()
        response = json.loads(await reader.readline())
        self.assertEqual(response["type"], "hello_ack")
        return reader, writer

    async def test_authenticated_ping_and_status(self):
        reader, writer = await self.connect_authenticated()
        for command, expected in (("ping", {"pong": True}), ("bridge_status", {"status": "ready", "protocol": 1, "authenticated": True})):
            writer.write((json.dumps({"id": command, "command": command}) + "\n").encode())
            await writer.drain()
            response = json.loads(await reader.readline())
            self.assertTrue(response["ok"])
            self.assertEqual(response["result"], expected)
        writer.close()
        await writer.wait_closed()

    async def test_rejects_bad_token(self):
        reader, writer = await asyncio.open_connection("127.0.0.1", self.port)
        writer.write(b'{"type":"hello","token":"wrong","protocol":1}\n')
        await writer.drain()
        response = json.loads(await reader.readline())
        self.assertEqual(response["code"], "unauthorized")
        writer.close()
        await writer.wait_closed()

    async def test_rejects_oversized_frame_cleanly(self):
        reader, writer = await self.connect_authenticated()
        writer.write(b'{"id":"large","command":"ping","padding":"' + b'x' * (MAX_FRAME_BYTES + 10) + b'"}\n')
        await writer.drain()
        response = json.loads(await asyncio.wait_for(reader.readline(), 2))
        self.assertEqual(response["code"], "frame_too_large")
        writer.close()
        await writer.wait_closed()

    async def test_rejects_non_loopback_bind_by_design(self):
        from server import bridge_server
        self.assertEqual(bridge_server.HOST, "127.0.0.1")


if __name__ == "__main__":
    unittest.main()
