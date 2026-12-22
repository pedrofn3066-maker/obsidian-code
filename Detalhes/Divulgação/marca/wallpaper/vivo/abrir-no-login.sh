#!/bin/bash
# Faz o Nexus Vivo abrir sozinho no login. Uso: ./abrir-no-login.sh        Para desfazer: ./abrir-no-login.sh --desfazer
set -e
N=nexus.papel-de-parede-vivo; P="$HOME/Library/LaunchAgents/$N.plist"
launchctl bootout "gui/$(id -u)/$N" 2>/dev/null || true
if [ "$1" = "--desfazer" ]; then rm -f "$P"; echo "não abre mais sozinho"; exit 0; fi
mkdir -p "$HOME/Library/LaunchAgents"
cat > "$P" <<X
<?xml version="1.0" encoding="UTF-8"?><!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict><key>Label</key><string>$N</string><key>RunAtLoad</key><true/>
<key>ProgramArguments</key><array><string>/usr/bin/open</string><string>-g</string><string>$HOME/Applications/Nexus Vivo.app</string></array></dict></plist>
X
plutil -lint "$P"; launchctl bootstrap "gui/$(id -u)" "$P"; echo "abre sozinho no login"
