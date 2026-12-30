# What is Refraction? — build manifest

## SPLIT — Dec 26, 2026 (Light and Perception split, Package B)

This episode was re-cut from 4 beats to **2 beats** as
**Episode 33** (165-episode order): beats 1–2 stay here
(**396 words**, 11 + 13 sentences), the former beat 3 moved
to the new **Dispersion episode (Ep34)** in
`episodes/dispersion/` (sentences 1–2 new there; 3–9 inherited
verbatim), and the former beat 4 moved to the new **Total
Internal Reflection episode (Ep35)** in
`episodes/total-internal-reflection/`, inherited verbatim
there (206 words). Changes landed in this folder: panels.py
(NARR / TITLES / DISPLAY → beats 1–2; TAIL_PAD {1: 0.34} —
beat 2 is now last and carries no pad), timings.json
(beats 1–2 only, atempo 0.92 kept), audio/ +
audio-umbrella/ (beats 1–2 only; beat 4's takes were copied
to total-internal-reflection and byte-verified — umbrella
beat 4 md5 matches — before removal here; beat 3's umbrella
take stays only as the dispersion donor record, dispersion
has its own new whole-beat take), build_umbrella.py
(NBEATS=2, HEADERS = the two titles, TAIL_PAD {1: 0.34},
EP_TITLE "What is Refraction?", EP_LABEL ""), build.py
(Ep33 docstring), make_clips.py (beat1/beat2 + machinery
only; TAIL_PAD {1: 0.34}; font fix — DejaVu bundled in
fonts/ and resolved episode-local first, system fallback),
make_subtitles.py (tables → beats 1–2 rows, all 7
translation languages; titles dict → 2 entries; re-run
Dec 26, 2026 — en 46, fr 43, es 44, it 41, pt-br 41,
pt-pt 41, zh 30, pa 38 cues; studio 46, offset 10.0 s),
script.md / chapters.md (2 beats; chapters 0:10 / 1:34 —
the parent's first three lines), source.md (kept whole
with a split note — the Dispersion/TIR notes interleave).
TAIL_PAD is identical in panels.py, build_umbrella.py and
make_clips.py: {1: 0.34}. All plates left in place
(plate-prism.mp4 and plate-fibers.mp4 are now also copied
into the spin-off folders).

CARDS: intro/outro cards in this folder are the pre-split
4-beat episode's cards — **pending regeneration centrally**
(title-only, no episode number, per the Dec 26, 2026 card
ruling). The finals under out/ are the pre-split 4-beat
builds and are STALE for Ep33; no rebuild was run in
Package B (proof frames only).

---

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Produced Dec 20–21, 2026 under the owner's production order for the
Photography and Cameras batch ("Go ahead and…", on the batch
delivery), on the approved draft
(files/doc-review/ep26-refraction-script-draft-2026-12-20.md — the
draft-file renumber pass renames it to match the final number),
used verbatim. Final flat position (definitive map, Dec 21, 2026):
**Episode 37**, in the Light and Perception section (35–43) of the
108-episode order. Card hue: hue(37) = ((37−1)×137.508) mod 360
= 270.3°.

RENUMBER HISTORY (all by owner order): drafted as Episode 26,
then shifted +7 (Displays deep-dives) to 33, +1 (Display
Calibration) to 34, +2 (CRT and Plasma) to 36 in the locked
101-episode map; on Dec 21, 2026 the phenomena moved to the
closing Light section at 95, then to 102 when a standalone
Optics and Lenses section was inserted, and finally to **37**
in the definitive map (Light before Optics; Photography
renamed Cameras; series total 108). The narration
contains no episode-number references, so no re-recording was
needed; the intro/outro cards were regenerated at hue(37) and
the episode built at the definitive number.

