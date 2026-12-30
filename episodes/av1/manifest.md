# Episode 56 — AV1 — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`. The owner's Mac mega build runs build_all.py, which consumes
exactly the inputs verified below; no finals are built on the VM
(prep-only mode, Dec 21, 2026).

Displayed as **Episode 56** (Video Codecs section, Episodes 52–57;
renumbered from 81 in the COLOR-FIRST order, Dec 21, 2026 — the
renumber pass regenerates the intro/outro cards; card hue follows the
DISPLAY number: hue(56) = 2.9°, golden-angle table in
build-tools/make_intro_cards.py).

STATUS (Dec 22, 2026): PREP COMPLETE, render-ready. Everything the
Mac build needs is in this folder and verified as listed below;
`out/` is intentionally absent.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026, used
VERBATIM — panels.py NARR diffed against script.md on Dec 21, 2026:
all four beats match exactly (755 words; 4 beats: 1 The
Royalty-Free Answer · 2 Bigger Blocks, More Directions · 3 Loop
Restoration and Film Grain · 4 A Still Picture and the Hardware
Wait; 8/5/9/8 sentences). No spoken episode numbers. Its two
relative references stay correct under the renumber: "the last
episodes followed two families: the MPEG line, from H.264 to
H.265, and the open line, from VP9 and its relatives" (Episodes
53–55, still immediately before) and "picking up where WebP left
the web stills story" (Episode 55 beat 4). Nothing needs
re-recording.

## Verified inputs
- Narration takes audio-umbrella/beat1–4.mp3 (Rueful Umbrella),
  raw takes −21.80 / −22.50 / −22.21 / −23.06 LUFS integrated,
  TP −0.81…−1.14 dBTP; build_umbrella's measured loudnorm chain
  targets −16 LUFS / −1.5 dBTP at build time.
- timings.json — ASR word onsets (faster-whisper; the "base" model
  was substituted under VM memory pressure on Dec 21, 2026 after the
  "small" model was OOM-killed twice; the source field in
  timings.json records this).
- clips/beat1–4.mp4 — 1280×720 animated clips rendered at full
  segment length: 74.63 / 76.87 / 78.87 / 80.53 s
  (ffprobe-verified, moov intact). Portrait segments are derived by
  build_umbrella from the landscape segments (this fork's design;
  no separate portrait clips exist, as in the produced rgbm/bc6h
  folders).
- subtitles/ — 8 language SRTs (en, es, fr, it, pa, pt-br, pt-pt,
  zh; EN 84 cues) plus av1.en.studio.srt; script.<lang>.md
  machine-draft translations written alongside.
- chapters.md — Intro 0:00; beats at 0:10 / 1:25 / 2:41 / 4:00
  (analytic, from fitted segment durations + the 10 s intro card).
- Intro/outro cards: present in folder; being regenerated for
  Episode 56 by the renumber pass (do not use the pre-renumber
  frames for verification).

## TRIM + FIRST BUILD + PACKAGE (Dec 30, 2026 — Ep100 in the 172 order)

Executed under the owner's Dec 29, 2026 pattern ruling ("Trim per
the sketches, then build and stage") for unbuilt sections.
Pre-trim sources backed up (md5 manifest verified) at
`files/hidden_files/video-codecs-trim-backup-2026-12-29/av1/`.

- **Trim:** 755 → **661 words** (beats 179/179/198/199 →
  179/179/152/151; sentences unchanged 8/5/9/8). Beat 3's grain
  passage compressed to one pass; beat 4's adoption tour shed its
  framing repeats (keeps Netflix, A17 Pro, RTX 40). Two trim
  rounds: round 1 landed 679 words, but the re-recorded takes
  spoke slower per word than the old takes (analytic projection
  302.9 s > the ~298 s checkpoint), so a second ~18-word pass
  was cut before building, per the checkpoint rule. The makers'
  "~30% better compression" claim and its "exact gain depends on
  the picture and the encoder" hedge are preserved verbatim.
- **Netflix fact fix (same pass, beat 4):** narration was "As of
  December twenty twenty-six, Netflix and YouTube both stream
  A V one to supported devices, Netflix reporting about thirty
  percent of its viewing in A V one" → now "As of late twenty
  twenty-six, Netflix reports more than a third of its viewing
  streams in A V one, and hardware decoding sits in chips, from
  Apple's A seventeen Pro to N V I D I A's R T X forty series
  cards, which encode it in hardware." The drawn chip changed in
  the same pass: "About 30% of Netflix viewing" / "Netflix's own
  reporting, December 2026" → "Over a third of Netflix viewing" /
  "Netflix's own reporting, 2026". Carried through panels.py,
  script.md, make_clips.py and all translation lists in
  make_subtitles.py (FR/ES/IT/PT-BR/ZH/PA; PT-PT derives).
- **Re-recorded:** beats 3 and 4 whole (Rueful Umbrella), deleted
  and re-taken twice (round-2 trim); beats 1–2 takes untouched.
- **Timings:** regenerated on the Mac with the SMALL model
  (timings.json source: "make_timings.py (faster-whisper small,
  word timestamps)"); sentence counts 8/5/9/8.
- **Cards:** regenerated title-only, v2 hue 221.0° (Video Codecs
  anchor 31.0°, position 5); settled frame verified — no episode
  number. HEADERS == panels TITLES verified in place.
- **Visual fixes (make_clips.py, per text-fix-patterns M1–M6):**
  HDR_CLEAR=3.0 + hdr_gate() on all four beat-start headlines
  (M1); _chip shrink-to-fit via _fit_font, max_w = box − 24 (M6)
  — fixes beat 1's spilling chip titles and the shared sub-line
  struck through the chips' bottom borders, and beat 3's grain
  chips' sub-lines spilling into each other / past the last chip;
  beat 2 superblock diagram shrunk (S 220 → 190, gy 240 → 230)
  so its bottom edge (y 420) clears its caption at y 452 (M3/M4);
  beat 4 Netflix chip text (above). No M2/M5 sites exist in this
  episode (single band line per scene, nothing else in
  y 585–640). Frame audit on the built landscape final (beat
  starts at local 0.3/2.75/3.8 + every collision window): all
  defects gone, headlines fully legible at 3.8 s, Netflix chip
  shows the corrected figure.
- **Build:** Mac, under the build lock; stale clips/frames
  deleted, all 4 beats re-rendered (driver repointing FB/FR to
  ~/Library/Fonts DejaVu), then clean_all.py av1 +
  build_all.py av1 (ffmpeg-full first in PATH) — SUMMARY OK,
  JOIN DONE (log: ~/build-log-vc-av1.txt on the Mac).
- **Finals:** landscape and portrait with-intro-outro both
  **292.733 s** (≤ 300.0 ✓), exactly **8 subtitle streams**
  each; pulled back to the VM md5-verified against the Mac
  masters (landscape cde957723ea746f31b7850c90f2c6dad,
  portrait f9ea3a5223ab0f7928814390f03d88a5). True fitted beat
  starts: 0:10 / 1:25 / 2:41 / 3:43 (chapters.md updated).
- **Package:** `files/publishing/staging/video-codecs-section/
  ep100-av1/` — landscape master (md5 above), subtitles/ with
  16 files (8 plain + 8 studio at +10.000 s; the EN studio file
  is the join-produced av1.en.studio.srt, and the +10 s
  derivation byte-matches it), thumbnail.png (title-only card
  frame at 6.5 s), description.txt (Ep100, chapters at true
  fitted starts, Ep99/Ep101 neighbours on the master-playlist
  placeholder). NOT uploaded — packaging only.
