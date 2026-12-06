#!/usr/bin/env bash
# Собирает macOS-установщик: anyget-setup-v<version>-macos-arm64.pkg
# Двойной клик → стандартный Installer кладёт бинарник в /usr/local/bin.
set -euo pipefail

VERSION="${1:?usage: make-pkg.sh <version>}"
STAGE="build/pkg-root"

mkdir -p "$STAGE/usr/local/bin"
cp dist/anyget "$STAGE/usr/local/bin/anyget"
chmod 755 "$STAGE/usr/local/bin/anyget"

pkgbuild \
  --root "$STAGE" \
  --identifier "com.github.mikhailigorevic-blip.anyget" \
  --version "$VERSION" \
  --install-location "/" \
  "dist/anyget-setup-v${VERSION}-macos-arm64.pkg"

echo "built: dist/anyget-setup-v${VERSION}-macos-arm64.pkg"
