#!/usr/bin/env bash
# Собирает macOS-установщик: anyget-setup-v<version>-macos-arm64.pkg
# Двойной клик → Installer кладёт бинарник в /usr/local/bin
# и настоящую иконку anyget.app в /Программы.
set -euo pipefail

VERSION="${1:?usage: make-pkg.sh <version>}"
STAGE="build/pkg-root"

mkdir -p "$STAGE/usr/local/bin"
cp dist/anyget "$STAGE/usr/local/bin/anyget"
chmod 755 "$STAGE/usr/local/bin/anyget"

# --- обёртка anyget.app: двойной клик по иконке = локальный web-UI в браузере ---
APP="$STAGE/Applications/anyget.app/Contents"
mkdir -p "$APP/MacOS"
cat > "$APP/MacOS/anyget-ui" <<'LAUNCH'
#!/bin/bash
# Запуск локального web-UI anyget; консоль-лог пишется в ~/Library/Logs/anyget-ui.log
exec /usr/local/bin/anyget ui
LAUNCH
chmod 755 "$APP/MacOS/anyget-ui"

cat > "$APP/Info.plist" <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN"
 "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>CFBundleName</key>              <string>anyget</string>
  <key>CFBundleDisplayName</key>       <string>anyget</string>
  <key>CFBundleIdentifier</key>        <string>com.github.mikhailigorevic-blip.anyget.ui</string>
  <key>CFBundlePackageType</key>       <string>APPL</string>
  <key>CFBundleExecutable</key>        <string>anyget-ui</string>
  <key>CFBundleShortVersionString</key><string>${VERSION}</string>
  <key>CFBundleVersion</key>           <string>${VERSION}</string>
  <key>LSMinimumSystemVersion</key>    <string>10.13</string>
  <key>NSHighResolutionCapable</key>   <true/>
</dict>
</plist>
PLIST

pkgbuild \
  --root "$STAGE" \
  --component-plist "$(dirname "$0")/components.plist" \
  --identifier "com.github.mikhailigorevic-blip.anyget" \
  --version "$VERSION" \
  --install-location "/" \
  "dist/anyget-setup-v${VERSION}-macos-arm64.pkg"

echo "built: dist/anyget-setup-v${VERSION}-macos-arm64.pkg (binary + anyget.app)"
