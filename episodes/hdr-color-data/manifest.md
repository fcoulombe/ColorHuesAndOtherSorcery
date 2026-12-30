# Episode 21 — What is HDR Color Data? — build manifest (Episode A of the Ep21 split)

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Displayed as **Episode 21**, closing the HDR section — **Episode A of
the Ep21 split** (owner Decision F, Dec 20, 2026; plan:
files/doc-review/ep21-split-plan-2026-12-20.md; draft:
files/doc-review/ep21a-hdr-color-data-script-draft-2026-12-20.md,
approved for production Dec 20, 2026, "Produce both episodes now").
The combined Ep21 produced earlier on Dec 20, 2026 (≈75% half float /
≈25% OpenEXR) was split in two: this episode keeps the title, the
number and the half-float subject; the OpenEXR material became
Episode B (folder `episodes/openexr/`, Episode 51 in the final
88-episode order). Card hue: hue(21) = 230.2° (unchanged by the
split). The combined episode's takes are backed up in
`combined-takes-backup/` and its 312 s finals are retired to
`combined-cut-archive/` in this folder (not deleted).

## REUSE vs NEW (narration)
Rueful Umbrella (avocado_v2:vd2_somber_umbrella) throughout.
≈71% of the narration is verbatim from the combined episode's
approved takes; three new takes were recorded and spliced in with
the established single-sentence splice method (PCM, speech-RMS gain
match, 5 ms crossfades; splice-work/):
- Beat 1 — combined take reused whole, untouched.
- Beat 2 — combined take with ONE sentence replaced: the fact
  audit's corrected relative-step sentence (s7: "across its working
  range, the gap between neighbours is never more than about a
  tenth of a percent of the value itself") — new take
  `splice-work/a-beat2-s7.mp3`.
- Beat 3 — NEW beat "Half Float on the GPU": old s1–s3 verbatim,
  then a new take for s4–s10 (`splice-work/a-beat3-s4plus.mp3`).
