#!/usr/bin/env bash
# Check and install the audio/video tooling used by AI Signal Daily and the Muslim channel.
set -u
ok(){ printf "  OK   %s\n" "$1"; }; miss(){ printf "  MISS %s\n" "$1"; }
echo "== binaries"; for b in ffmpeg ffprobe node python3 git; do command -v $b >/dev/null && ok $b || miss $b; done
echo "== python packages"
for p in numpy scipy PIL cv2 playwright soundfile; do
  python3 -c "import $p" 2>/dev/null && ok $p || { miss $p; case $p in PIL) n=pillow;; cv2) n=opencv-python-headless;; *) n=$p;; esac; pip install -q --break-system-packages $n 2>&1 | tail -1; }
done
echo "== chromium for Playwright"
python3 - <<'PY' 2>/dev/null || { echo "  MISS chromium: running playwright install chromium"; python3 -m playwright install chromium 2>&1 | tail -2; }
from playwright.sync_api import sync_playwright
with sync_playwright() as p: b=p.chromium.launch(); b.close(); print("  OK   chromium launches")
PY
echo "== fonts (Arabic needed for the Muslim channel)"
fc-list 2>/dev/null | grep -qiE "amiri|naskh" && ok "Arabic font" || miss "Arabic font (add Amiri or Noto Naskh Arabic to tools/fonts/)"
echo "== NOT installable here (use the Higgsfield sandbox): faster-whisper (captions.py), Earshot (sound check + nature beds)"
echo "   Setup there: unset PYTHONPATH; python3 -m venv /home/user/ext/es; pip install torch (CPU) + -e earshot[listen,measure,images]"
