#!/usr/bin/env python3
"""Точка входа для сборки одним бинарником (PyInstaller).

В рантайме не используется — только как лончер для упаковки.
"""
from anyget.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
