"""Run locally:  python app.py   then open http://127.0.0.1:8000
On PythonAnywhere the WSGI file imports the Flask `app` object directly.
No packages needed for local use; Flask is only required on the server.
"""
import json
import threading
import time
from collections import defaultdict
from pathlib import Path
from chatbot import Chatbot

BOT = Chatbot()
PAGE = Path(__file__).parent / "static" / "index.html"

# ---------------------------------------------------------------------------
# Rate limiter: max 20 requests per 60 seconds per IP
# ---------------------------------------------------------------------------
RATE_LIMIT = 20
RATE_WINDOW = 60
_rate_lock = threading.Lock()
_rate_data: dict[str, list[float]] = defaultdict(list)

def _is_rate_limited(ip: str) -> bool:
    now = time.monotonic()
    with _rate_lock:
        _rate_data[ip] = [t for t in _rate_data[ip] if now - t < RATE_WINDOW]
        if len(_rate_data[ip]) >= RATE_LIMIT:
            return True
        _rate_data[ip].append(now)
        return False

# ---------------------------------------------------------------------------
# Flask app (used by PythonAnywhere WSGI)
# ---------------------------------------------------------------------------
from flask import Flask, request, jsonify, send_file

app = Flask(__name__)

@app.route("/")
def index():
    return send_file(PAGE)

@app.route("/chat", methods=["POST"])
def chat():
    ip = request.remote_addr or "unknown"
    if _is_rate_limited(ip):
        return jsonify({"error": "too many requests"}), 429
    try:
        data = request.get_json(force=True)
        out = BOT.reply(str(data["message"]), data.get("lang", "ti"))
    except (ValueError, KeyError, TypeError, AttributeError):
        return jsonify({"error": "bad request"}), 400
    return app.response_class(
        response=json.dumps(out, ensure_ascii=False),
        mimetype="application/json"
    )

# ---------------------------------------------------------------------------
# Local development server (plain HTTP, no Flask needed locally)
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=False)
