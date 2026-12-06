"""CLI-фронтенд anyget: which / get / doctor / backends."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from anyget import __version__
from anyget.planner import plan, pick
from anyget.probe import probe_url
from anyget.registry import load_backends
from anyget.runner import availability, backend_version, run
# на верхнем уровне: ленивый импорт PyInstaller не находит и не пакует модуль
from anyget.ui import serve


def _print_plan(entries, probe, as_json: bool = False) -> None:
    if as_json:
        payload = {
            "probe": probe.as_dict(),
            "plan": [
                {
                    "backend": e.backend.name,
                    "score": e.score,
                    "rank": e.rank,
                    "available": e.available,
                    "reasons": e.reasons,
                }
                for e in entries
            ],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return

    print(f"probe: host={probe.host or '?'}  media_hints={probe.media_hints or '-'}")
    print()
    for e in entries:
        mark = "ok  " if e.available else "MISS"
        print(f"  [{mark}] {e.backend.name:<14} score={e.score:<4} {e.rank}")
        for reason in e.reasons:
            print(f"          · {reason}")
        if not e.available:
            print(f"          · install: {e.backend.install_hint}")


def cmd_which(args) -> int:
    backends = load_backends()
    entries = plan(backends, probe_url(args.url), availability(backends))
    _print_plan(entries, probe_url(args.url), as_json=args.json)
    chosen = pick(entries)
    if chosen:
        print(f"\nchosen: {chosen.backend.name} "
              f"({'installed' if chosen.available else 'NOT installed'})")
    else:
        print("\nno available backend: install something from the plan above")
    return 0


def cmd_get(args) -> int:
    backends = load_backends()
    probe = probe_url(args.url)
    entries = plan(backends, probe, availability(backends))

    chosen = None
    if args.backend:
        for e in entries:
            if e.backend.name == args.backend:
                chosen = e
                break
        if chosen is None:
            print(f"unknown backend: {args.backend}")
            return 2
    else:
        chosen = pick(entries)

    if chosen is None:
        print("no available backend for this link; see `anyget which <url>`")
        return 3
    if not chosen.available:
        print(f"'{chosen.backend.name}' is not installed:\n  {chosen.backend.install_hint}")
        return 4

    out_dir = Path(args.out).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    print(f"get: {probe.url}\n  backend: {chosen.backend.name}\n  out:     {out_dir}")
    return run(chosen.backend, probe.url, str(out_dir), dry_run=args.dry_run)


def cmd_doctor(args) -> int:
    backends = load_backends()
    avail = availability(backends)
    print(f"anyget {__version__}  ·  python {sys.version.split()[0]}")
    print()
    for b in backends:
        mark = "ok  " if b.name in avail else "MISS"
        version = backend_version(b.binary) if b.name in avail else "-"
        print(f"  [{mark}] {b.name:<14} {version}")
        if b.name not in avail:
            print(f"          · install: {b.install_hint}")
    return 0


def cmd_backends(args) -> int:
    for b in load_backends():
        domains = ", ".join(b.match_domains) if b.match_domains else "universal"
        print(f"{b.name} [{b.license}]  {domains}")
        print(f"  {b.description}")
        print(f"  source: {b.source}")
    return 0


def cmd_ui(args) -> int:
    serve(port=args.port, open_browser=not args.no_browser)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="anyget",
        description="One entry, many downloaders: routes a link to the best suited open-source tool.",
    )
    parser.add_argument("--version", action="version", version=f"anyget {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_which = sub.add_parser("which", help="show the routing plan for a URL, download nothing")
    p_which.add_argument("url")
    p_which.add_argument("--json", action="store_true", help="machine-readable output")
    p_which.set_defaults(func=cmd_which)

    p_get = sub.add_parser("get", help="download via the best (or chosen) backend")
    p_get.add_argument("url")
    p_get.add_argument("--out", default="./downloads", help="output directory")
    p_get.add_argument("--backend", help="force a specific backend by name")
    p_get.add_argument("--dry-run", action="store_true", help="print the command, do not run")
    p_get.set_defaults(func=cmd_get)

    p_doctor = sub.add_parser("doctor", help="check installed backends and versions")
    p_doctor.set_defaults(func=cmd_doctor)

    p_backends = sub.add_parser("backends", help="list the backend registry")
    p_backends.set_defaults(func=cmd_backends)

    p_ui = sub.add_parser("ui", help="local web UI: paste a link, download (127.0.0.1)")
    p_ui.add_argument("--port", type=int, default=7531)
    p_ui.add_argument("--no-browser", action="store_true", help="do not open the browser")
    p_ui.set_defaults(func=cmd_ui)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
