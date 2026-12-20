# Ep1 support-chip redesign (Nov 27, 2026)

**Status: IMPLEMENTED in `overlays.py` (SUPPORT).** The pre-approval gate
was cancelled by the owner — his words: "i can only approve by seeing them
in the video so just get the fixes in and let's build it to see what it
looks like." He judges from the next local build. Test-rendered at segment
level into `verify-chips/` as render proof. No finals rebuilt on the VM,
nothing pushed to YouTube; the owner's Mac build produces the real video
(a caption-system fix lands in parallel, so one build carries both).

## Why

Owner feedback, two rounds. Round 1: chips echoed the production blueprint
and repeated terms meaninglessly. Round 2 (the gloss set — "sRGB — the
standard color space for screens", "Hue — the kind of a color…"): *"the
helper text you added is still pretty useless and disconnected."* Owner
chose "keep the chips, but rework them again" over removing them.

Diagnosis: the old chips (a) defined terms the narration already explains
or that are common words — no new information; (b) fired 2–3 per beat,
unrelated to the visual; (c) floated as banners disconnected from what was
on screen; (d) were timed by rough word share.

## The new rules (applied strictly)

1. A chip must ADD information the narration does NOT say: a number, a
   date, a proper name, an exact spelling/written form, a concrete fact,
   or a relationship made visible. If the narration says it, NO chip.
2. NO dictionary definitions. No glosses of common words. No slogans or
   narration echoes.
3. MAXIMUM ONE chip per beat; beats may have none.
4. Prefer chips that annotate the visual on screen (label a part, give
   the value being shown) over free-floating banners.
5. Headers (manuscript sub-section titles) are approved and untouched.

**Result: 15 chips → 4.** Beats 1, 2, 5, 6 carry one each; beats 3, 4, 7
carry none — everything true in those beats is already said out loud, so
any chip there could only repeat it.

## Beat-by-beat disposition

### Beat 1 — "It started with a question about sRGB" (grading-suite visual)
- ~~"sRGB — the standard color space for screens"~~ → **REWRITTEN:**
  **"sRGB = standard RGB (HP & Microsoft, 1996)"**. The old text was a
  definition gloss. The narration never expands the acronym, names its
  creators, or dates it — the expansion, the two proper names and the
  date are the new information. (sRGB was created by HP and Microsoft in
  1996; later standardized as IEC 61966-2-1.)
- ~~"Lookdev — crafting the final look of a shot"~~ → **DROPPED.**
  A dictionary definition of a job title — exactly rule 2's ban. There is
  no fact about lookdev this beat needs beyond what the anecdote shows.

### Beat 2 — "Color" (eye scene, then Pantone swatch-book scene)
- ~~"No observer → no color"~~ → **DROPPED.** A slogan restating the
  narration's own sentence ("a color doesn't really exist without an
  observer").
- ~~"Hue — the kind of a color, like red or green"~~ → **DROPPED.**
  Dictionary definition of a common word (rule 2).
- **NEW: "Pantone gives every shade a name and a number"** — anchored to
  the hardware-store passage so it sits over scene 2, where the visual IS
  a Pantone swatch book and a finger settles on one red chip. The
  narration never names Pantone or mentions that shades carry names and
  numbers — and that is the real-world answer to the beat's problem
  ("try communicating one specific shade of red"). It annotates the
  visual instead of floating beside it (rule 4).

### Beat 3 — "Real World Application" (monitor-wall visual) — NO CHIP
- ~~"sRGB — the standard color space for screens"~~ → **DROPPED.**
  A repeat of beat 1's gloss; a repeated definition teaches nothing.
- ~~"Decode in → encode out, on every image"~~ → **DROPPED.**
  Narration echo ("You decode color from every image that comes in, and
  you encode it again on the way to the display").
- ~~"Land one fix → break three other cases"~~ → **DROPPED.**
  Narration echo ("You land one color fix, and you break three other
  use cases") dressed as a slogan.

### Beat 4 — "Everyone thinks they understand color" (pipeline visual) — NO CHIP
- ~~"Color gets neglected — until it breaks"~~ → **DROPPED.**
  A slogan compressing the narration's own point.
- ~~"One late fix can recolor a whole product line"~~ → **DROPPED.**
  Narration echo ("change colors not just on one product, but on a whole
  line of products").

### Beat 5 — "Everything reads color differently" (device-chain visual)
- "CAMERA → FILE → GPU / API → DISPLAY" → **KEPT, refined:**
  **"Camera → File → GPU / API → Display"** (sentence case, per visual
  standard 11). The one old chip that passes rule 1 — a relationship made
  visible: the narration lists the readers piecemeal (cameras, file
  formats, APIs, hardware) but never draws the path an image travels,
  and the chip labels the stages of the chain visual playing underneath
  it. Re-anchored to the list's first item so it stays inside scene 1
  (the chain clip; scene 2 is the multi-device desk shot).
- ~~"Pipeline — undefined color drifts at every step"~~ → **DROPPED.**
  A "Pipeline" gloss welded to an echo of the beat's closing sentence
  ("your whole pipeline suffers, quietly, at every step").

### Beat 6 — "The Dress: Perception" (dress scene, then eye close-up)
- ~~"The Dress — blue and black, or white and gold?"~~ → **REWRITTEN:**
  **"February 2015 — the real dress is blue and black"**. The old text
  repeated the narration's question back at the viewer. The new text
  answers it with two facts the narration never states: when it happened
  (the photo went viral in February 2015) and what the dress actually is
  (Roman Originals — royal blue with black lace). Re-anchored early so it
  stays inside scene 1 (the dress; scene 2 is the eye close-up).
- ~~"The brain guesses the light first"~~ → **DROPPED.** Narration echo
  ("it involuntarily fills in information, guessing the light").

### Beat 7 — "How color actually works" (closing) — NO CHIP
- ~~"Same numbers, different colors"~~ → **DROPPED.** Verbatim echo of
  the beat's first line.
- ~~"Light → numbers → screen"~~ → **DROPPED.** Verbatim echo of the
  narration's own summary ("from light, to numbers, to your screen").
  The closing beat also needs a clean run into the outro.

## Final chip list (as implemented in overlays.py SUPPORT)

| Beat | Chip | Window (landscape segment) | On screen under it |
|------|------|---------------------------|--------------------|
| 1 | sRGB = standard RGB (HP & Microsoft, 1996) | 4.1–9.9 s (portrait 7.8–13.6 s, after the title + header) | Grading suite, the anecdote |
| 2 | Pantone gives every shade a name and a number | 35.6–41.4 s (scene 2 starts at 24.1 s) | Pantone swatch book, red pages |
| 5 | Camera → File → GPU / API → Display | 5.0–10.8 s (scene join at 11.8 s) | Device-chain clip |
| 6 | February 2015 — the real dress is blue and black | 6.2–12.0 s (scene join at 12.9 s) | The striped dress under shifting light |

Anchors were chosen against the two-scene joins so no chip straddles a
scene change — the round-2 chips could sit over the wrong visual, part of
why they read as disconnected.

## Verification

Segment-level test renders in `verify-chips/` (overlay step only, applied
to the existing segments — the previous text-pass method): landscape for
all four surviving chips, portrait for beats 1, 2 and 6, with a frame
grabbed inside each chip's window. Durations, audio and subtitles are
untouched (the overlay pass stream-copies audio).

## What a series rollout would mean (not started)

Every other episode carries the same generation of chips in its own
overlays/panels data (2–3 per beat, gloss-and-echo style). A rollout
means, per episode: audit each chip against the five rules above (expect
a cut of roughly two-thirds), rewrite survivors so they carry facts the
narration omits — dates, names, exact values, all sourced from that
episode's manuscript section — re-anchor them against the episode's scene
joins, and test-render frames before rebuilding. Ep1's four survivors are
the template: scarce, factual, tied to the visual.
