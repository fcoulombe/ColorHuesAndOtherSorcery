# What is Screen-Door Transparency? — build manifest

Goal: this episode must be re-creatable from scratch from this
folder. Run `python3 build.py` here (chain: make_clips.py →
build_umbrella.py → make_subtitles.py → join_umbrella.py) to
rebuild everything into `out/`.

Produced Dec 25, 2026 under the owner's commission via the
publishing chat ("We need screen door to do final alpha
review"). The episode was inserted into the Alpha Compositing
section on Dec 24, 2026 as **Episode 28** (Alpha Compositing
22–29) of the 161-episode order; sections.json is the source
of truth. Card hue: hue(28) = ((28−1)×137.508) mod 360 =
112.7°.

STATUS (Dec 25, 2026): PRODUCED AND BUILT ON THE VM. Finals
in `out/`: landscape-with-intro-outro **257.47 s**,
portrait-native **257.53 s**, each 1 video + 1 audio + **8
subtitle streams**, full decode clean, join self-checks OK.
A staging package sits in files/publishing/staging/
alpha-section/ep28-screen-door-transparency/ (NOT uploaded —
it rides with the combined Alpha restage after the owner's
final Alpha review). Portrait CRF-26 preview (15.2 MB) at
`out/preview-ep28-portrait-crf26.mp4`.

## FIX (Dec 25, 2026, owner verdicts via the publishing chat)

Two visual fixes, applied the same day; narration, audio,
timings and subtitles untouched; only the beat-1 and beat-4
clips were re-rendered and both finals rebuilt (durations
re-verified identical: 257.47 / 257.53 s, 8 subtitle streams
each, join self-checks OK). The staging package's landscape
final was refreshed with the fixed cut (cmp-verified) and
the portrait preview replaced (15.66 MB). The staged upload
KOyBLitJCi0 still carries the pre-fix cut — it stays until
the owner approves the fix.

1. **Beat 1 opening (was: a static blended rectangle).** Beat
   1 now opens with an animation that acts out the argument:
   a blended transparent pane hangs over a bright teal disc;
   at 2 s the discard test sweeps across the pane as a visible
   front, and behind the front every pixel has decided by the
   REAL test (keep iff alpha > threshold(x, y)) — kept pixels
   snap fully opaque, discarded ones vanish and the disc
   shows through the holes; after the sweep the pane's alpha
   breathes once so the census thickens and thins. Both sides
   of the front are the real renders (blend_render / sd_render
   of the same surfaces) — the sweep only picks which render
   each column shows. A slow push-in runs throughout. It sits
   inside beat 1's first sentence window (0–7.11 s); the rest
   of beat 1 is unchanged.
2. **Beat 4 deferred-pipeline sequence (owner: "That
   animation sequence doesn't make much sense").** Diagnosis
   from the code + built frames: the "leaves" were ellipses
   (three overlapping copies read as one green heart-shaped
   mound), the fence was a full-frame lattice, the alpha-0.95
   decal read as a dotted white disc — and every visual after
   the scene ran exactly ONE SENTENCE LATE against the
   narration (depth view under the dithered-fades sentence,
   pipeline chips under the glass sentence, the fade under
   "not the exact answer", the glass under "discard
   instruction"). Rework, all inside beat 4's existing
   anchors: leaves are drawn as leaves (pointed blade, stem,
   centre + side veins at low alpha, painted dark veins — the
   census thins along the veins), the fence is posts and
   rails on the right and fully opaque, the decal a solid
   gold disc; the scene plays under S0–S1 with labels on
   their spoken words; the depth-buffer view (foliage tinted
   warm, as in beat 1) lands on "they write a consistent
   depth buffer" and is labelled "The depth buffer"; the
   deferred pipeline is now a clean diagram on its own dark
   ground — Geometry / Depth + G-buffer / Lighting panels
   activating on the spoken words ("pass" / "geometry" /
   the second "opaque"), the G-buffer panel showing the leaf
   in its Depth, Color and Normal buffers, a progress line
   filling stage to stage, closing caption "The transparent
   leaf passes as opaque — with the opaque scene". The
   dithered fade and the glass now sit on their own
   sentences; "One discard instruction" moved onto S5; the
   Next chip closes as before. The screen-door pass itself
   is unchanged — same surfaces, same real test, verified
   again from the prep fractions (0.2500 / 0.5000 / 0.7500).

## SOURCE note
Script written for this production (script.md): 4 beats —
1 Keep or Discard · 2 From Stipple to Hash · 3 The Price Is
Noise · 4 Where It Lives; sentences 10/7/8/7. Every
load-bearing claim was audited against primary sources
BEFORE recording, per the owner's standing rule:
files/doc-review/ep28-screen-door-claim-audit-2026-12-25.md
(19 claims; Wyman & McGuire, I3D 2017, read in full;
Enderton et al., I3D 2010, read in full; OpenGL stipple
history via the OpenGL.org archive and Kilgard 1996; Fuchs
et al. 1985 via the paper's own bibliography). Facts are
anchored in source.md. Production rules the audit imposed:
the one-pass claim is fenced to stochastic transparency's
basic form (the full 2010 system is multi-pass);
screen-door itself is never said to run in one pass;
temporal accumulation is claimed only for stochastic forms;
no inventor is named for screen-door; the closing hand-off
names additive blending only (Ep29 — positionally true).
No numbered episode citations anywhere. American "color" in
all show text.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take
per beat in audio-umbrella/, recorded Dec 25, 2026.
Narration-only word count **518** (141/123/134/120), counted
and verified BEFORE recording, inside the Dec 23, 2026
length standard (~530 complex / 660 hard cap). Raw takes
60.44 / 52.76 / 56.40 / 50.48 s; fitted at ATEMPO 0.92.
TAIL_PAD {1: 0.18, 2: 0.18, 3: 0.35, 4: 0.50}, set from
the measured ASR speech-end tails, brings the joins to
≈0.72 s of air. Timings derived with faster-whisper (small
model). Loudness at build time: the series chain, −16 LUFS
/ TP −1.5 target. Plain cut 240.45 s; final with cards
257.47 s (4:17) — under the 5:00 ceiling.

## VISUALS note
Fully programmatic renderer (make_clips.py) — the
screen-door math is COMPUTED, never painted. A software
renderer at 640×360 applies the real test (keep iff
alpha > threshold(x, y); thresholds from the 8×8 Bayer
matrix normalized to (rank + 0.5)/64; decorrelated variants
per layer) into a real depth buffer, finished with
upscale/bloom/grain/vignette in the series' dark register;
overlays at full resolution. Verified from the pixels at
prep: kept fractions for alpha 0.25 / 0.50 / 0.75 are
EXACTLY 0.2500 / 0.5000 / 0.7500 (16/32/48 of 64); two
overlapping surfaces submitted in opposite orders give 0
differing pixels; stochastic accumulation mean |coverage −
0.5| falls 0.5000 → 0.1877 → 0.0980 → 0.0497 over 1 / 4 /
16 / 64 frames (the beat-3 readout shows these numbers).
Beat 1: blended vs screen-door door, the threshold field
magnified, the keep rule, the three-alpha census, a depth
visualization, the order-swap that changes nothing, the
overlap magnified. Beat 2: 1985 on/off blocks, the 32×32
stipple mask, the discard line, a surface-anchored hash
field, a magnified stochastic pixel. Beat 3: blended vs
screen-door gradient split, the pattern as texture, the
computed coverage staircase, minified alpha detail dying
under the threshold (kept fraction measured live), per-frame
random masks shimmering, a screen-anchored mask crawled
through, accumulation converging. Beat 4: alpha-tested
foliage/fence/decal scene resolving by depth, its depth
buffer, the deferred geometry-stage strip, a dithered fade,
decorrelated glass layers, the additive hand-off. Chips
land on their spoken words (anchors from timings.json).
Beat clips at full segment length, 1280×720, 30 fps:
65.88 / 57.53 / 61.65 / 55.37 s, all decode clean. (Two
production bugs were fixed and the affected clips
re-rendered under the standing retry authorization: a
Bayer-matrix scaling error caught by the prep fractions —
all four clips re-rendered with the corrected matrix — and
a per-frame 64-frame stack allocation in the accumulation
shot that OOM-killed ffmpeg; the stack is now generated
once in prep.)

## CINEMATIC PASS + MAC PREP (Dec 26, 2026)

Owner verdict on the Dec 25 fixed cut: episode great, graphics
"kinda boring", the new opening "not impressive". Full
cinematic graphics pass ordered, staging held. A first VM
render of the pass was killed mid-build on the owner's order
(Dec 26) and the build re-routed to the Mac; NOTHING from
that VM render is authoritative (its clips/beat1–4.mp4 on the
VM, 62–91 MB, are superseded — the Mac run deletes its own
clips first, see below).

DESIGN (make_clips.py, authored and proof-framed on the VM,
NOT full-rendered there): the same real screen-door engine
(sd_render / blend_render / _prep verification — prep figures
re-verified identical: kept fractions 0.2500 / 0.5000 /
0.7500, order difference 0 px, accumulation errors 0.5000 →
0.1877 → 0.0980 → 0.0497) now runs on photographic plates
(plates/: rain glass, leaf canopy, dusk terrace, wood fence;
generation metadata in plates/*.json). Alpha fields are
DERIVED from the photographs (droplet-detail matte for the
glass, green-dominance matte for the canopy), so every census
is still measured, never painted. Beat 1 opens on the
rain-glass pane over the terrace — blended, then the discard
sweep, then the breathing census (the Dec 25 choreography on
photographic material). Beat 2's history demos run on the
glass plate inside the terrace. Beat 3's gradient, minified
detail, shimmer and accumulation all run on the glass/canopy
plates. Beat 4 keeps the Dec 25 reworked structure and
sentence alignment exactly (scene → titled depth buffer →
pipeline diagram); the scene is now the canopy photograph in
front, the fence photograph inside the same post-and-rail
geometry, and a gold decal whose face is a bright orb crop
of the terrace plate; the pipeline glyphs are a photographic
leaf with the real census in its Depth/Color/Normal buffers,
active stages haloed gold. Beat 1's threshold-field /
keep-rule / census-trio segments keep the Dec 25 flat
surfaces — genuinely diagrammatic material, kept readable.

PREP FIXES (from the proof frames): (1) the beat-1
threshold caption ran off the right frame edge — re-centred
over the grid; (2) the daylight canopy blew out against the
dusk terrace — leaf_fields now grades it (desaturate 18%
toward luminance, ×0.66, leafness gain 3.4 → 4.2 to hold the
matte); (3) the gold disc's crop sat on a dark region (mean
luminance 0.22) and read as a dark blob — crop moved to the
plate's brightest orb cluster (0.47). Fonts: make_clips.py
now resolves DejaVu through fonts/ (copies of the VM's system
TTFs, md5-identical) before the system path, so text renders
identically on the Mac. Proof frames (19, one per key moment
of every beat): hidden_files/
screen-door-cinematic-prep-2026-12-26/proof/.

MAC HANDOFF: the Mac run must delete the episode's
clips/beat*.mp4 BEFORE running make_clips.py — render() skips
any clip whose duration matches, and durations are unchanged
in this pass. Verified on the Mac Dec 26, 2026: its clips/
holds four stale clips — beat1 51.6 MB and beat3 19.1 MB
(Dec 25 fixed-cut renders) plus beat2 36.2 MB and beat4
21.0 MB (partial killed-pass renders that synced mid-flight;
neither matches the VM's killed-pass files — the sync
manifest's beat4 entry, 3.4 MB, matches neither, another
blind-spot instance). Without the delete, all four would
silently survive into the new build.
clean_all.py (segments only) + build_all.py follow as usual.
Narration, audio, timings, subtitles untouched; durations
unchanged (257.47 / 257.53 s expected).

## COVER VERIFICATION (from the rendered cards, frames at 6.5 s)
- Landscape intro card: "Episode 28" and "What is
  Screen-Door Transparency?" seen exactly, Title Case;
  green mosaic at the Ep28 golden-angle hue (112.7° from
  sections.json position).
- Portrait intro card: "What is Screen-Door Transparency?"
  — title only, no episode number (the Nov 26, 2026 rule).
- In-final frame at 6.5 s of the landscape final
  re-verified after the join: card reads "Episode 28" ✓.
- Outro cards: the shared series outro hue-rotated to
  112.7°.

## SUBTITLES
subtitles/ holds 8 SRTs timed against the PLAIN cut plus
screen-door-transparency.en.studio.srt. Plain total
240.45 s. Cue counts: en 71, fr 67, es 62, it 62, pt-br 65,
pt-pt 65, zh 47, pa 55. Content check: translation tables
written fresh for this narration (sentence counts 10/7/8/7
in all 8 languages, pt-BR and pt-PT distinct) ✓.
Terminology matched to the section's tables: hashed alpha
testing and stochastic transparency follow Wyman &
McGuire's / Enderton et al.'s own names in each language's
established renderings. Translated scripts script.<lang>.md
— machine drafts, native review recommended.

## TIMINGS note
timings.json from make_timings.py (faster-whisper small,
ASR on the fitted takes): sentence counts 10/7/8/7 match
the script; sentence starts (fitted, s) — beat 1: 0 / 7.11
/ 13.26 / … (10 sentences, speech end 65.15); beat 2: 0 /
1.11 / 11.26 / … (7, speech end 56.80); beat 3: 0 / 1.37 /
12.48 / … (8, speech end 60.94); beat 4: 0 / 5.09 / 22.20
/ … (7, speech end 54.65). Chapters (chapters.md) from the
built segment durations 65.88 / 57.53 / 61.65 / 55.37 s:
beats at 0:10 / 1:15 / 2:13 / 3:15.
