import json
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest

from app.llm import gemini_client

BUSY = (503, {"error": {"code": 503, "message": "busy", "status": "UNAVAILABLE"}})
REFUSED = (400, {"error": {"code": 400, "message": "bad key", "status": "INVALID"}})


def reply(text):
    parts = [{"text": text}] if text else []

    return 200, {"candidates": [{"content": {"parts": parts, "role": "model"}}]}


@pytest.fixture
def ask(monkeypatch):
    """
    Sends one prompt to a local stand-in for Gemini that
    gives the listed replies, repeating the last one.
    """

    servers = []

    def run(*replies):
        calls = []

        class Handler(BaseHTTPRequestHandler):

            def do_POST(self):
                self.rfile.read(int(self.headers["Content-Length"]))
                status, body = replies[min(len(calls), len(replies) - 1)]
                calls.append(status)
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps(body).encode())

            def log_message(self, *args):
                pass

        server = HTTPServer(("127.0.0.1", 0), Handler)
        servers.append(server)
        threading.Thread(target=server.serve_forever, daemon=True).start()

        monkeypatch.setenv(
            "GOOGLE_GEMINI_BASE_URL", f"http://127.0.0.1:{server.server_port}"
        )
        client = gemini_client.GeminiClient()

        try:
            return client.generate("prompt", ["source"]), calls
        except Exception as error:
            return error, calls

    retry_options = gemini_client.types.HttpRetryOptions
    monkeypatch.setattr(
        gemini_client.types, "HttpRetryOptions",
        lambda **options: retry_options(**{**options, "initial_delay": 0.01, "jitter": 0}),
    )
    monkeypatch.setattr(gemini_client, "Retriever", lambda: None)
    monkeypatch.setenv("GEMINI_API_KEY", "test")

    yield run

    for server in servers:
        server.shutdown()


def test_retries_when_busy(ask):
    result, calls = ask(BUSY, BUSY, reply("Hello"))

    assert result == {"answer": "Hello", "sources": ["source"]}
    assert calls == [503, 503, 200]


def test_gives_a_clear_message_when_still_busy(ask):
    error, calls = ask(BUSY)

    assert "Please try again" in str(error)
    assert len(calls) == 4


def test_does_not_retry_a_bad_request(ask):
    error, calls = ask(REFUSED)

    assert "bad key" in str(error)
    assert len(calls) == 1


def test_empty_reply_gives_a_message(ask):
    result, _ = ask(reply(None))

    assert "empty reply" in result["answer"]
    assert result["sources"] == []
