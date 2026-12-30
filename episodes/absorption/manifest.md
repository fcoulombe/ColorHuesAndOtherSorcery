# What is Absorption? — Episode 78 (Light and Perception, episode 8 of 9)

Status: PREP DONE (Dec 21, 2026) — all build inputs in the folder; finals not yet
built. François builds on the Mac with build_all.py.

Numbering note: prepped as Ep42 under the Dec 21, 2026 order; renumbered to
Ep78 the same day when François applied the COLOR-FIRST section order (Light
and Perception is now Episodes 71–79; Absorption sits between Scattering 77
and Rainbow 79). All episode-number text in this folder's authored files reads
78. The intro/outro cards in this folder still say 42 — a renumber pass is
regenerating all cards for moved episodes; the cards were NOT pushed to the
Mac from this prep.

- script.md: approved draft verbatim, INCLUDING the two owner-approved beat-4
  corrections applied Dec 21, 2026 (script.md header records them): (1) the
  Kubelka-Munk / Paint reference is a FORWARD reference ("You will meet this
  law again, in a paint can... the Paint section ends on"); (2) the close is
  section-scoped ("Which leaves this part of the series one place... where
  our look at light itself ends") — Rainbow (Ep79) closes the section.
  Nothing else changed. OPEN CHECK (flagged to the parent agent Dec 21, 2026):
  correction (1) was approved when Paint followed this episode; the color-first
  order in MEMORY.md places Paint at Ep34–39, BEFORE Ep78 — if that order
  stands, the forward reference needs François's ruling. Narration left as
  recorded pending that ruling.
- Narration: Rueful Umbrella, 4 beats recorded via umbrella_record.py.
  Raw takes 70.24 / 74.80 / 86.00 / 81.76 s; fitted (atempo 0.92) segments
  76.85 / 81.80 / 93.98 / 88.87 s; content 341.50 s, 351.50 s with the card.
- Timings: REAL ASR timings (not the estimate). faster-whisper "small" was
  OOM-killed by the kernel after beat 1 (fleet saturation, Dec 21, 2026);
  make_timings_base.py (faster-whisper "base") completed beats 2–4 reusing
  beat 1's cached small-model words. Sentence counts 14/13/13/9 match
  panels.split_sentences exactly; starts monotonic; speech_end 75.63 / 80.87 /
  93.07 / 88.50 s (each ~0.7–0.9 s before its fitted segment end).
- Clips (1280×720, 30 fps, libx264 crf 18, silent AAC) — all decode-verified
  end to end, durations exact: beat1 76.848 s, beat2 81.804 s, beat3 93.978 s,
  beat4 88.870 s. Visuals follow the draft design: beat 1 beam-into-slab with
  matched photons vanishing to heat, energy-step panel, absorption-spectrum
  fingerprint strip; beat 2 leaf + lemon survivor spectra; beat 3 three cuvette
  cells stepping 1 → 1/2 → 1/4 → 1/8 with the exponential curve and the two
  Beer-Lambert knobs; beat 4 two pigment layers multiplying survivor spectra,
  renderer bookkeeping, rainbow-arc handoff to Ep79. Spot-frame review caught
  and fixed: a right-edge chip overflow (beats 1 and 2), a sunglasses glyph
  covering caption text (beat 2), a chip/knob overlap and a too-subtle beam
  step-down (beat 3), and a panel header clipped by a chip (beat 4) — all
  re-rendered and re-verified from frames.
- Subtitles: 8 SRT tracks (en + fr/es/it/pa/pt-br/pt-pt/zh) from make_subtitles.py
  on the ASR timings + studio SRT (offset 10.0). American "color" throughout.
- chapters.md written from the fitted segment boundaries.
- Cards: generated at the old number (landscape "Episode 42" + "What is
  Absorption?", portrait title-only, hue rotation 237.8° per the pre-renumber
  sections.json) and verified from rendered frames — SUPERSEDED by the
  renumber; the series renumber pass regenerates them. Not pushed.

## BUILD — Dec 25, 2026 (VM, relaunch 2)
Finals BUILT on the VM under the owner's "Light and perception
section is next" (Dec 25, 2026). The episode is now **Episode 37**
in the Dec 25, 2026 restructure (161 episodes); EP_LABEL and the
intro cards carry 37 (frame-checked in the rendered landscape
final: "Episode 37 / What is Absorption?" ✓). Results: plain cuts
341.50 s landscape / 341.60 s portrait; with-intro 351.50 /
351.60 s; with-intro-outro 358.53 / 358.63 s; 8 subtitle tracks
embedded in every joined cut; all cuts decode clean end-to-end.
Finals collected into files/out/. Portrait preview (CRF 26,
10.5 MB): out/preview-ep37-portrait-crf26.mp4. Build history:
the first attempt was OOM-killed (ffmpeg SIGKILL during the
beat-4 landscape segment encode, under concurrent VM memory
pressure); the single sanctioned retry ran clean end-to-end.


## REBUILD — Dec 26, 2026 (embedded pt-PT fix)
Owner decision Dec 26, 2026: rebuild so the EMBEDDED pt-PT stream
carries the corrected European Portuguese (the make_subtitles.py
PT_PT table had been aliased to PT_BR and was rewritten the same
day; the Dec 25 build's embedded pt-PT duplicated the pt-BR text).
The rebuild re-ran join_umbrella.py only: subtitle embedding lives
in the join, the plain cuts carry no subtitle streams and remain
byte-identical to the Dec 25 build; narration/audio/timings/
clips/cards unchanged. Clean first attempt. Results:
with-intro-outro 358.53 / 358.63 s (landscape/portrait); 8
subtitle streams in every joined cut; full decode clean; embedded
pt-PT extracted from both orientations — text matches the
corrected episode pt-PT SRT and differs from the embedded pt-BR.
Finals re-collected into files/out/; staging package
(ep37-absorption) video refreshed, cmp byte-identical.
Pre-rebuild finals backed up at
hidden_files/light-ptpt-rebuild-backup-2026-12-26/absorption/
(sha256-verified before the overwrite).
