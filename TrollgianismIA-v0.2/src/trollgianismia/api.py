"""HTTP API for the TrollgianismIA engine (standard library only)."""
from __future__ import annotations

import hmac
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Callable
from urllib.parse import urlparse

MAX_BODY_BYTES = 64 * 1024


def make_handler(engine, api_token: str | None = None):
    class Handler(BaseHTTPRequestHandler):
        server_version = "TrollgianismIA/0.3"

        def _send_json(self, status: int, payload: dict) -> None:
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def _authorized(self) -> bool:
            if not api_token:
                return True
            supplied = self.headers.get("Authorization", "")
            expected = f"Bearer {api_token}"
            return hmac.compare_digest(supplied, expected)

        def do_GET(self):
            path = urlparse(self.path).path
            if path == "/health":
                return self._send_json(200, {"status": "ok", "name": "TrollgianismIA"})
            return self._send_json(404, {"error": "not_found"})

        def do_POST(self):
            path = urlparse(self.path).path
            if path != "/chat":
                return self._send_json(404, {"error": "not_found"})
            if not self._authorized():
                return self._send_json(401, {"error": "unauthorized"})
            if self.headers.get("Content-Type", "").split(";", 1)[0].strip().lower() != "application/json":
                return self._send_json(415, {"error": "content_type_must_be_application_json"})
            try:
                length = int(self.headers.get("Content-Length", ""))
            except (TypeError, ValueError):
                return self._send_json(400, {"error": "invalid_content_length"})
            if length < 1:
                return self._send_json(400, {"error": "empty_body"})
            if length > MAX_BODY_BYTES:
                return self._send_json(413, {"error": "body_too_large"})
            try:
                raw = self.rfile.read(length)
                data = json.loads(raw.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError):
                return self._send_json(400, {"error": "invalid_json"})
            if not isinstance(data, dict):
                return self._send_json(400, {"error": "json_object_required"})
            message = data.get("message")
            conversation_id = data.get("conversation_id", "default")
            if not isinstance(message, str) or not message.strip():
                return self._send_json(400, {"error": "message_must_be_non_empty_string"})
            if len(message) > 12000:
                return self._send_json(400, {"error": "message_too_long"})
            if not isinstance(conversation_id, str) or not conversation_id.strip():
                return self._send_json(400, {"error": "conversation_id_must_be_non_empty_string"})
            if len(conversation_id) > 128:
                return self._send_json(400, {"error": "conversation_id_too_long"})
            try:
                answer = engine.chat(message.strip(), conversation_id=conversation_id.strip())
            except Exception:
                # Do not leak internal paths, credentials, or stack traces to clients.
                return self._send_json(502, {"error": "model_request_failed"})
            return self._send_json(200, {"response": answer, "conversation_id": conversation_id.strip()})

        def log_message(self, fmt, *args):
            # Keep normal access logs concise and avoid printing request bodies.
            super().log_message(fmt, *args)

    return Handler


def serve(engine, host: str = "127.0.0.1", port: int = 8765, api_token: str | None = None):
    server = ThreadingHTTPServer((host, port), make_handler(engine, api_token))
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
