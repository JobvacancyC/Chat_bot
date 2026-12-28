"""Run:  python app.py   then open http://127.0.0.1:8000  (no extra packages needed)."""
import json
import threading
import time
from collections import defaultdict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from chatbot import Chatbot

BOT = Chatbot()
PAGE = Path(__file__).parent / "static" / "index.html"

# ---------------------------------------------------------------------------
# Simple in-memory rate limiter: max RATE_LIMIT requests per RATE_WINDOW
# seconds per IP address. Uses a sliding window (list of timestamps).
# ---------------------------------------------------------------------------
RATE_LIMIT = 20          # max requests
RATE_WINDOW = 60         # per this many seconds
_rate_lock = threading.Lock()
_rate_data: dict[str, list[float]] = defaultdict(list)

def _is_rate_limited(ip: str) -> bool:
    now = time.monotonic()
    with _rate_lock:
        timestamps = _rate_data[ip]
        # Drop timestamps outside the current window
        _rate_data[ip] = [t for t in timestamps if now - t < RATE_WINDOW]
        if len(_rate_data[ip]) >= RATE_LIMIT:
            return True
        _rate_data[ip].append(now)
        return False


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, kind="application/json"):
        self.send_response(code)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/":
            self._send(200, PAGE.read_bytes(), "text/html")
        else:
            self._send(404, b"{}")

    def do_POST(self):
        if self.path != "/chat":
            return self._send(404, b"{}")
        if _is_rate_limited(self.client_address[0]):
            return self._send(429, b'{"error":"too many requests"}')
        try:
            size = int(self.headers.get("Content-Length", 0))
            if not 0 < size <= 10_000:
                raise ValueError
            data = json.loads(self.rfile.read(size))
            out = BOT.reply(str(data["message"]), data.get("lang", "ti"))
        except (ValueError, KeyError, TypeError, AttributeError):
            return self._send(400, b'{"error":"bad request"}')
        self._send(200, json.dumps(out, ensure_ascii=False).encode("utf-8"))

    def log_message(self, *args):  # privacy: never log requests or messages
        pass

if __name__ == "__main__":
    print("Open http://127.0.0.1:8000  (Ctrl+C to stop)")
    ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
