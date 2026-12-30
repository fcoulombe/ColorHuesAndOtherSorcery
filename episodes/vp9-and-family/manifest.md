# Episode 55 — VP9 — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`. The owner's Mac mega build runs build_all.py, which consumes
exactly the inputs verified below; no finals are built on the VM
(prep-only mode, Dec 21, 2026).

Displayed as **Episode 55** (Video Codecs section, Episodes 52–57;
renumbered from 80 in the COLOR-FIRST order, Dec 21, 2026 — the
renumber pass regenerates the intro/outro cards; card hue follows the
DISPLAY number: hue(55) = 225.4°, golden-angle table in
build-tools/make_intro_cards.py).

STATUS (Dec 22, 2026): PREP COMPLETE, render-ready. Everything the
Mac build needs is in this folder and verified as listed below;
`out/` is intentionally absent.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026, used
VERBATIM — panels.py NARR diffed against script.md on Dec 21, 2026:
all four beats match exactly (735 words; 4 beats: 1 A Codec Bought
and Opened · 2 Royalty Free, on Stated Terms · 3 YouTube and the
Browsers · 4 WebP, the Stills Branch; 7/7/8/8 sentences). No spoken
episode numbers and no placement references, so the renumber
invalidates nothing and no re-recording is needed. (Beat 4's WebP
stills story is picked up by Episode 56, AV1 — order preserved by
the renumber.)

## Verified inputs
- Narration takes audio-umbrella/beat1–4.mp3 (Rueful Umbrella),
  raw takes −20.88 / −22.66 / −22.40 / −21.57 LUFS integrated,
  TP −0.69…−1.09 dBTP; build_umbrella's measured loudnorm chain
  targets −16 LUFS / −1.5 dBTP at build time.
- timings.json — ASR word onsets (faster-whisper; the "base" model
  was substituted under VM memory pressure on Dec 21, 2026 after the
  "small" model was OOM-killed twice; the source field in
  timings.json records this).
- clips/beat1–4.mp4 — 1280×720 animated clips rendered at full
  segment length: 75.17 / 82.50 / 79.63 / 71.83 s
  (ffprobe-verified, moov intact). Portrait segments are derived by
  build_umbrella from the landscape segments (this fork's design;
  no separate portrait clips exist, as in the produced rgbm/bc6h
  folders).
- subtitles/ — 8 language SRTs (en, es, fr, it, pa, pt-br, pt-pt,
  zh; EN 87 cues) plus vp9-and-family.en.studio.srt;
  script.<lang>.md machine-draft translations written alongside.
- chapters.md — Intro 0:00; beats at 0:10 / 1:25 / 2:47 / 4:07
  (analytic, from fitted segment durations + the 10 s intro card).
- Intro/outro cards: present in folder; being regenerated for
  Episode 55 by the renumber pass (do not use the pre-renumber
  frames for verification).

## Trim + first build + staging package (Dec 29–30, 2026)

Built under the owner's Dec 29, 2026 pattern ruling ("Trim per the
sketches, then build and stage") for unbuilt sections. Pre-trim
backup: files/hidden_files/video-codecs-trim-backup-2026-12-29/
vp9-and-family/ (MD5SUMS.txt verified).

- TRIM: 735 → 654 words (beats 175/185/199/176 → 134/185/159/176;
  sentences unchanged 7/7/8/8). Cuts taken from beats 1 and 3 only,
  per the prep sketch. Beat 2 is UNTOUCHED — the WebM patent-grant
  terms stay verbatim ("perpetual, worldwide, non-exclusive,
  no-charge, royalty-free and irrevocable", the
  litigation-termination exception sentence, and the "patents
  Google holds that its WebM implementations necessarily use"
  scope). Beat 4 untouched (WebP 39% stays attributed to Google's
  own test). The sketch target was ~673, but the analytic
  projection at 673 words (fitted takes/0.92 + TAIL_PAD + ~17 s
  cards) came to ~304 s — over the ~298 s checkpoint — so ~19
  further words came out of beats 1/3 in a second pass, landing
  at 654 with a 296.4 s projection. panels.py NARR and script.md
  match exactly; make_subtitles.py translation lists (FR/ES/IT/
  PT-BR/ZH/PA; PT-PT derives) updated for every changed sentence,
  per-beat sentence counts match EN in all 8 languages.