STATUS (Dec 21, 2026): BUILT AND VERIFIED ON THE VM at the
definitive number, finals collected in files/out/. Mac finals
remain the canonical masters under the standing workflow.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026,
used VERBATIM (4 beats: 1 The Bend, and the Speed That Causes
It · 2 A Ladder of Indices, and a Pool That Lies · 3 Dispersion:
One Glass, Many Indices · 4 Total Internal Reflection: The Bend
That Gives Up; 11/13/9/13 sentences). Draft-facts hedges honored
exactly: critical angles are rounded in speech and on screen
("about forty-two", "about forty-nine", diamond "a mere
twenty-four") and the precise 41.8° figure is never printed;
the diamond index is spoken as 2.42. Facts are anchored in
source.md. Spelling follows the owner's Dec 20, 2026 rule:
American "color" in all show text.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per
beat in audio-umbrella/, recorded Dec 20, 2026 with
build-tools/umbrella_record.py. Raw takes 77.64 / 72.92 / 79.08 /
85.08 s; fitted at ATEMPO 0.92. TAIL_PAD {1: 0.34, 2: 0.40,
3: 0.30} brings the first three joins to ≈0.73 s of air, bridged
by the room-tone bed exactly as in the neighbours'
build_umbrella.py. Loudness: the series chain (compressor +
measured loudnorm + delivered-domain trim), −16 LUFS / TP −1.5
target.

## VISUALS note
Cinematic-first per the owner's Dec 14, 2026 ruling.
Programmatic overlays carry the information: designation chips
land on their spoken words (timings.json word onsets); the
index ladder, the dispersion fan and the critical-angle geometry
are genuinely diagrammatic and stay drawn.

## COVER VERIFICATION (owner requirement, Dec 20, 2026 — from the
rendered cards themselves, frames read at 4.6 s, FINAL numbers)
- Landscape intro card: "Episode 37" and "What is Refraction?"
  seen exactly, Title Case. Saturated-pixel circular mean hue
  296.2° → implied base sting hue 25.9° (296.2 − 270.3 rotation),
  consistent with the series base (≈25–30° measured on produced
  Ep21/Ep30 cards) — hue OK.
- Portrait final (out/refraction-episode-portrait-native-with-
  intro-outro.mp4) opens with THIS episode's own portrait card:
  frame at 4.6 s of the final file shows "What is Refraction?"
  (title only, by design on portrait cards), mean hue 296.6° →
  implied base 26.3° — own card confirmed, hue OK.

## FINALS (verified Dec 21, 2026)
- out/refraction-episode-landscape-with-intro-outro.mp4 —
  360.20 s, 1280×720, 24,590,042 bytes, exactly 8 subtitle
  tracks (en default; es/fr/it/pa/pt-br/pt-pt/zh), collected to
  files/out/.
- out/refraction-episode-portrait-native-with-intro-outro.mp4 —
  360.23 s, 720×1280, 20,583,816 bytes, exactly 8 subtitle
  tracks, burned captions, collected to files/out/.
- Segments (plain cuts): 84.76 / 79.71 / 86.32 / 92.52 s; plain
  total 343.31 s.
- Chapters in chapters.md. Subtitle files in subtitles/
  (8 SRTs + the English Studio SRT) and translated scripts
  script.<lang>.md — machine-draft translations, sentence-aligned
  [11,13,9,13] in every language.

## DEVIATIONS FROM THE DRAFT
None in the narration. The episode number changed six times
by owner order (26 → 33 → 34 → 36 → 95 → 102 → 37) as the
Displays, Photography/Cameras and Light sections were
restructured; cards and records were updated each time. Two
earlier build attempts on Dec 21, 2026 were OOM-killed in
make_clips while other builds ran in parallel; the successful
build ran alone. No spoken or drawn cross-reference exists in
this episode, so nothing else moved.

## FINAL CARD RE-JOIN — Dec 22, 2026
The finals above were originally joined with the previous map's
cards. On Dec 22, 2026 the intro/outro cards in this folder were
regenerated at the FINAL flat number — **Episode 73**
(hue(73) = 180.6°) — and the finals were re-joined from the
unchanged plains (segments, narration and subtitles untouched).
Re-verified after the re-join: landscape final 360.20 s / 24,594,399 bytes,
portrait final 360.23 s / 20,579,263 bytes, exactly 8 subtitle tracks each; the
portrait final's opening frame (4.6 s) is this episode's own
card at the final number — saturated-pixel circular mean hue
209.2° → implied base sting hue 28.6° (series base
≈25–30°) — hue OK. The re-joined finals are the ones collected
in files/out/.
