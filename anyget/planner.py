"""Планер: проранжировать бекенды под конкретную ссылку.

Арифметика пока локальная и бесхитростная:
  +100  домен ссылки совпал с профилем бекенда
  +10   за каждый общий медиатип-намёк
   +1   универсальный бекенд (без доменного профиля) —
        страховка, а не первый выбор
"""
from __future__ import annotations

from dataclasses import dataclass

from anyget.probe import Probe
from anyget.registry import Backend


def _domain_matches(host: str, patterns: list[str]) -> bool:
    for pattern in patterns:
        pattern = pattern.lower().lstrip(".")
        if host == pattern or host.endswith("." + pattern):
            return True
    return False


@dataclass
class PlanEntry:
    backend: Backend
    score: int
    available: bool      # бинарник найден в PATH
    reasons: list[str]

    @property
    def rank(self) -> str:
        if self.score >= 100:
            return "specialist"
        if self.score > 0:
            return "capable"
        return "fallback"


def score_backend(backend: Backend, probe: Probe, available: set[str]) -> PlanEntry:
    reasons: list[str] = []
    score = 0

    if _domain_matches(probe.host, backend.match_domains):
        score += 100
        reasons.append(f"domain match: {probe.host}")

    overlap = set(backend.match_media) & set(probe.media_hints)
    if overlap:
        score += 10 * len(overlap)
        reasons.append(f"media hints: {', '.join(sorted(overlap))}")

    if not backend.match_domains:
        score += 1
        reasons.append("universal fallback")

    if not reasons:
        reasons.append("no signals, last resort")

    return PlanEntry(
        backend=backend,
        score=score,
        available=backend.name in available,
        reasons=reasons,
    )


def plan(backends: list[Backend], probe: Probe, available: set[str]) -> list[PlanEntry]:
    entries = [score_backend(b, probe, available) for b in backends]
    # сначала счёт, потом доступность: специалист без бинарника
    # остаётся видимым в плане — как подсказка, чего не хватает
    entries.sort(key=lambda e: (-e.score, -int(e.available), e.backend.name))
    return entries


def pick(entries: list[PlanEntry]) -> PlanEntry | None:
    for entry in entries:
        if entry.available and entry.score > 0:
            return entry
    for entry in entries:
        if entry.available:
            return entry
    return None
