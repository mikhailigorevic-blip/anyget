#!/usr/bin/env bash
# Собирает Debian-пакет: anyget_<version>_<arch>.deb (/usr/bin/anyget).
# Использование: make-deb.sh <version> <amd64|arm64>
set -euo pipefail

VERSION="${1:?usage: make-deb.sh <version> <arch>}"
ARCH="${2:?usage: make-deb.sh <version> <arch>}"
PKG="build/anyget_${VERSION}_${ARCH}"

mkdir -p "$PKG/DEBIAN" "$PKG/usr/bin"
cp dist/anyget "$PKG/usr/bin/anyget"
chmod 755 "$PKG/usr/bin/anyget"

INSTALLED_SIZE="$(du -sk "$PKG" | cut -f1)"
cat > "$PKG/DEBIAN/control" <<CONTROL
Package: anyget
Version: ${VERSION}
Section: utils
Priority: optional
Architecture: ${ARCH}
Maintainer: mikhailigorevic-blip <mikhailigorevic-blip@users.noreply.github.com>
Depends:
Homepage: https://github.com/mikhailigorevic-blip/anyget
Installed-Size: ${INSTALLED_SIZE}
Description: One entry, many downloaders
 Local orchestrator that routes a link to the best suited
 open-source download tool (yt-dlp, kineripper, ...).
CONTROL

dpkg-deb --build --root-owner-group "$PKG" "dist/anyget_${VERSION}_${ARCH}.deb"
echo "built: dist/anyget_${VERSION}_${ARCH}.deb"
