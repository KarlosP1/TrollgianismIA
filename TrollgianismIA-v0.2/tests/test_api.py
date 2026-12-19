import json
import threading
import urllib.error
import urllib.request

from http.server import ThreadingHTTPServer

from trollgianismia.api import make_handler


class FakeEngine:
    def chat(self, message, conversation_id="default"):
        return f"eco:{message}"


def start_server(token=None):
    server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(FakeEngine(), token))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server


def request(server, path, method="GET", payload=None, token=None, content_type="application/json"):
    url = f"http://127.0.0.1:{server.server_port}{path}"
    data = None if payload is None else json.dumps(payload).encode()
    headers = {}
    if data is not None:
        headers["Content-Type"] = content_type
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=3) as response:
            return response.status, json.loads(response.read())
    except urllib.error.HTTPError as error:
        return error.code, json.loads(error.read())


def test_health():
    server = start_server()
    try:
        status, body = request(server, "/health")
        assert status == 200
        assert body["status"] == "ok"
    finally:
        server.shutdown()
        server.server_close()


def test_chat_success():
    server = start_server()
    try:
        status, body = request(server, "/chat", "POST", {"message": "oi", "conversation_id": "abc"})
        assert status == 200
        assert body == {"response": "eco:oi", "conversation_id": "abc"}
    finally:
        server.shutdown()
        server.server_close()


def test_chat_requires_token_when_configured():
    server = start_server("segredo")
    try:
        status, body = request(server, "/chat", "POST", {"message": "oi"})
        assert status == 401
        assert body["error"] == "unauthorized"
        status, body = request(server, "/chat", "POST", {"message": "oi"}, token="segredo")
        assert status == 200
    finally:
        server.shutdown()
        server.server_close()


def test_chat_rejects_invalid_message():
    server = start_server()
    try:
        status, body = request(server, "/chat", "POST", {"message": "  "})
        assert status == 400
        assert body["error"] == "message_must_be_non_empty_string"
    finally:
        server.shutdown()
        server.server_close()


def test_unknown_route():
    server = start_server()
    try:
        status, body = request(server, "/wrong")
        assert status == 404
        assert body["error"] == "not_found"
    finally:
        server.shutdown()
        server.server_close()
