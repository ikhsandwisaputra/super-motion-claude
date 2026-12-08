#!/bin/bash
# Bersihkan render perantara & aset mentah. Export final aman di IKHSAN-YOUTUBE/EXPORT
set -e
cd /home/ikhsands/Proyek/super-motion-claude-ikhsan
n=$(ls IKHSAN-YOUTUBE/EXPORT/*.mp4 | wc -l); [ "$n" -ge 12 ] || { echo "Export final cuma $n, batal"; exit 1; }
df -h / | tail -1
mkdir -p IKHSAN-YOUTUBE/_belum-final && mv -n aset/hacker-indonesia-vs-pemerintah-dunia IKHSAN-YOUTUBE/_belum-final/ 2>/dev/null || true
rm -rf aset
rm -rf IKHSAN-YOUTUBE/*/{build,assets,node_modules,out}
rm -rf /home/ikhsands/.cache/uv
df -h / | tail -1
