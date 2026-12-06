"""Исполнитель: проверить наличие бекендов и запустить выбранный.

Бекенды вызываются отдельными процессами — архитектурный принцип:
мы не линкуем чужой код и не наследуем чужие лицензии и баги.
"""
from __future__ import annotations

import shutil
import subprocess

from anyget.registry import Backend


def availability(backends: list[Backend]) -> set[str]:
    return {b.name for b in backends if shutil.which(b.binary)}


def build_argv(backend: Backend, url: str, out_dir: str) -> list[str]:
    argv = [backend.binary]
    for arg in backend.args_template:
        argv.append(arg.format(url=url, out=out_dir))
    return argv


def run(backend: Backend, url: str, out_dir: str, dry_run: bool = False) -> int:
    argv = build_argv(backend, url, out_dir)
    if dry_run:
        print("  dry-run, would exec:", " ".join(argv))
        return 0
    result = subprocess.run(argv)
    return result.returncode


def backend_version(binary: str) -> str | None:
    """Версия инструмента, если он умеет её сообщить."""
    if not shutil.which(binary):
        return None
    for flag in ("--version", "-version"):
        try:
            result = subprocess.run([binary, flag], capture_output=True,
                                    text=True, timeout=15)
            first = (result.stdout or result.stderr).strip().splitlines()
            if first:
                return first[0][:120]
        except (subprocess.TimeoutExpired, OSError):
            continue
    return "?"
