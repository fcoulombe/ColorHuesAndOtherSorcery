# What is Dispersion? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

## SPLIT — Dec 26, 2026 (Light and Perception split, Package B)

**Episode 34** (165-episode order), split off from What is
Refraction?: single beat, **215 narration words, 9 sentences**.
Sentences 1–2 are NEW self-standing opening sentences (the
parent beat opened mid-ladder: "There is a wrinkle in the
ladder…"); sentences 3–9 are the former Refraction beat 3's
sentences 3–9 VERBATIM at the same sentence indices 2–8, so
the inherited clip anchors stay valid. Consistency with the
parent's audited material: the new sentences state only the
parent's own claims (index as the measure of slowing; index
depends slightly on wavelength).

## NARRATION note
Rueful Umbrella, one NEW whole-beat take in
audio-umbrella/beat1.mp3 (1,360,100 bytes, recorded
Dec 26, 2026 for the split — no splices). audio/beat1.mp3 is
the 0-byte fleet placeholder, matching the parent's audio/
convention. timings.json: ASR-measured, 9 sentences,
speech_end 90.652 s, atempo 0.92 (make_timings.py, cache
/tmp/dispersion-asr-cache). TAIL_PAD {} (single beat = last
beat) — identical in panels.py, build_umbrella.py and
make_clips.py.

## VISUALS note
make_clips.py beat1 is adapted from the parent's beat3,
re-based anchors(3)→anchors(1), word_start(3,…)→(1,…):
[0, A[2]) NEW OPENING on clips/plate-prism.mp4 (copied from
the parent, byte-identical) — the single crown-glass index
(about 1.52, the parent's own figure) splits, as sentence 2
lands, into the parent's per-wavelength hedge (blue a
slightly higher index, red a slightly lower one; the
parent's curve carries no per-wavelength numbers, so none
are printed); [A[2], A[3]) the inherited index-vs-wavelength
curve unchanged (blue/red dots land on sentence 3);
[A[3], A[5]) the inherited prism-plate section; then the
lens-defect, crown/flint doublet and closing sections
inherited verbatim. Font fix applied: DejaVu bundled in
fonts/, resolved episode-local first, system fallback.
Imports: PIL + numpy + stdlib only.

FINALE REWORK — Dec 26, 2026 (owner ruling: the inherited
closing slide was text only — "Build a cool animation
sequence"): the [A[7], end] window of make_clips.py beat1 is
now _finale(), a fully programmatic animated sequence on the
episode's own prism geometry. The lead-in sentence plays over
a white beam crossing darkness to a glass prism (beam head
reaches the entry face exactly on the word "white",
word_start(1,7,12)=83.065); the beam enters and bends toward
the base, still white, through "…was never one thing"
(83.065–85.565); from sentence 9 (85.565) the colors peel
apart inside the glass — each ray's exit point drifts from
the white exit toward its own (red least, violet most) —
traveling together until the word "bend" (89.304), press at
the second face with a short emergent stub, then on "sort"
(90.022) fan out to the full spectrum and travel apart off
frame, holding to the segment end (90.957). The two closing
lines stay on screen, reduced: line 1 as a gold title at the
top on its spoken words, line 2 in the shared bottom band.
Inside-glass colored tails are accumulated additively in a
crop (the light layer is painter's-order). Everything before
A[7] is byte-untouched code; narration/audio/subtitles
unchanged. Proof frames:
hidden_files/dispersion-finale-proof-2026-12-26/ (t = 79.5,
82.5, 83.4, 84.6, 87.0, 88.9, 89.5, 90.3, 90.9) plus a
421-frame error-free pass over the whole window.

## SUBTITLES
make_subtitles.py run Dec 26, 2026 (internal sentence-count
asserts passed): en 28, fr 24, es 24, it 23, pt-br 23,
pt-pt 24, zh 16, pa 21 cues; studio SRT 28 cues, offset
10.0 s (default — no intro card exists yet). Tables:
sentences 3–9 are the parent's beat-3 rows verbatim in all
7 languages; sentences 1–2 are fresh translations of the
new sentences (pt-BR and pt-PT are genuinely different
texts). Translated scripts script.<lang>.md regenerated.

## CARDS / STATUS
CARDS PENDING: no intro/outro cards exist in this folder —
**pending generation centrally** (title-only, no episode
number, per the Dec 26, 2026 card ruling); join_umbrella
will block on the missing intro card until they land.
NOT BUILT in Package B: no clip renders, no segments or
finals (proof frames only, in
hidden_files/light-split-proof-2026-12-26/dispersion/).
Next step is a Mac build (`python3 build.py`) once cards
are generated.
