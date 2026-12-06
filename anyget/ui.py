"""Локальный web-UI anyget.

Одна страница на 127.0.0.1: вставил ссылку — увидел план маршрутизации,
нажал «скачать» — получил файл. Никакого внешнего интерфейса, никакой
телеметрии: сервер виден только этой машине. stdlib only.
"""
from __future__ import annotations

import json
import socketserver
import subprocess
import threading
import time
import uuid
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from anyget.planner import plan, pick
from anyget.probe import probe_url
from anyget.registry import load_backends
from anyget.runner import availability, build_argv

WEB_DIR = Path(__file__).parent / "web"
DEFAULT_OUT = Path.home() / "Downloads" / "anyget"

_JOBS: dict[str, dict] = {}
_JOBS_LOCK = threading.Lock()
_LOG_TAIL_BYTES = 4000


def _plan_payload(url: str) -> dict:
    backends = load_backends()
    entries = plan(backends, probe_url(url), availability(backends))
    return {
        "url": url,
        "probe": probe_url(url).as_dict(),
        "plan": [
            {
                "backend": e.backend.name,
                "score": e.score,
                "rank": e.rank,
                "available": e.available,
                "reasons": e.reasons,
                "install_hint": e.backend.install_hint,
            }
            for e in entries
        ],
    }


def _read_log_tail(path: Path) -> str:
    try:
        with path.open("rb") as fh:
            fh.seek(0, 2)
            size = fh.tell()
            fh.seek(max(0, size - _LOG_TAIL_BYTES))
            return fh.read().decode("utf-8", errors="replace")
    except OSError:
        return ""


def start_job(url: str, backend_name: str | None = None, out: Path | None = None) -> dict:
    backends = load_backends()
    entries = plan(backends, probe_url(url), availability(backends))

    chosen = None
    if backend_name:
        for e in entries:
            if e.backend.name == backend_name:
                chosen = e
                break
        if chosen is None:
            raise ValueError(f"unknown backend: {backend_name}")
    else:
        chosen = pick(entries)
    if chosen is None:
        raise RuntimeError("no available backend for this link")
    if not chosen.available:
        raise RuntimeError(
            f"'{chosen.backend.name}' is not installed: {chosen.backend.install_hint}")

    out_dir = (out or DEFAULT_OUT).expanduser()
    out_dir.mkdir(parents=True, exist_ok=True)

    job_id = uuid.uuid4().hex[:10]
    log_path = out_dir / f".anyget-{job_id}.log"
    job = {
        "id": job_id,
        "url": url,
        "backend": chosen.backend.name,
        "status": "running",
        "returncode": None,
        "started": time.time(),
        "finished": None,
        "out": str(out_dir),
        "log_path": str(log_path),
    }
    with _JOBS_LOCK:
        _JOBS[job_id] = job

    argv = build_argv(chosen.backend, url, str(out_dir))

    def _worker():
        with log_path.open("wb") as log:
            proc = subprocess.Popen(argv, stdout=log, stderr=subprocess.STDOUT)
            rc = proc.wait()
        with _JOBS_LOCK:
            job["status"] = "done" if rc == 0 else "failed"
            job["returncode"] = rc
            job["finished"] = time.time()

    threading.Thread(target=_worker, daemon=True).start()
    return job


def _jobs_payload() -> dict:
    with _JOBS_LOCK:
        jobs = []
        for job in reversed(_JOBS.values()):
            entry = {k: v for k, v in job.items() if k != "log_path"}
            entry["log_tail"] = _read_log_tail(Path(job["log_path"]))
            jobs.append(entry)
    return {"jobs": jobs}


class Handler(BaseHTTPRequestHandler):
    def _send(self, code: int, body: bytes, ctype: str) -> None:
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _json(self, payload: dict, code: int = 200) -> None:
        self._send(code, json.dumps(payload, ensure_ascii=False).encode("utf-8"),
                   "application/json; charset=utf-8")

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path in ("/", "/index.html"):
            body = (WEB_DIR / "index.html").read_bytes()
            self._send(200, body, "text/html; charset=utf-8")
            return
        if parsed.path == "/api/plan":
            url = (parse_qs(parsed.query).get("url") or [""])[0].strip()
            if not url:
                self._json({"error": "url required"}, 400)
                return
            self._json(_plan_payload(url))
            return
        if parsed.path == "/api/jobs":
            self._json(_jobs_payload())
            return
        self._json({"error": "not found"}, 404)

    def do_POST(self) -> None:
        if urlparse(self.path).path != "/api/get":
            self._json({"error": "not found"}, 404)
            return
        try:
            length = int(self.headers.get("Content-Length") or 0)
            data = json.loads(self.rfile.read(length) or b"{}")
            url = (data.get("url") or "").strip()
            if not url:
                raise ValueError("url required")
            job = start_job(url, backend_name=data.get("backend"))
            self._json({"job": job}, 201)
        except (ValueError, RuntimeError, json.JSONDecodeError) as exc:
            self._json({"error": str(exc)}, 400)

    def log_message(self, fmt: str, *args) -> None:  # консоль не шумим
        pass


class QuietServer(ThreadingHTTPServer):
    """Без socket.getfqdn(): обратный DNS зависает в замороженном бинаре,
    и сервер молча не доходит до listen(). Локалхосту fqdn не нужен."""

    def server_bind(self):
        socketserver.TCPServer.server_bind(self)
        host, port = self.server_address[:2]
        self.server_name = host
        self.server_port = port


def serve(port: int = 7531, open_browser: bool = True) -> None:
    server = QuietServer(("127.0.0.1", port), Handler)
    url = f"http://127.0.0.1:{server.server_address[1]}/"
    print(f"anyget ui → {url}  (Ctrl+C — выход)")
    if open_browser:
        threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nbye")
