#!/usr/bin/env bash
# Re-create assets/footage, assets/music from the two LMU-MoWA videos in the team's Google Drive folder.
# Usage: bash tools/fetch_footage.sh   (needs curl + ffmpeg; host drive.usercontent.google.com allowed)
set -euo pipefail
cd "$(dirname "$0")/.."
SRC=${SRC:-.cache/src}; mkdir -p "$SRC" assets/footage assets/music
dl() { [ -s "$SRC/$1.mp4" ] || curl -sSL -o "$SRC/$1.mp4" "https://drive.usercontent.google.com/download?id=$2&export=download&confirm=t"; }
dl v1 17xFixD7X5Ee4YUzI14q1OfX99-CDmKgo   # 1. Final MoWA Launching.mp4
dl v2 1M1JWXCOTlQnMdxQrRKo_k2EWDlNoPqYs   # 2. LMU Digital Workflow.mp4
grep -v '^#' tools/cutlist.tsv | while IFS=$'\t' read -r n s a b u; do
  ffmpeg -v error -y -ss "$a" -to "$b" -i "$SRC/$s.mp4" -an -vf fps=30 -c:v libx264 -preset medium -crf 22 -g 15 -pix_fmt yuv420p -movflags +faststart "assets/footage/$n.mp4" </dev/null
done
ffmpeg -v error -y -ss 0 -to 15 -i "$SRC/v1.mp4" -vn -af "afade=t=out:st=13:d=2" -c:a aac -b:a 160k assets/music/intro_sting.m4a
python3 tools/make_bed.py "$SRC/v1.mp4" "$SRC/v2.mp4" assets/music/bed.m4a
echo "footage + music ready"