- RE-RECORD: beats 1 and 3 re-recorded whole (Rueful Umbrella, no
  splices); beats 2 and 4 keep their Dec 21, 2026 takes.
- TIMINGS: re-run on the Mac with the SMALL model
  (timings.json source: "make_timings.py (faster-whisper small,
  word timestamps)"); pulled back md5-verified.
- CARDS: regenerated title-only, v2 hue 83.5° (Video Codecs anchor
  31.0°, position 4) via make_intro_cards.py / make_outro_cards.py;
  settled frame verified (title only, no episode number).
- VISUAL FIXES (make_clips.py only, per text-fix-patterns
  2026-12-27): M1 hdr_gate (HDR_CLEAR=3.0) on all four beat-start
  headlines; M6 shrink-to-fit in _chip (max_w = box width − 24);
  M3 beat-1 chip row spread/widened (x=40+i*410, w=380 — was
  70+i*380, w=350) fixing the three-chip pile-up ("On2VP8" title
  overlap, garbled sub-lines, third chip text off the right edge);
  beat-3 "Chrome and Firefox shipped it" chip fixed by the M6
  shrink; M5 precaution — beat-4 "Later:" line moved y 580 → 568,
  clear of the y 585–640 band zone. No M2 sites (no successive
  same-baseline band lines). Drawing model is RGBA with alpha
  compositing, so alpha gates render (no paint-pass hard gates
  needed). build_umbrella.py HEADERS == panels.py TITLES verified
  in place (no change).
- BUILD: Mac, under /tmp/chaos-build-lock, stale clips for all
  four beats deleted first, clips re-rendered via a driver
  repointing FB/FR to ~/Library/Fonts DejaVu, then clean_all.py +
  build_all.py (ffmpeg-full first in PATH). Log:
  ~/build-log-vc-vp9.txt — JOIN DONE, SUMMARY OK. (Note: a stale
  lock left by a dead process at 00:28 EST, with no build process
  running anywhere, was removed once so the waiting crews could
  proceed.)
- FINALS (Mac canonical, md5-verified to the VM):
  landscape with-intro-outro 296.433 s, 8 subtitle streams,
  md5 0957bdc54662040e22a5738401fffb70;
  portrait with-intro-outro 296.500 s, 8 subtitle streams,
  md5 7c36e1626b5991bc8e3ca28813ebf01b. Both ≤ 300.0 s.
- FRAME AUDIT on the built landscape final: beat-start series
  (local 0/0.3/1.5/2.6/2.75/2.9/3.2/3.8 s) for all four beats —
  pill alone in the top zone until 2.9 s, headlines fully legible
  at 3.8 s (beat 1's second headline, anchored at A[1]=3.78 s,
  verified fully legible at 4.6 s); beat-1 chip row and beat-3
  chips settled frames clean, all text inside its box.
- PACKAGE: files/publishing/staging/video-codecs-section/
  ep99-vp9-and-family/ — landscape master (md5 above), subtitles/
  with 16 files (8 plain from the build + 8 studio files shifted
  +10.000 s; the EN studio derivation byte-matches the episode's
  own join-produced en.studio.srt), thumbnail.png (intro-card
  frame at 6.5 s from the master, title-only v2), description.txt
  (Episode 99, chapters at true fitted beat starts 0:10/1:11/
  2:33/3:37, Previous Ep98 H.265 / Next Ep100 AV1 on the master
  playlist placeholder). NOT uploaded — packaging only.
