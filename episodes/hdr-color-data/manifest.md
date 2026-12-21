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

## VISUALS
All four cinematic plates of the combined episode are reused
(plate-canyon, plate-suite, plate-stage, plate-gpu). Beat 1's clip
is reused; beats 2–4 clips were re-rendered for the new beat
structure (beat 3: RGBA16F / scRGB chips on the spoken words, the
drawn below-zero number line, the lamp-pile linear-arithmetic
diagram, the finishing-chain chips; beat 4: the close moves to the
stage plate and ends on the OpenEXR reveal). Spelling: the owner's
Dec 20, 2026 rule (American "color" in all show text) was swept
through this folder's sources, and beat 3's drawn line was
re-rendered with "color" before the final build.

## BUILD record (VM, Dec 20, 2026 — verified)
Segments: 62.22 / 73.34 / 87.54 / 77.72 s; plain cuts 300.70 s
landscape / 300.73 s portrait. Finals (with intro/outro), collected
in files/out/:
- hdr-color-data-episode-landscape-with-intro-outro.mp4 —
  317.73 s, 24,408,138 bytes
- hdr-color-data-episode-portrait-native-with-intro-outro.mp4 —
  317.75 s, 17,664,721 bytes
Exactly 8 embedded mov_text subtitle tracks in EACH final (English
default; es/fr/it/pa/pt-br/pt-pt/zh — Portuguese split, no Hindi).
Cue counts: en 86 · fr 83 · es 77 · it 79 · pt-br 76 · pt-pt 76 ·
zh 61 · pa 74. Translations are machine drafts, sentence-aligned
[10,10,10,11] per beat in every language. Chapters in chapters.md
(0:10 The Wall at One · 1:12 Anatomy of a Half Float · 2:26 Half
Float on the GPU · 3:53 Eight Bytes a Pixel).

## KNOWN ITEM (owner's call — no splice applied)
The closing line was RECORDED AS DRAFTED: "It opens the next part
of this series, and its name is OpenEXR." Under the final
88-episode order Ep21 is followed by Ep22 Display Fundamentals and
OpenEXR sits at Ep51, so the handoff is positionally false. Flagged
in the split-pass positional audit for the owner's decision; the
proposed fix is a generic HDR section close with no next-episode
content promised.

## CARD NOTE (split pass, Dec 20, 2026)
The intro card inherited from the combined production was missing
the "Episode 21" label (the number lives only on the landscape
card, by design). All four cards were regenerated at hue 230.2°
with the standard generator call, verified from the rendered
frames, and the episode was re-joined on the corrected cards;
finals above are the re-joined ones.
