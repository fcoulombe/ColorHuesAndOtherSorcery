# Cross-reference audit — Alpha-to-Coverage +1 tail shift (Dec 23, 2026)

Pass: owner ruling in the Color chat, Dec 23, 2026, 17:07 EST —
"What is Alpha-to-Coverage?" (slug `alpha-to-coverage`) inserted in
Anti-Aliasing at Ep105, immediately after MSAA (Ep104). Everything
from old Ep105 onward shifts +1: FXAA 106, TAA 107, Convolution
108–112, Color Spaces and Models atlas 113–126, Blend Modes atlas
127–146. Series total 146 episodes, 19 sections. SETUP ONLY.

Scope scanned (per the pass instructions): the production folders
and script drafts of fxaa, taa, convolution-kernel, gaussian-blur,
sharpening, edge-detection and bilateral-filter — script.md (the
recorded narration text), source.md, panels.py, make_clips.py,
make_subtitles.py, and doc-review/ep1NN-*-script-draft-2026-12-20.md.
NO narration was changed by this audit.

## Findings in scope

### 1. No spoken episode-number reference ≥ 105 is falsified in the seven scanned episodes

The only numbered spoken cross-reference found in any of the seven
narrations is:

- **TAA (now Ep107), beat 1:** "the wagon-wheel effect from
  **Episode One Hundred Two**" — Aliasing is Ep102 both before and
  after this pass (the insertion is at 105, downstream of it).
  NOT falsified.

All other cross-references in the seven scripts are by topic name
or by relative position, and the shift preserves every adjacency
they rely on, because FXAA/TAA move together and the whole
Convolution block moves together:

- gaussian-blur: "Last episode's box blur…" / "the three-by-three
  grid from last episode's table" (Kernel, still immediately
  before) ✓; "That difference is the next episode." (Sharpening,
  still immediately after) ✓
- sharpening: "the little canned sharpen grid from the kernel
  episode" ✓; "last episode's Gaussian" ✓; "the next episode's
  whole subject" (Edge Detection) ✓
- edge-detection: "the machine from the kernel episode", "the
  Gaussian episode", "the kernel episode's two-pass trick" ✓
- bilateral-filter: "the spatial Gaussian from the blur episode" ✓
- fxaa: narration contains NO positional or named reference to the
  preceding episode (verified — no "episode" sentences in
  fxaa/script.md beyond the production header), so the insertion
  of Alpha-to-Coverage between MSAA and FXAA falsifies nothing in
  FXAA itself.
- taa: follows FXAA, as before ✓

### 2. Bilateral Filter beat-4 close — truth value unchanged by this shift

Beat 4 closes with the series-finale wording ("That is the end of
Color, Hues, And Other Sorcery…"). Bilateral Filter (now Ep112)
still closes the CORE series; the two open-ended atlases follow
it. That framing predates this pass and already sits in the
owner's ruling pile — this shift neither creates nor worsens it.
Logged here only so the record is complete.

### 3. Non-spoken stale numbers (metadata only — logged, NOT changed)

These are production headers and notes, never spoken; they froze
at earlier maps and this pass did not rewrite them:

- script.md line-3 headers in all five Convolution episodes still
  read "Episode 107/108/109/110/111 of the series (Convolution
  section, Episodes 107–111; final order per the locked
  125-episode map, Dec 21, 2026)".
- source.md title lines carry older numbers still:
  gaussian-blur "(Ep105)", sharpening "(Ep106)", edge-detection
  "(Ep107)", bilateral-filter "(Ep108, series finale)".
- convolution-kernel/source.md (lines 17, 34) describes bridges to
  "Episode 110" (Edge Detection — now Ep111) and "Episode 108"
  (Gaussian Blur — now Ep109). The spoken bridges themselves name
  topics, not numbers (verified in script.md), so nothing spoken
  is false.
- gaussian-blur/source.md line 22 cites unsharp masking as
  "(Ep106)" (Sharpening — now Ep110).
- make_clips.py / make_subtitles.py docstrings: sharpening
  "(Ep106)", edge-detection "(Ep107)", bilateral-filter mixed
  "(Ep108…)" / "Episode 111".

### 4. Draft files

The seven doc-review drafts still carry pre-A2C filenames
(ep105-fxaa … ep111-bilateral-filter) and their in-text placement
numbers froze at the Dec 20, 2026 108-episode map (e.g. the FXAA
draft's header reads "Episode 102"). Earlier renumber passes
renamed draft files; this pass did NOT rename them (outside the
pass's assigned steps) — flagged for a decision. The produced
script.md files govern; the drafts are provenance.

## Out-of-scope spot check that DID find a falsified spoken line

**MSAA (Ep104) — not in the assigned scan scope, checked because
Alpha-to-Coverage now sits immediately after it.** MSAA's recorded
narration (episodes/msaa/script.md) closes its final beat with:

> "The next cure gives up on samples entirely — and just fixes
> the finished picture: F X A A."

Under the new map the next episode after MSAA is
Alpha-to-Coverage (Ep105), not FXAA (Ep106). **This spoken line is
falsified by the insertion.** It joins the owner's narration
ruling pile; per standing rules the fix would be a whole-beat
re-record on the owner's ruling — nothing was changed here.

(MSAA's other numbered reference, "the minified brick wall from
Episode One Hundred Two", points at Aliasing, Ep102 — unchanged
and correct.)

## Summary

- In scope (fxaa, taa, 5× Convolution): **0 spoken lines falsified.**
- Out of scope but adjacent: **1 spoken line falsified** — MSAA's
  closing FXAA handoff. Owner's call.
- Metadata staleness in headers/source notes/docstrings and draft
  filenames: logged above, untouched.
