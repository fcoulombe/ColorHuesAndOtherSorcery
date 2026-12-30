# What is the Critical Angle? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

## SPLIT — Dec 26, 2026 (Light and Perception split, Package B)

**Episode 35** (165-episode order), split off from What is
Refraction?: single beat, **206 narration words, 13
sentences, inherited VERBATIM** from the former Refraction
beat 4 (it opens cleanly standalone, so no seam repair was
owed). panels.py keeps the parent's _display machinery
(the five spelled-out index conversions).

## NARRATION note
Rueful Umbrella: audio-umbrella/beat1.mp3 is a byte-identical
copy of the parent's beat-4 take (1,382,372 bytes, md5
verified against the parent before the parent's trim).
audio/beat1.mp3 is the 0-byte placeholder, matching the
parent's audio/beat4.mp3 exactly. timings.json =
{atempo 0.92, beats: [the parent's beats[3]]}, extracted
before the parent's trim. make_timings.py copied, cache
/tmp/total-internal-reflection-asr-cache. TAIL_PAD {}
(single beat = last beat) — identical in panels.py,
build_umbrella.py and make_clips.py.

## VISUALS note
make_clips.py beat1 is the parent's beat4 re-based
(anchors(4)→anchors(1); word_start(4,6,8)→(1,6,8); all other
word_start(4,…)→(1,…)), PLUS a NEW CINEMATIC OPENING for
t < A[2] on clips/plate-trapped.mp4 (162,204 bytes,
1280×720, 30 fps, 10.000 s — verified Dec 26, 2026: a bent
glass rod glowing with warm light trapped inside it, dark
register, no people, no readable text; the first attempt's
plate, kept). Over it, a bright pulse travels a zig-zag
path inside the rod, bouncing wall to wall and never
escaping. From A[2]: the inherited glass-block diagram;
the fibers-plate section at A[9] (clips/plate-fibers.mp4,
byte-identical copy of the parent's) and the diamond
section are inherited. Font fix applied: DejaVu bundled
in fonts/, resolved episode-local first, system fallback.
Imports: PIL + numpy + stdlib only.

## SUBTITLES
make_subtitles.py run Dec 26, 2026 (internal sentence-count
asserts passed): en 26, fr 26, es 24, it 24, pt-br 22,
pt-pt 23, zh 15, pa 23 cues; studio SRT 26 cues, offset
10.0 s (default — no intro card exists yet). Tables are
the parent's beat-4 rows, all 7 languages, verbatim.
Translated scripts script.<lang>.md regenerated.

## CARDS / STATUS
CARDS PENDING: no intro/outro cards exist in this folder —
**pending generation centrally** (title-only, no episode
number, per the Dec 26, 2026 card ruling); join_umbrella
will block on the missing intro card until they land.
NOT BUILT in Package B: no clip renders, no segments or
finals (proof frames only, in
hidden_files/light-split-proof-2026-12-26/total-internal-reflection/).
Next step is a Mac build (`python3 build.py`) once cards
are generated.
