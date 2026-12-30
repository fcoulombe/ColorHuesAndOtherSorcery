# What is the Fresnel Effect? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Created Dec 26, 2026 (Light and Perception split, Package A) by
splitting the former 4-beat Reflection episode in two, on the
owner's approved split (Reflection Ep31 / Fresnel Effect Ep32 in
the 165-episode order; sections.json is the source of truth).
This folder supersedes the setup-only stub.md left by the split
pass earlier the same day. STATUS (Dec 26, 2026): SOURCE
PACKAGE COMPLETE, NOT BUILT — no full clip renders and no
episode build were run on the VM (proof frames only, in
hidden_files/light-split-proof-2026-12-26/fresnel-effect/).
A Mac build is the path for the finals.

## INHERITED MATERIAL (verbatim from Reflection beats 3–4)

- Narration: **413 words** (beat 1 = 212 words / 10 sentences,
  beat 2 = 201 words / 9 sentences), exactly the former
  Reflection beats 3–4 text — panels.py NARR / TITLES /
  DISPLAY, titles "Fresnel: How Much Bounces at All" and
  "Why Metal Shines Colored and Plastic Shines White".
- Takes: audio-umbrella/beat1.mp3 = former beat3 take
  (1,260,260 bytes), beat2.mp3 = former beat4 take
  (1,226,852 bytes), byte sizes verified against the
  originals before the originals were removed from
  reflection/. audio/beat1.mp3 + beat2.mp3 are copies of
  reflection's audio/beat3.mp3 + beat4.mp3 (0 bytes each —
  the parent's audio/ files are 0-byte placeholders; the
  copies match exactly).
- timings.json: beats = the former Reflection timings
  beats[2] and beats[3], atempo 0.92 kept. Sentence counts
  match panels (10 / 9).
- Subtitle translation tables: the former beats 3–4 rows for
  all 7 languages (FR/ES/IT/PT-BR/PT-PT/ZH/PA) in
  make_subtitles.py, slug "fresnel-effect"; re-run Dec 26,
  2026 (cue counts in the Package A report).
- Visual sections: the drawn Fresnel-curve section (from
  A[2]; the true unpolarized curve for n = 1.5 via
  _fresnel_r, inherited unchanged), the wet-road plate
  section at A[9], and beat 2's metal / non-metal split —
  all re-based (anchors(3)→anchors(1), word_start(3,…)→
  (1,…), anchors(4)→anchors(2)). Plates copied:
  clips/plate-lake.mp4 (7,115,868 bytes) and
  clips/plate-road.mp4 (11,604,097 bytes).
- TAIL_PAD {1: 0.34} (the former beat-3 pad; the former
  beat 4 was last and carried no pad) — identical in
  panels.py, build_umbrella.py and make_clips.py.
- Chapters: 0:00 Intro / 0:10 Fresnel: How Much Bounces at
  All / 1:35 Why Metal Shines Colored and Plastic Shines
  White (beat-2 start = 10 s + 77.44/0.92 + 0.34 = 94.51 s,
  rounded to 1:35).

## NEW MATERIAL

- Beat 1 cinematic opening (t < A[2], A = anchors(1),
  A[2] = 12.565 s): clips/plate-grazing.mp4 — camera gliding
  low over a lake toward a grazing angle, the reflection
  sharpening into a mirror. Video generation was
  unavailable, so the plate is a generated still photograph
  (dark photographic dusk lake, 1280×720, no people, no
  readable text) encoded as a 10 s static mp4 (369,615
  bytes); the glide is carried programmatically in
  make_clips.py (slow push-in crop whose window eases
  downward). Over it, a live readout shows the angle of
  arrival — climbing linearly 15° → 88° over the section
  (_opening_angle) — and the reflected share computed from
  the SAME _fresnel_r curve the drawn section uses, so the
  readout % is the true curve value at the shown angle.
- Font fix: DejaVuSans.ttf / DejaVuSans-Bold.ttf bundled in
  fonts/ and resolved episode-local first in make_clips.py
  (Screen-Door pattern), system path as fallback.
- make_timings.py copied from Reflection with its ASR cache
  path set to /tmp/fresnel-effect-asr-cache.
- build_umbrella.py: NBEATS=2, HEADERS = the two titles,
  EP_TITLE "What is the Fresnel Effect?", EP_LABEL "",
  TAIL_PAD {1: 0.34}; plain outputs named
  fresnel-effect-episode-*.mp4. join_umbrella.py copied
  as-is (slug derived from the folder name; no hardcoded
  slug in the parent).

## CARDS — PENDING

Intro/outro cards are **pending regeneration centrally**
(title-only, no episode number, per the Dec 26, 2026 card
ruling). No cards exist in this folder yet; join_umbrella.py
will require intro-card.mp4 / intro-card-portrait.mp4 when a
build is run.

## SOURCE note

Narration is the owner-approved Reflection script draft of
Dec 20, 2026, used VERBATIM. Draft-facts hedges honored
exactly: the Fresnel figure is never printed more precisely
than "about four percent" / "about two percent" in the
inherited drawn sections (the opening readout's % is the
computed _fresnel_r curve value, shown to one decimal, per
the Package A brief); the metals beat stays qualitative
(no F0 values). Facts are anchored in source.md. Spelling:
American "color" in all show text.

## NARRATION note

Rueful Umbrella, one take per beat in audio-umbrella/,
recorded Dec 20, 2026 as Reflection beats 3–4 with
build-tools/umbrella_record.py. Raw takes 77.44 / 75.36 s;
fitted at ATEMPO 0.92.

## BEAT 2 NON-METAL SCENE REWORK (Dec 26, 2026)

Owner verdict on the staged cut: the flat split panel (surface
line, white triangle, red box) was "kind of ugly" and the scene
should animate the light going through. make_clips.py beat 2's
non-metal side is now an animated light-transport scene
(_nonmetal): a beam arrives at a fixed-seed textured red slab,
the specular share leaves in the light's color with a surface
gleam, the rest bends in, rattles among the grains tinting
white→red, and climbs back out as a spread red fan; labels land
on their spoken words ("highlight" / "object"). Metal side,
narration, timings, subtitles and beat durations unchanged
(beat 2 segment 81.91 s). Proof frames:
files/hidden_files/fresnel-shine-scene-proof-2026-12-26/.
Rebuild on the Mac (make_clips → clean_all → build_all,
fresnel-effect only) to bake it into the finals.
