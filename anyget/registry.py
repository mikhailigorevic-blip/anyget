"""Реестр бекендов.

Бекенд — декларативный JSON-дескриптор: что умеет инструмент,
на каких доменах он силён, как его позвать и где он живёт.
Реестр — белый список: кураторский, ничего не подключается само.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

BACKENDS_DIR = Path(__file__).parent / "backends"


@dataclass
class Backend:
    name: str
    description: str
    binary: str                     # команда, которой зовётся инструмент
    install_hint: str               # что показать, если его нет
    source: str = ""                # родной репозиторий
    license: str = ""
    match_domains: list[str] = field(default_factory=list)   # домены или суффиксы
    match_media: list[str] = field(default_factory=list)     # медиатипы из намёков URL
    supports: list[str] = field(default_factory=list)
    args_template: list[str] = field(default_factory=list)   # плейсхолдеры: {url}, {out}

    @classmethod
    def from_dict(cls, data: dict) -> "Backend":
        allowed = set(cls.__dataclass_fields__)
        return cls(**{k: v for k, v in data.items() if k in allowed})


def load_backends() -> list[Backend]:
    backends = []
    for path in sorted(BACKENDS_DIR.glob("*.json")):
        backends.append(Backend.from_dict(json.loads(path.read_text(encoding="utf-8"))))
    return backends
