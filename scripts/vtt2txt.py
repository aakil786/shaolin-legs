"""Collapse a YouTube auto-sub VTT into deduplicated '[mm:ss] text' lines."""
import re
import sys

path = sys.argv[1]
ts_re = re.compile(r"^(\d\d):(\d\d):(\d\d)\.\d+ -->")
seen = set()
cur = None
for line in open(path, encoding="utf-8"):
    line = line.rstrip("\n")
    m = ts_re.match(line)
    if m:
        h, mi, s = map(int, m.groups())
        cur = f"{h * 60 + mi:02d}:{s:02d}"
        continue
    text = re.sub(r"<[^>]+>", "", line).strip()
    if not text or text.startswith(("WEBVTT", "Kind:", "Language:")) or text in seen:
        continue
    seen.add(text)
    print(f"[{cur}] {text}")
