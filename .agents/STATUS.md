# STATUS: workout-guide

**Goal:** A phone-friendly guide built from the YouTube video "Shaolin Monks Never Did Squats. 6 Leg Stances at 72"
(Grandpa Iron, https://www.youtube.com/watch?v=8iB3Q93bwro). It has one page per exercise, each with Start/Middle/End pictures and a short how-to.

## Done (2026-12-02)
- Live at **https://aakil786.github.io/shaolin-legs/** (GitHub Pages, served from `main` → `/docs`, public repo).
  On the phone: open it in Chrome, then ⋮ → Add to Home screen. A service worker caches it so it also works offline.
- `docs/index.html`: a single self-contained page (images embedded). It has 8 swipeable pages: Rooster Test, Bow, Empty,
  Drop, Front Kick, Plum Blossom, Golden Rooster, and the 4-week plan.
  - Each page has a hold timer; the Rooster Test page has a stopwatch that records Leg 1, Leg 2 and the score.
  - `#N` in the URL opens page N.

## Rebuild and publish
1. Edit the text or captions in `scripts/build.py` (the `PAGES` list).
2. To change a picture, edit its timestamp in `scripts/frames.txt`, then run `bash scripts/export.sh scripts/frames.txt`.
   This needs the video in `dl/`, which is gitignored; re-download it with `.venv/bin/yt-dlp`.
3. `python3 -I scripts/build.py site/img docs/index.html`
4. Commit and push. Pages redeploys in about 1 minute.
5. If phones keep showing an old version, bump `CACHE` in `docs/sw.js`.

## Notes
- The system yt-dlp is too old for YouTube. Use `.venv/bin/yt-dlp` instead.
- The site is public. Nobody will find it by browsing, but anyone with the link can see it.
