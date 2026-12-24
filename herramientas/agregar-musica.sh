#!/usr/bin/env bash
# Pone la música de fiestas (assets/musica-fiestas.m4a) a un MP4 ya renderizado, recortada a la duración del video con fade out.
# Uso: herramientas/agregar-musica.sh <entrada.mp4> <salida.mp4>
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1")
ffmpeg -v error -y -i "$1" -i "$REPO/assets/musica-fiestas.m4a" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k \
  -af "afade=t=out:st=$(python3 -c "print(max(0,$D-1.5))"):d=1.5" -t "$D" -movflags +faststart "$2"
