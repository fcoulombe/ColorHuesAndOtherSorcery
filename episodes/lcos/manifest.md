# What is LCoS? — Episode 70 (Projectors, closes the section)

PREP-READY Dec 21, 2026 (prep-only mode per the owner's Dec 21,
2026 pipeline change): every production input is in place in this
folder in the exact state build_all.py consumes; the final build
runs on the owner's Mac. No finals were produced on the VM and
nothing sits in files/out/ for this episode.

Source: owner-approved draft `doc-review/ep70-lcos-script-draft-2026-12-20.md`
(801 words per the draft; script.md verbatim — a straight word
count of the file reads 811 by a different counting method, the
character-for-character match governs), Wikipedia "Liquid crystal
on silicon" governing (see source.md). The closing handoff ("The
projector story ends here. Next, we leave the machines behind:
the light itself, and how we perceive it.") is current at the
final order — Light and Perception follows Projectors — and was
recorded as drafted, per the parent brief. No stale-placement
flags.

Narration: Rueful Umbrella (`avocado_v2:vd2_somber_umbrella`),
recorded Dec 21, 2026; raw takes in audio-umbrella/ — beat1
74.60 s, beat2 80.68 s, beat3 81.44 s, beat4 86.56 s. Loudness
normalization (−16 LUFS / −1.5 dBTP) happens in build_umbrella.py
at build time. ATEMPO 0.92; TAIL_PAD empty.

Timings: ASR-anchored timings.json written Dec 21, 2026. NOTE: the
faster-whisper "small" model was repeatedly OOM-killed on the
shared VM; timings were produced with the "base" model using the
same alignment code — the workaround the sibling production agents
adopted the same day. Sentence counts match the script exactly
(10/9/10/14). Re-run make_timings.py on a quiet machine if
small-model timings are wanted.

Visuals (make_clips.py, PIL/numpy, full segment length at 30 fps):
beat 1 the chip stack in cross-section (glass, crystal, aluminum
mirrors, CMOS silicon) with the double pass of the light and the
fill-factor meters (about 90% vs roughly 50–70%); beat 2 the three
polarized panels, wire grid polarizers, and the normally black
rest state; beat 3 the timeline of names — D-ILA 1997, SXRD 2003,
Canon's XEED departed, Intel 2004 announced and cancelled; beat 4
the bill in four parts, laser phosphor (Z Phosphor, BLU-Escent,
20,000 hours), and the section close.

Subtitles: 8 tracks in subtitles/ (en default; es, fr, it, pa,
pt-br, pt-pt, zh) + lcos.en.studio.srt; translated scripts
script.<lang>.md ×7. Cue counts: en 100, fr 88, es 86, it 84,
pt-br 83, pt-pt 88, zh 70, pa 82. Machine-draft translations,
sentence-aligned (verified per beat).

Cards (verified from the rendered cards Dec 21, 2026): landscape
intro frame at 4.6 s read "Episode 34" on the pre-renumber card; cards were regenerated at the final number (Episode 70) by the Dec 21, 2026 final card run and the VM copies were not pushed + "What is LCoS?" in the
episode hue 217.8° (golden angle for 34); portrait intro
title-only. Outro cards carry the series lockup in the same hue.

Chapters (chapters.md): 0:00 Intro · 0:10 The Wiring Hides Behind
the Mirror · 1:31 Polarized Light, Three Panels, and a Black That
Rests · 2:59 Two Names Left Standing · 4:27 The Bill, the Laser,
and Where It Lives Now. Fitted total ≈ 371 s (6:11) including
intro/outro cards.

Files the 10-minute sync does NOT carry (push manually before the
Mac build): intro-card.mp4, intro-card-portrait.mp4,
outro-card-landscape.mp4, outro-card-portrait.mp4, timings.json,
script.md, script.<lang>.md ×7, subtitles/*.srt ×9, chapters.md,
manifest.md, source.md.

---

TRIM + FIRST BUILD — Dec 29, 2026 (owner length-gate ruling: trim per
the projectors-prep sketches, then build and stage all ten unbuilt
episodes). Backup of all pre-trim sources (scripts, takes, timings,
subtitles, cards) in files/hidden_files/trim-build-backup-2026-12-29/lcos/
with MD5SUMS.txt.

- Timings: re-run with the faster-whisper SMALL model ON THE MAC
  (chaos-whisper-venv) before building — first on the Dec 21 takes
  (sentence counts verified 10/9/10/14, speech ends within 0.1 s of
  the base-model file), then again on the re-recorded takes; the
  shipped timings.json is the small-model file.
- Trim: 811 -> 628 narration words (NARR token count), sentence
  counts unchanged (10/9/10/14) so every ASR anchor and every
  make_clips A[] index still lands on the same sentence. Deepest
  cuts in beat 3 (201 -> 146: the departed roll compresses to Canon /
  Intel / Philips / smaller makers, Sony's SXRD expansion and JVC's
  refining tail dropped) and beat 4 (215 -> 169: the bill tightens,
  lamp-era and living-room restatements cut). Beats 1-2 trimmed
  lightly (193 -> 156, 202 -> 157). All four beats re-recorded whole
  with Rueful Umbrella; translations trimmed in parallel in all 7
  languages (29 sentences per language).
- Correction (owner-approved in the task brief): beat 4 close was
  WRONG (pointed to Light and Perception, Ep30-41). New close:
  "The projector story ends here. Next, we leave the machines
  behind: how does paint work?" — handing off to Ep78 Paint.
- Collision fixes (Dec 27 patterns, make_clips.py only): M1
  hdr_gate() on all four beat headlines; M6 shrink-to-fit in _chip
  (fixes the Canon XEED sub-line near-miss and the wire-grid sub);
  (a) beat 1 fill-factor meters moved y 250/330 -> 515/570, clear of
  the chip-stack labels; (b) beat 2 contrast line y 130 -> 212, clear
  of the wire-grid chip, and the beat 2 headline moved x 110 -> 92
  (its ink ended 8 px inside that chip — found in the first build's
  frame audit); (c) beat 3 timeline spread to fixed positions
  (1997 x230, 2003 x620, 2004 x1030) with Intel's sub-line staggered
  to y+110; (d) beat 4 band line end-gated at A[13] and the closing
  line moved to (640, 600) with the corrected Paint text.
  Frame re-audit after the rebuild (beat starts at local 0, 0.3,
  1.5, 2.6, 2.75, 2.9, 3.2, 3.8 s plus every collision zone): clean.
- Cards: regenerated title-only (NO episode number), v2 hue 189.2
  (Projectors anchor 136.7, position 4) via make_intro_cards.py /
  make_outro_cards.py; verified from the rendered card (title only,
  blue accent; saturated-pixel mean hue 213.7 landscape / 213.9
  portrait).
- Build: Mac, clean_all.py lcos + build_all.py lcos after explicit
  make_clips.py (stale clips deleted first). Finals:
  landscape with-intro-outro 292.267 s, portrait 292.300 s — both
  under the 5:00 gate — 8 subtitle tracks in each. Landscape master
  md5 33f30c276a2bd1df92e5234f6cca690a; portrait md5
  95f7ede9d208fca07ffcb191f664e481.
- Package: files/publishing/staging/projectors-section/ep77-lcos/
  (md5-verified landscape master, 8 plain + 8 studio subtitle
  files, thumbnail.png from the card frame at 6.5 s, description.txt
  in the 172 order with master-playlist placeholders for Ep76/Ep78).
