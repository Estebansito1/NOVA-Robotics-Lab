"""Loopback-only NOVA development server. Python 3, no dependencies."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.request import urlopen, Request, build_opener, ProxyHandler
from urllib.error import HTTPError, URLError

HOST, PORT = "127.0.0.1", 8765
OLLAMA = "http://127.0.0.1:11434"
PAGE = Path(__file__).with_name("index.html")
SYSTEM = ("You are NOVA, an experimental desktop robotics assistant. "
          "Answer concisely and honestly. The robot and servo feedback are simulated. "
          "Neither physical ESP32 nor Jetson hardware is connected. "
          "Never claim to move hardware or execute commands. Do not output executable instructions for the controller.")
OPENER = build_opener(ProxyHandler({}))

def ollama(path, data=None, timeout=5):
    req = Request(OLLAMA + path, data=None if data is None else json.dumps(data).encode(),
                  headers={"Content-Type": "application/json"})
    with OPENER.open(req, timeout=timeout) as res:
        return json.loads(res.read(1_000_000))

def local_models():
    # Avoid cloud-tagged models; never pull models automatically.
    return sorted({m["name"] for m in ollama("/api/tags").get("models", [])
                   if isinstance(m.get("name"), str) and m.get("size", 0) > 0
                   and "cloud" not in m["name"].lower()
                   and not m.get("remote_model") and not m.get("remote_host")})

class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        # No message bodies, transcript, or audio written to disk.
        print(fmt % args)

    def send_bytes(self, code, body, mime):
        self.send_response(code)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Frame-Options", "DENY")
        self.end_headers()
        try: self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError): pass

    def output(self, code, obj):
        self.send_bytes(code, json.dumps(obj).encode(), "application/json; charset=utf-8")

    def trusted(self):
        return self.headers.get("Host") == f"{HOST}:{PORT}" and self.headers.get("Origin", f"http://{HOST}:{PORT}") == f"http://{HOST}:{PORT}"

    def do_GET(self):
        if not self.trusted(): return self.output(403, {"error": "Local origin required"})
        if self.path in ("/", "/index.html"):
            return self.send_bytes(200, PAGE.read_bytes(), "text/html; charset=utf-8")
        if self.path == "/api/models":
            try: return self.output(200, {"models": local_models()})
            except (OSError, ValueError, KeyError, TypeError): return self.output(503, {"error": "Ollama not available"})
        self.output(404, {"error": "Not found"})

    def do_POST(self):
        if not self.trusted() or self.headers.get("Origin") != f"http://{HOST}:{PORT}":
            return self.output(403, {"error": "Local origin required"})
        if self.path != "/api/chat": return self.output(404, {"error": "Not found"})
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 64_000 or self.headers.get_content_type() != "application/json":
                return self.output(400, {"error": "Invalid request"})
            data = json.loads(self.rfile.read(length))
            model, messages = data["model"], data["messages"]
            if not isinstance(model, str) or not isinstance(messages, list) or not 1 <= len(messages) <= 12:
                return self.output(400, {"error": "Invalid model or history"})
            clean = []
            for m in messages:
                if m.get("role") not in ("user", "assistant") or not isinstance(m.get("content"), str):
                    return self.output(400, {"error": "Invalid history"})
                clean.append({"role": m["role"], "content": m["content"][:3000]})
            if clean[-1]["role"] != "user": return self.output(400, {"error": "Expected user message"})
        except (ValueError, KeyError, TypeError, AttributeError):
            return self.output(400, {"error": "Invalid request"})
        try:
            if model not in local_models(): return self.output(400, {"error": "Install and select a local model first"})
            result = ollama("/api/chat", {"model": model, "messages": [{"role": "system", "content": SYSTEM}] + clean,
                "stream": False, "keep_alive": 0, "options": {"num_ctx": 2048, "num_predict": 220}}, timeout=85)
            reply = result["message"]["content"]
            if not isinstance(reply, str) or not reply.strip(): raise ValueError("empty reply")
            return self.output(200, {"reply": reply[:3000]})
        except (OSError, ValueError, KeyError, TypeError):
            return self.output(502, {"error": "Local model did not return a response. Check Ollama and available resources."})

if __name__ == "__main__":
    print(f"NOVA v0.6 — open http://{HOST}:{PORT} in Chrome. Ctrl+C to stop.")
    with ThreadingHTTPServer((HOST, PORT), Handler) as server:
        try: server.serve_forever()
        except KeyboardInterrupt: print("\nNOVA stopped.")