- Beat 4 — old s1–s7 verbatim, then a NEW 4-sentence close
  (`splice-work/a-beat4-close.mp3`) replacing the combined cut's
  last two sentences (which moved to Episode B's close).
timings.json re-measured after splicing (fitted speech ends
61.413 / 72.587 / 86.804 / 77.457 s); TAIL_PAD {1: 0.10, 2: 0.43,
3: 0.32} brings the joins to ≈0.73 s of air over the room-tone bed.
Loudness: the series chain, −16 LUFS / TP −1.5 target.

ENDING FIX (Dec 20, 2026, after publication — owner's decision):
the close's final sentence ("It opens the next part of this
series, and its name is OpenEXR.") was recorded as drafted but is
positionally false in the final order, so it was replaced with
the HDR section close, "The H D R story ends with the number
itself: light, stored as light." One new Rueful Umbrella take
(`splice-work/a-beat4-hdr-close.mp3`, ASR-verified word-for-word)
spliced in by the same method (PCM, speech-RMS gain match −2.62 dB,
5 ms crossfade in the inter-sentence pause; script:
`splice-work/splice_close_fix.py`; result `splice-work/
beat4-new2.mp3`). The published beat-4 take is backed up at
`combined-takes-backup/beat4-episodeA-published.mp3`. The fix
propagated to panels.py, script.md, all 7 translated scripts and
subtitle tracks (each language's close reuses its own earlier
"light, stored as light" phrasing), the beat-4 clip's final scene
(the OpenEXR name reveal is gone; the close now lands on the
motif card "Light, stored as light"), and the Studio SRTs
(regenerated as plain + 10.000 s; the transform reproduces the EN
studio file byte-for-byte). timings.json re-measured (beat-4
fitted speech end now 77.848 s); chapters unchanged (no beat
start moved). A republish follows separately.

## VISUALS
All four cinematic plates of the combined episode are reused
(plate-canyon, plate-suite, plate-stage, plate-gpu). Beat 1's clip
is reused; beats 2–4 clips were re-rendered for the new beat
structure (beat 3: RGBA16F / scRGB chips on the spoken words, the
drawn below-zero number line, the lamp-pile linear-arithmetic
diagram, the finishing-chain chips; beat 4: the close moves to the
stage plate and ends on the "Light, stored as light" motif card —
originally an OpenEXR name reveal, replaced by the Dec 20, 2026
ending fix). Spelling: the owner's
Dec 20, 2026 rule (American "color" in all show text) was swept
through this folder's sources, and beat 3's drawn line was
re-rendered with "color" before the final build.

## BUILD record (VM, Dec 20, 2026 — verified; rebuilt same day
## with the ending fix above)
Segments: 62.22 / 73.34 / 87.54 / 78.11 s; plain cuts 301.13 s
landscape / 301.17 s portrait. Finals (with intro/outro), collected
in files/out/:
- hdr-color-data-episode-landscape-with-intro-outro.mp4 —
  318.13 s, 24,457,866 bytes
- hdr-color-data-episode-portrait-native-with-intro-outro.mp4 —
  318.20 s, 17,715,985 bytes
Exactly 8 embedded mov_text subtitle tracks in EACH final (English
default; es/fr/it/pa/pt-br/pt-pt/zh — Portuguese split, no Hindi).
Cue counts: en 87 · fr 84 · es 77 · it 79 · pt-br 76 · pt-pt 76 ·
zh 61 · pa 74. Translations are machine drafts, sentence-aligned
[10,10,10,11] per beat in every language. Chapters in chapters.md
(0:10 The Wall at One · 1:12 Anatomy of a Half Float · 2:26 Half
Float on the GPU · 3:53 Eight Bytes a Pixel). Final audio measures
−15.93 LUFS integrated / −3.09 dBTP (landscape). The embedded
English tracks of both finals were extracted and checked: the new
closing sentence is the last cue pair and "OpenEXR" no longer
appears anywhere in the episode's subtitles.

## BUILD record — HDR cinematic polish pass (Dec 28, 2026)

Owner-ordered HDR section redo (design:
files/doc-review/hdr-cinematic-redo-design-2026-12-28.md). This
episode was already plate-based; this is a polish pass, not a
rebuild — every demonstration is carried over in substance
(values, comparisons, wording, timings unchanged); only the
backgrounds of the drawn phases changed. `make_clips.py` is the
ONLY file changed (`build_umbrella.py` untouched). New helpers:
`panel_base()` / `canyon_dimmed()` (the suite_base idiom from
swapchain-colorspace beats 2–3), `hdr_gate()` (text-fix pattern
M1) and `_fit_font()` shrink-to-fit in `_chip` (M6; no visual
change — every chip title/sub already fit its box).

Grade (owner art direction, Dec 28, 2026 — deep contrast, glossy
register): dimming is purely multiplicative (canyon ×0.45,
plate-gpu / plate-stage ×0.55) with NO black offset and NO curve,
so shadow detail and the plates' speculars scale proportionally
and are neither crushed nor dulled; the feathered backing is a
soft-edged black field at alpha 118 over the panel area only —
the plate keeps reading, glossy, around the margins.

- Beat 1 — RE-BASED (drawn phases): the clip wall at 1.0 (Wall
  light 6.0 / Sky 24.0 / Sun disc 1,000 chips, the flat-white clip
  at A[6]), the shadow-steps strip (0–0.06, "gradients break into
  bands") and the integer combs (256 vs 65,536 steps) now ride
  the canyon plate dimmed on the beat's own ping-pong, with the
  feathered backing and top band. The plate phases (opening
  texture ramp, closing "Precision that floats") were already
  over the canyon — verified, unchanged.
- Beat 2 — RE-BASED (whole beat): the half-float bit anatomy
  (sign/exponent/mantissa build, = 1.5), the FP32 family row, the
  range ruler to 65,504 (~30 stops), the 1,024-step doubling
  zoom, the growing-steps diagrams (1→2 / 2→4 / 4→8, "never more
  than about 0.1%") and the shadows/highlights panels are drawn
  exactly as before, now composited over plate-gpu slowed to span
  the beat, darkened ×0.55, feathered backing. Beat-start
  headline gated with `hdr_gate()` (M1 — pill alone in the top
  zone until 2.9 s, headline full at 3.8 s, proof-verified).
- Beat 3 — RE-BASED (drawn phases): the below-zero number line
  (−1…2, sRGB-primaries bracket, negative-value point) over
  plate-gpu and the lamp pile (100 lamps, sum bar sailing past
  the 1.0 wall) over plate-stage, both via `panel_base()`. Seed
  sentences stay on plate-suite and the finishing chain stays
  over plate-gpu — verified, unchanged.
- Beat 4 — VERIFIED, UNCHANGED: already over plate-gpu (byte
  bars 4 vs 8 B, 4K ≈ 66 MB counter, hardware-history stamps)
  and plate-stage for the close; the Dec 20, 2026 ending fix is
  intact ("Light, stored as light" motif card, "The HDR story
  ends with the number itself" — no OpenEXR reveal).

Build: Mac over SSH under the HDR build lock (waited ~100 min
behind the Optics redo and the Ep18/Ep20 builds), stale beat
clips deleted first (plates kept), `ffmpeg-full` first in PATH.
Result: landscape with-intro-outro **318.133 s** (target
318.133 ± 0.05), **8 subtitle streams**; new master md5
5e0860ba834738df1435212bedb139a1 (was 2c853b04aa8709e6d0ea609583e0e57d).
All four card files byte-identical before/after (md5-checked on
the Mac); all 16 subtitle .srt files byte-identical to the
pre-build set. Dense proof frames (every beat start at local 0 /
0.3 / 1.5 / 2.6 / 2.75 / 2.9 / 3.2 / 3.8 s + settled frames for
every re-based phase) in
files/hidden_files/hdr-cinematic-backup-2026-12-28/proof/hdr-color-data/
— read and verified: no pill collisions, no band-line
superimposition, no chip overflow; the episode never leaves the
photographic register. Pre-existing note: beat 2's "Sign — 1 bit"
label sits left-shifted from its cell exactly as in the
published cut (frame-compared) — not a regression, left as-is.
Staging package: files/publishing/staging/hdr-section/
ep21-hdr-color-data/ (master, thumbnail, description,
subtitles/).

## CARD NOTE (split pass, Dec 20, 2026)
The intro card inherited from the combined production was missing
the "Episode 21" label (the number lives only on the landscape
card, by design). All four cards were regenerated at hue 230.2°
with the standard generator call, verified from the rendered
frames, and the episode was re-joined on the corrected cards;
finals above are the re-joined ones.
