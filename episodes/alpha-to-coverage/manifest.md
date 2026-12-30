# What is Alpha-to-Coverage? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`. Timings come from `make_timings.py` (faster-whisper small,
run on the Mac); narration takes in `audio-umbrella/` were recorded
with `build-tools/umbrella_record.py`.

Produced Dec 30, 2026 under the owner's commission of Dec 30, 2026
(10:44 EST): "Keep producing what you haven't produced." Final flat
position: **Episode 112**, Anti-Aliasing section (109–114), position
4 of 6 — between Ep111 MSAA and Ep113 FXAA. Authored from scratch;
no alpha-to-coverage folder existed before this production.

## Script

- 540 narration words (complex-topic target ~530, cap ~660),
  verified BEFORE recording. 4 beats, 30 sentences (7/10/7/6).
- Beat titles: The Cut That Gets No Blend · Alpha Becomes Coverage ·
  The Resolve Does the Blending · Five Levels and a Dither.
- Cross-references per the current order: opens on Ep111 MSAA's
  alpha-test confession (quoted back, not numbered), names
  Episode Twenty-Eight (Screen-Door) for the screen-door lineage,
  closes with the FXAA handoff. No front-running of unshipped
  material.

## Claims audit (BEFORE recording; full record in source.md)

Primary sources: OpenGL 4.5 Specification §17.3.3 and Microsoft
Direct3D 11 documentation, "Configuring Blending Functionality —
Alpha-To-Coverage". Every load-bearing claim is anchored there:
alpha → temporary coverage mask, ANDed with geometric coverage,
count proportional to alpha (clamped [0,1]); n samples give n+1
coverage levels; covered samples written with color and depth like
opaque geometry, so the MSAA resolve produces the blend and no
sorting is needed. One draft assumption was WRONG and corrected
before recording: neither specification pins which samples are
chosen — GL requires no specific algorithm ("pseudo-random in
nature… can and probably should be different at different pixel
locations"), D3D fixes only the endpoints and monotonic increase.
The script teaches exactly that. Microsoft's own text sanctions
the screen-door connection and the foliage use case. Withheld
(no clean primary source): vendor pattern tables, origin dates /
first hardware (the script makes no origin claim), alpha-to-one,
SV_Coverage / gl_SampleMask, centroid sampling.

## Recording and timings

- Rueful Umbrella (avocado_v2:vd2_somber_umbrella), whole beats.
  Raw takes: 44.040 / 62.640 / 55.760 / 47.280 s.
- ASR timings on the Mac (faster-whisper small): speech_end
  47.522 / 67.630 / 60.326 / 50.848 s (fitted timeline).
- TAIL_PAD = {1: 0.38, 2: 0.27, 3: 0.45} (0.73 s total tail,
  beats 1–3), mirrored in panels.py, make_clips.py,
  build_umbrella.py.
- Segment durations: 48.250 / 68.357 / 61.059 / 51.391 s;
  plain cut 229.100 s.

## Cards

- Title-only, no episode number (Dec 26, 2026 ruling), intro ==
  outro hue. hue_for('alpha-to-coverage') = 5.3° nominal
  (Anti-Aliasing anchor 312.8° + 3 × 137.508°); measured from the
  rendered cards: 32.0° landscape / 32.4° portrait (the fleet's
  ~+27° sting offset; cf. MSAA nominal 227.8° → measured 255.2°).
- The landscape card first rendered with a mid-word title break
  ("Alpha-to-Coverag / e?"): the fit_title three-line rescue in
  build-tools/make_intro_cards.py accepted a wrap produced by
  wrap()'s hard-split safety net. Fixed in the generator (the
  rescue now rejects wraps whose lines contain non-word
  fragments); the card re-rendered as "What is /
  Alpha-to-Coverage?" — verified from the rendered frame.

## Visuals

All coverage on screen is computed, not drawn: the leaf's true
per-pixel coverage is supersampled from its signed-distance
field; the followed edge pixel's eight real sample points split
3/8; the beat-3 plate is a true per-sample resolve of leaf over
hedge over background; the beat-4 ramps are the actual
quantizations (5 levels at 4 samples, 9 at 8); the grain disc is
a real 4×4 Bayer ordered dither whose phase rolls (the shimmer).
Dec 27, 2026 gating throughout (header pill hdr_gate, band lines
end-gated, one owner per bottom baseline); chips land on the
spoken word. HEADERS = list(panels.TITLES) by construction.

Frame audit (27 frames, both orientations, incl. beat starts at
0 / 0.3 / 1.5 / 2.6 / 2.9 / 3.8 s and mid-transition frames) found
three defects, all fixed in make_clips.py and rebuilt:
1. Beat 1's phase-C zoom label ("Alpha-to-coverage keeps the
   fraction:") overflowed the frame's right edge → shortened to
   "It keeps the fraction:" + shrink-to-fit on all zoom labels.
2. Beat 1's binary-phase zoom fill kept the fractional mix while
   the plate showed the test's decision → the zoom fill now shows
   the decided color (leaf or background).
3. Beat 4's "dither" disc was plain quantization — the rolled
   Bayer threshold matrix was computed but never used → now a
   true ordered dither (floor(alpha·4 + bayer)/4).
The three fixed scenes were re-audited from the rebuilt final.

## Build and verification (Mac, Dec 30, 2026)

Built on the Mac under /tmp/chaos-build-lock (make_clips
explicitly, then clean_all + build_all; ffmpeg-full first in
PATH). First build 11:28–11:31 EST; rebuild with the audit fixes
11:41–11:42 EST.

- Final (both orientations, with intro+outro): **246.133 s** —
  under the 300 s gate, no override needed.
- Streams: h264 + aac + 8 mov_text subtitle tracks (English,
  Spanish, French, Italian, Punjabi, Portuguese (Brazil),
  Portuguese (Portugal), Chinese) in both finals.
- Exactly one plain cut per orientation in out/.
- Finals (Mac masters): landscape md5
  6b618758e4433512accb0b1e9cb72b51; portrait md5
  428a4cd6ec6f84b4c561292ac24041eb.
- Subtitles: 8 tracks, sentence-aligned translation tables
  (FR/ES/IT/PT_BR/PT_PT/ZH/PA), PT-PT written independently of
  PT-BR; per-language cue counts verified plain == studio.

## Package

files/publishing/staging/anti-aliasing-section/ep112-alpha-to-coverage/
— landscape final, thumbnail.png (landscape intro card, settled
frame at 6.5 s, 1280×720), description.txt (Previous = Ep111
7r6nyPX0vEI, Next = Ep113 CyE2GKkRnUs), subtitles/ with all 16
SRTs (studio set = plain + 10.000 s; the English studio file is
byte-identical to the one make_subtitles.py generates), plus
ep111-msaa-description-updated.txt and
ep113-fxaa-description-updated.txt with the "(…has not been
produced.)" notes removed (chain lines point at Ep112 with no URL
yet — the staging pass inserts it after upload). Nothing was
uploaded by this production; staging goes through the parent.

## Flags

- Ep111 MSAA's spoken closing promise (FXAA next) was left
  untouched, as instructed — Ep112 intervenes in the order, and
  reconciling that spoken line remains the owner's call. Ep112's
  own close hands off to FXAA in its own words.
- The task brief named Ep113 as "TAA"; the staged record is
  unambiguous — Ep113 is FXAA (CyE2GKkRnUs) and Ep114 is TAA —
  so all chain text follows FXAA.
