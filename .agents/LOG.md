# LOG

## 2026-12-02: Claude (Opus 5.5)
- Built a phone guide from the YouTube video 8iB3Q93bwro (6 Shaolin leg stances plus the rooster test and a 4-week plan).
- Downloaded the video and auto-subs with a venv yt-dlp. The system yt-dlp failed with HTTP 400 "Precondition check failed".
  Requesting subs and the video together got a 429, so they were fetched separately.
- Made per-chapter contact sheets (`scripts/sheets.sh`), picked Start/Middle/End frames by eye,
  then exported them at 960 px (`scripts/export.sh`, `work/final.txt`).
- Wrote the text from the transcript and the video description. Built one embedded-image HTML file (`scripts/build.py`).
- Kept the video's on-screen labels in the pictures (e.g. "NOW SINK") on purpose, because they work as extra cues.
- Files: scripts/{vtt2txt.py,sheets.sh,frames.sh,export.sh,build.py}, work/*, site/*.

## 2026-12-02 (later): Claude (Opus 5.5)
- Fixed: the rooster-test stopwatch reset to its label when stopped, so the time was never shown. Now it keeps the final time, lists the last 2 runs (Leg 1 / Leg 2) and shows the score (weaker leg + level). Tested with headless Chrome using work/test.html (made by scripts/make_test.py, which clicks the button automatically).

## 2026-12-02 (later): Claude (Opus 5.5)
- Published on GitHub Pages (repo aakil786/shaolin-legs, main:/docs). The user found OneDrive opened the HTML in its own viewer, not Chrome, so a URL plus Add to Home screen is simpler.
- Added manifest.webmanifest, icons (cropped from the golden rooster frame) and sw.js (network-first, so updates still arrive, and it works offline in the gym).
- Build output moved from site/shaolin-legs.html to docs/index.html. The frame list moved from work/final.txt to scripts/frames.txt (work/ is gitignored).
