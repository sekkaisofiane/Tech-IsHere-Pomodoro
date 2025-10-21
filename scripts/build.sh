#!/usr/bin/env bash
# Exécuter depuis la racine du dépôt
set -euo pipefail

APP_NAME=tech_ishere_pomodoro
SRC_MAIN=tech_ishere_pomodoro/src/__main__.py

pyinstaller --name "$APP_NAME" \
  --windowed --onefile --noconfirm \
  -p tech_ishere_pomodoro/src \
  "$SRC_MAIN"

echo "Build terminé : voir dist/"