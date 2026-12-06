"""Разбор ссылки: извлечь из неё факты, достаточные для плана.

Слой честный и дешёвый — только то, что видно из самого URL,
без единого сетевого запроса. Сетевой снифинг манифестов —
привилегия следующей версии.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from urllib.parse import urlparse

# маркеры медиатипа в path/query ссылки; порядок = приоритет
_MEDIA_MARKERS = {
    "video": ("m3u8", "mpd", ".mp4", ".mkv", ".webm", "video", "watch",
              "embed", "lesson", "stream", "lecture"),
    "audio": (".mp3", ".m4a", ".flac", ".wav", "audio", "podcast", "track"),
    "image": (".jpg", ".jpeg", ".png", ".webp", "gallery", "album", "photo"),
    "doc":   (".pdf", ".epub", ".mobi", "docs", "document"),
}


@dataclass
class Probe:
    url: str
    host: str = ""
    tld: str = ""
    media_hints: list[str] = field(default_factory=list)

    def as_dict(self) -> dict:
        return {
            "url": self.url,
            "host": self.host,
            "tld": self.tld,
            "media_hints": self.media_hints,
        }


def probe_url(url: str) -> Probe:
    parsed = urlparse(url if "://" in url else f"https://{url}")
    host = (parsed.hostname or "").lower()
    tld = host.rsplit(".", 1)[-1] if "." in host else ""

    haystack = (parsed.path or "").lower() + "?" + (parsed.query or "").lower()
    hints = [media for media, keys in _MEDIA_MARKERS.items()
             if any(key in haystack for key in keys)]

    return Probe(url=url, host=host, tld=tld, media_hints=hints)
