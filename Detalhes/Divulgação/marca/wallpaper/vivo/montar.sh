#!/bin/bash
# Compila o papel de parede vivo em ~/Applications/Nexus Vivo.app. Uso: ./montar.sh
set -e
cd "$(dirname "$0")"; A="$HOME/Applications/Nexus Vivo.app"; T="$(mktemp -d)/Nexus Vivo.app"
mkdir -p "$T/Contents/MacOS" "$T/Contents/Resources" "$HOME/Applications"
swiftc -O NexusVivo.swift -o "$T/Contents/MacOS/NexusVivo"
cat cena.json > "$T/Contents/Resources/cena.json"
for t in claro escuro; do cat "../Wallpaper MacBook vivo ($t).png" > "$T/Contents/Resources/fundo-$t.png"; done
cat > "$T/Contents/Info.plist" <<P
<?xml version="1.0" encoding="UTF-8"?><!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict><key>CFBundleIdentifier</key><string>nexus.papel-de-parede-vivo</string><key>CFBundleName</key><string>Nexus Vivo</string>
<key>CFBundleExecutable</key><string>NexusVivo</string><key>CFBundlePackageType</key><string>APPL</string><key>LSUIElement</key><true/><key>NSHighResolutionCapable</key><true/></dict></plist>
P
codesign -s - --force "$T"
rm -rf "$A"; mv "$T" "$A"; echo "pronto: $A"
