# What is 3LCD? — Episode 69 (Projectors)

PREP-READY Dec 21, 2026 (prep-only mode per the owner's Dec 21,
2026 pipeline change): every production input is in place in this
folder in the exact state build_all.py consumes; the final build
runs on the owner's Mac. No finals were produced on the VM and
nothing sits in files/out/ for this episode.

Source: owner-approved draft `doc-review/ep69-3lcd-script-draft-2026-12-20.md`
(804 words), script.md verbatim from it, Wikipedia "3LCD"
governing (see source.md). Placement references are current at
the final numbers (answers DLP 32's setup in beat 4; closes by
handing to LCoS 34) — no stale-placement flags.

Narration: Rueful Umbrella (`avocado_v2:vd2_somber_umbrella`),
recorded Dec 21, 2026; raw takes in audio-umbrella/ — beat1
82.80 s, beat2 72.32 s, beat3 63.48 s, beat4 93.80 s. Loudness
normalization (−16 LUFS / −1.5 dBTP) happens in build_umbrella.py
at build time. ATEMPO 0.92; TAIL_PAD empty.

Timings: ASR-anchored timings.json written Dec 21, 2026. NOTE: the
faster-whisper "small" model was repeatedly OOM-killed on the
shared VM; timings were produced with the "base" model using the
same alignment code — the workaround the sibling production agents
adopted the same day. Sentence counts match the script exactly
(12/10/8/16). Re-run make_timings.py on a quiet machine if
small-model timings are wanted.

Visuals (make_clips.py, PIL/numpy, full segment length at 30 fps):
beat 1 the complete light path — white beam, two dichroic mirrors,
three transmissive panels, the dichroic prism recombining to one
lens; beat 2 three panels in parallel with the screen in full
color at every instant, organic→inorganic panels, the lamp/LED/
laser-phosphor family; beat 3 the trade-offs drawn — the leaking
valve's dark-gray black, convergence fringes, the screen-door
grid, dust on the open path; beat 4 the payoff measurement: white
vs color brightness meters for a simultaneous design (3,000 /
3,000) against a white-segment design (3,000 / about 1,500), with
the ANSI/IDMS and Color Light Output chips at the spoken words.

Subtitles: 8 tracks in subtitles/ (en default; es, fr, it, pa,
pt-br, pt-pt, zh) + 3lcd.en.studio.srt; translated scripts
script.<lang>.md ×7. Cue counts: en 99, fr 94, es 89, it 88,
pt-br 88, pt-pt 88, zh 65, pa 84. Machine-draft translations,
sentence-aligned (verified per beat).

Cards (verified from the rendered cards Dec 21, 2026): landscape
intro frame at 4.6 s read "Episode 33" on the pre-renumber card; cards were regenerated at the final number (Episode 69) by the Dec 21, 2026 final card run and the VM copies were not pushed + "What is 3LCD?" in the
episode hue 80.3° (golden angle for 33); portrait intro title-only.
Outro cards carry the series lockup in the same hue.

Chapters (chapters.md): 0:00 Intro · 0:10 Split, Valve, Recombine ·
1:40 All Three Colors, All the Time · 2:59 The Trade-Offs Follow
from the Design · 4:08 White Brightness Is Not Color Brightness.
Fitted total ≈ 360 s (6:00) including intro/outro cards.

Files the 10-minute sync does NOT carry (push manually before the
Mac build): intro-card.mp4, intro-card-portrait.mp4,
outro-card-landscape.mp4, outro-card-portrait.mp4, timings.json,
script.md, script.<lang>.md ×7, subtitles/*.srt ×9, chapters.md,
manifest.md, source.md.

## Trim + rebuild — Dec 29, 2026 (owner ruling: trim per prep sketches, build, stage)

- **Trim**: 804 → **657 narration words** (B1 209→162, B2 184→136, B3 167→157,
  B4 244→202; verified narration-only BEFORE recording). Beat 1 lost its second
  detail pass (mirror/panel/prism sentences compressed); beat 2's source-family
  passage compressed (lamp one line, LED one line, laser-phosphor one sentence);
  beat 4's white-segment restatement compressed, beat-4 S12 ("That is not
  cheating by definition.") deleted, the measurement passage and both
  cross-references ("answering the setup from the D L P episode"; close "The
  next episode turns to the reflective cousin, L Co S") kept exact. Sentence
  counts now 12/10/8/15. All 7 subtitle languages trimmed in step
  (translations_data.py). The beat-4 ANSI/IDMS IMPRECISE item was left as-is
  per scope.
- **Re-record**: all four beats re-recorded whole (Rueful Umbrella), no splices.
  Anchors remapped: beat-4 ANSI word 18→14; "Ask for both numbers" band
  A[14]→A[13].
- **Timings**: re-derived with faster-whisper **small** ON THE MAC (the Dec 21
  timings.json was a base-model VM fallback). Step-0 re-run on the original
  takes confirmed counts 12/10/8/16; post-record run gives 12/10/8/15.
  Tooling fix: make_timings.py `_int_words` crashed on the ASR numeral "3000"
  (IndexError) — thousands expansion added; behaviour unchanged for all
  previously-working inputs.
- **Collision fixes** (text-fix-patterns-2026-12-27): M1 hdr_gate on all four
  beat headlines; (a) beat-2 source chips moved off the headline (diagram
  shifted down 30 px, chips at y132–220, clear of the headline); (b) "No
  rainbow artifact" chip repositioned inside the frame (905,230,1245,318) +
  M6 shrink-to-fit in _chip; (c) organic/inorganic labels raised clear of
  their bars (by−36, bars at y650). Beat-1 light-path diagram thickened
  (beams 6→8, white 8→10, mirrors 5→8, panel outlines 2→3, prism 2→4).
  Audit-found extras: "One picture, one lens" right-anchored inside the
  frame (was clipped); "Dichroic mirror" label moved clear of the red beam;
  Epson and Screen-door chip boxes raised 72→88 px so their sub-lines sit
  inside the box.
- **Cards**: regenerated title-only (no episode number), v2 hue 51.7°
  (Projectors anchor 136.7°, position 3), intro = outro hue, verified from
  the rendered card.
- **Finals (Mac)**: landscape with-intro-outro **296.767 s**, portrait
  **296.833 s** — both ≤300 s, **8 subtitle tracks** each. Landscape md5
  ff18d27ca195cfde9bdb15b842229a59; portrait md5
  f11ecb3958225fa83bbc64a2cf792098.
- **Frame re-audit**: beat starts at local 0.3/1.5/2.6/2.7/2.75/2.9/3.2/3.8 s
  plus all collision sites — PASS, no collision ships (header pill fully out
  by ~2.7 s, in-scene headlines gated until 3.0 s).
- **Package**: publishing/staging/projectors-section/ep76-3lcd/ (landscape
  master md5-verified, 8 plain + 8 studio subtitle files, thumbnail.png from
  the master at 6.5 s, description.txt in the 172 order — Previous Ep75,
  Next Ep77, master-playlist placeholders).
- **Backup**: hidden_files/trim-build-backup-2026-12-29/3lcd/ (pre-trim
  sources, takes, base-model timings.json, subtitles, cards, MD5SUMS.txt;
  plus timings-small-pretrim.json, the step-0 small-model timings).
