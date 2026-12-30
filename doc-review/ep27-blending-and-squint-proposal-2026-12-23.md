# Ep27 "What is Linear vs Gamma Blending?" — Second Rework: Blending-First Beats 1–2 + the Checkerboard Reference: Scoping + Draft Proposal (Dec 23, 2026)

**Status: PROPOSAL ONLY — no production files modified.** Owner directions (Dec 23, 2026, 18:07 EST): (1) the first two animation sequences of the Dec 23, 2026 visual rework (Beat 1's two spotlights; Beat 2's grey patches) are "non impressive" and "don't have anything to do with alpha composition and blending" — Beats 1–2 visuals must be about **alpha compositing itself**: layers with coverage, blended with *over*, in the two spaces, so the gamma-space damage appears **on the act of compositing**. (2) The "linear 50% is not what people think" point needs a **reference** for what 50% actually is. (3) His device: **instruct the viewer to squint** — the classic checkerboard test. A closing-line item (§5) was added the same evening at his flag that the ending's next-episode talk "is outdated."

**Scope in one line:** Beat 1 visuals only (narration verbatim — no re-record). Beat 2 visuals **plus** one inserted narration passage (whole-beat re-record). Beat 3 untouched. Beat 4 untouched **unless** the §5 closing line is approved with this package.

**Reference numbers (current state, all verified from the folder):** narration 798 words (Beat 1: 189 · Beat 2: 183 · Beat 3: 210 · Beat 4: 216), fitted pace ≈ 133–137 wpm; plain total **355.85 s**; expected landscape-with-intro-outro final **372.85 s** (the Dec 23, 2026 beat-4 line-fix cut). Segments: 85.06 / 81.75 / 94.38 / 94.66 s. Chapters today: 0:10 / 1:35 / 2:56 / 4:31.

---

## 1. Diagnosis — why Beats 1–2 read as disconnected from the episode's subject

This episode sits **inside the Alpha Compositing section (Ep22–27)** and is titled "Linear vs **Gamma Blending**." Its demos should be blends. The Dec 23, 2026 rework — which fixed real defects (it deleted Beat 1's painted-in overlap value, `enc[ov] = 0.30`, and made every number computed) — nevertheless staged two demos whose *subject* is not compositing:

- **Beat 1's spotlights are an addition demo, not a compositing demo.** Two borderless Gaussian glow fields are run through `over()` over a dark scene, once in encoded space, once in linear. On screen there is no layer, no edge, and no coverage story — two lamps brightening is **Ep26's** subject (plus), not this episode's. The measured difference is real (overlap-centre luminance 0.416 encoded vs 0.491 linear, +18%) but it reads as a dullness difference between two glows, not as damage done to a composite. The beat's own thesis sentence — *"The fringe Episode Eight found at a texture's border is what this error looks like at a layer's edge"* — is never shown: the demo contains no layer and no edge for a fringe to live on.
- **Beat 2's patches prove a number but never perform a blend.** The composite passage (sentences 5–7) shows two ingredient swatches (black, white) and two static *result* patches. The composite itself — the averaging the beat is about — never happens in front of the viewer. And the beat's central claim (a true half of the light is code 186, not 128) rests on the arithmetic alone: the viewer is asked to trust the exponent. There is no independent, physical reference for "half" anywhere in the episode. That is the gap the owner's checkerboard closes.

**What the Dec 23 versions get right, and this proposal keeps:**
- **The computed-not-faked discipline.** Every value on screen is computed from the arrays with the episode's own 2.2 power (`to_lin` / `to_enc` / `over` in make_clips.py). Beat 2's patches are textured swatches normalized to land on their values and **measured on the rendered frames**: the "128" patch reads **127.6**, the "186" patch **185.7**; the black/white 50% composite results are computed from black and white themselves — **185.4** via the linear path, **127.0** via the encoded average. The new designs reuse `_textured_patch`, `over`, and the sampled-readout discipline unchanged.
- **Beat 1's opening (sentences 0–2)** — the Episode Eight callback over the gradient plate, with the warning chip landing on the spoken word "Eight." It *is* about blending (the framebuffer) and it motivates sentence 2's move to compositing. Unchanged.
- **Beat 2's patch staging for sentences 1–4** (patch 128 at A[1], the "≈ 0.22 — a fifth" readout at A[3], patch 186 at A[4]) — narration-mapped, measured, kept as the first half of the redesigned beat.
- **Beats 3 and 4 in full** — Beat 3's sprite coverage sweep is already a true alpha-compositing demo (and is out of scope); Beat 4's pipeline rail and the Dec 23 line fix stand (subject only to the optional §5).

---

## 2. Beat 1 redesign — the composite itself, wrong space then right space (VISUALS ONLY)

**Design in one line:** replace the spotlights with **the act the episode is about**: two soft-edged translucent layers composited *over* a detailed photographic backdrop — the full sequence run twice with identical layer motion, first with the averaging done on the encoded codes, then decoded, averaged on the light, and encoded once — so the dark seam forms **on the blend**, at the layers' rims, in the first pass, and is simply absent in the replay.

**Assets (all procedural, existing discipline):**
- **Backdrop:** a detailed generated scene with strong bright/dark structure for a seam to show against — `_dark_scene` at higher lift with its architectural rectangles, or the gradient-plate crop Beat 4 already rides. It is labelled on screen as the bottom layer. Detail is a requirement, not a garnish: a seam is only visible where a rim crosses content.
- **Layer 1:** a warm amber translucent pane — a soft-edged glass/smoke shape with a real alpha field (flat core ≈ 0.75, smoothstep rim), built the way Beat 3's sprite is built. **Layer 2:** a cool translucent pane overlapping Layer 1, so the beat contains a translucent-over-translucent overlap — the exact case sentence 0 names ("translucent overlaps come out too dark").
- **The math:** the existing `over(fg, bg, a)`, per-pixel, in float. Encoded pass: `over` on the code arrays. Linear pass: `to_lin` on backdrop and both layers, `over` in light, `to_enc` once at the end. Nothing painted in — the seam is whatever encoded-space `over` actually produces at the rims; a magnifier readout (below) samples the arrays, never a typed-in number.

**Sentence-by-sentence map** (fitted anchors from the current take; narration verbatim, so anchors, timings and subtitles are untouched; demo start stays at A[3] and the replay at A[8], exactly as the current code is structured):

- **S0 (0.00–12.78)** *"Episode Eight ended its blending beat with a warning: blend in the stored, encoded values, and translucent overlaps come out too dark, with a visible fringe where they meet."* — **Unchanged:** gradient-plate opening.
- **S1 (12.78–20.85)** *"That episode was talking about the framebuffer — a G P U blending one texture into the surface behind it."* — **Unchanged:** the "Episode Eight's warning" chip lands on "Eight," as now.
- **S2 (20.85–31.59)** *"This episode returns to the same bug in its other home: compositing, where layers are stacked by hand and the blending is weighted by alpha."* — The plate crossfades to the demo's detailed backdrop, alone. On-screen label, series style: the backdrop is the bottom layer of a composite that hasn't happened yet.
- **S3 (31.59–34.52)** *"The setup is identical at heart."* — Layer 1 enters (slides/fades in above the backdrop, not yet flattened into it).
- **S4 (34.52–38.26)** *"The values in an ordinary image are not light."* — Layer 1 settles and the composite runs **in encoded space**. Chip: **"Encoded values — the averaging runs on the codes."**
- **S5 (38.26–52.56)** *"They are gamma-encoded — compressed by a power curve so that a small number of bits is spent where the eye is most sensitive, the bargain this series struck back in the S D R episodes."* — Layer 2 slides over Layer 1 and the backdrop; the composite completes in encoded space. Where Layer 1's and Layer 2's rims cross bright backdrop detail, the **dark seam is there, on the blend** — the overlap of the two translucent layers darker than either layer's own interior, exactly as sentence 0 promised.
- **S6 (52.56–59.06)** *"Arithmetic on encoded values is arithmetic on the compression, not on the light."* — A magnifier inset (the device Beat 3's zoom established) parks on the seam where a rim crosses a bright backdrop edge: the measured rim values from the encoded arrays, with the readout chip sampled from the arrays ("the seam, measured"), not typed in.
- **S7 (59.06–67.24)** *"Compositing is nothing but arithmetic: coverage-weighted averages, pixel after pixel, layer after layer."* — Hold on the encoded composite; a compact caption carries the sentence's own terms over the picture: the coverage-weighted average, run on the codes. The seam stays on screen, unretouched, for the whole sentence.
- **S8 (67.24–76.94)** *"Run the averaging on the encoded numbers and every translucent edge, every soft shadow, every overlap inherits the error."* — **The replay:** both layers retrace the identical paths at the identical timing, composited in **linear light** (decode → over → encode once). The overlap keeps the backdrop's brightness relationships; at the rims there is no seam. Chip swaps to **"Linear light — the same blend, run on the light."**
- **S9 (76.94–84.33)** *"The fringe Episode Eight found at a texture's border is what this error looks like at a layer's edge."* — Closing split-hold: a vertical wipe divides the finished composite — left half the encoded-pass frame (seam visible), right half the linear-pass frame (clean) — under the existing bottom band, "Every translucent edge inherits the error," which now summarizes a comparison the viewer is looking at.

**Distinctness from Beat 3 (stated so this doesn't read as a duplicate):** Beat 3 is side-by-side panels, a coverage sweep, and an error curve on an amber sprite. Beat 1 is full-frame, sequential (wrong way, then the same way done right), two translucent layers over detailed content, framed as the Episode Eight callback. Different staging, different question: Beat 1 shows *that* the error lives in the composite; Beat 3 shows *where in coverage* it peaks.

**Beat 1 knock-ons:** `clips/beat1.mp4` re-rendered at the **identical duration (85.133 s)**; narration, timings.json, panels.py, all subtitle tracks and chapters **untouched**.

---

## 3. Beat 2 redesign — the checkerboard reference (VISUALS + ONE INSERTED PASSAGE)

**Design in one line:** keep the measured patch pair for sentences 1–4; then, before the composite passage, build the reference the beat has been missing — a fine black-and-white checkerboard that **is** half the light by construction — have the viewer squint at it, melt it on screen with a simulated blur computed **on the light**, and let the melted board sit between the two patches: visibly identical to the 186 patch, visibly brighter than the 128 patch. The composite passage (sentences 5–7 in the current numbering) then runs underneath a reference the viewer has already verified with their own eyes.

### 3.1 The checkerboard, specified exactly

- **Construction:** alternating code-0 and code-255 squares, **cell size 2×2 px**, patch **680×320 px** (340×160 cells — exactly even counts in both axes, so the on/off split is exactly half). In light, the patch's mean is **0.5 exactly, by construction**: half its pixels emit 1.0, half emit 0.0. No exponent is involved in the claim — that is the point of a reference.
- **The simulated blur:** a **Gaussian blur, σ = 3 px, applied to the decoded (linear) array**, then encoded once. At the board's 4 px period, σ = 3 attenuates the pattern's fundamental by ≈ e^(−11) — residual ripple well under one code value — so the melted board is flat at **0.5 light → code 186** (0.5^(1/2.2) × 255 = 186.1), and production verifies it the Dec 23 way: the melted patch's mean **measured on the rendered frame** must read 186 ± 1, beside patch 186's measured 185.7 and patch 128's 127.6.
- **The discipline that makes it honest:** the blur is computed **on the light, never on the codes**. Averaging the codes 0 and 255 would give 128 — the very error the episode exists to expose. The on-screen melt is the episode's own pipeline (decode → average → encode once) performed on the board; the squint works for the same reason — the viewer's eye averages the **light the screen emits**, not the codes that produced it. Production note for source.md: this is the anchor for the inserted claim; it is true by construction and needs no external citation.
- **The squint treatment:** the board appears sharp with the on-screen line **"Squint at the board — let your eye do the averaging"** held under it for the full squint sentence; the simulated melt then crossfades in beside/below it, so a viewer who squinted watches the screen arrive at what their eye just showed them, and a viewer who didn't squint still gets the comparison. Both paths land on the same flat gray.
- **Portrait survival:** the portrait derivation scales the frame into the 720×405 band (×0.5625), where 2 px cells become ≈ 1.1 px — the board partially pre-averages in portrait. That does not break the sequence: the board, its melted twin, and both patches are staged in the frame's central horizontal band (the staging the Dec 23 rework already verified legible under the simulated portrait transform), the squint line is set at the band's standard label size, and in portrait the **melted twin and the patch comparison carry the argument** while the board reads as the fine texture it is. Production re-runs the Dec 23 portrait simulation on the new layout before calling it verified.

### 3.2 Sentence-by-sentence map (current fitted anchors; new sentences marked ★)

- **S0 (0.00–7.04)** *"The size of the error is easy to underestimate, because encoded numbers look so reasonable."* — Header over the dark scene, as now.
- **S1 (7.04–15.80)** *"Take the middle code: point five, one twenty-eight on an eight-bit dial — the value everyone calls fifty percent gray."* — **Kept:** patch 128 fades in (measured 127.6), "Code 128 — the middle of the dial."
- **S2 (15.80–19.15)** *"As light, it is nothing of the kind."* — Hold on patch 128.
- **S3 (19.15–30.61)** *"Undo the encoding, with the usual exponent of about two point two, and point five becomes roughly point two two: about a fifth of the light, not a half."* — **Kept:** the computed readout "As light: ≈ 0.22 — a fifth, not a half."
- **S4 (30.61–37.78)** *"A true half of the light encodes to about point seven three — one eighty-six on the dial."* — **Kept:** patch 186 fades in (measured 185.7), "Code 186 — a true half of the light, encoded." At this moment the beat has asserted 186 twice (S3–S4) with nothing but arithmetic behind it — which is where the reference enters.
- **★ S5 (NEW)** *"Half the light can be built by hand, with no arithmetic at all: a fine checkerboard, half its squares full on and half off, sends out exactly half the light, by construction."* — The checkerboard fades in, centre frame, sharp, at full pattern contrast; the two patches slide to flank it (128 left, 186 right — the comparison geometry the rest of the beat uses). Label under the board: "Half on, half off — half the light, by construction."
- **★ S6 (NEW)** *"Squint at it. Squinting blurs the squares together, and your eye receives their average — one flat gray."* — The board holds sharp; the squint line appears under it and holds for the whole sentence, giving the viewer time to actually do it. Nothing else moves.
- **★ S7 (NEW)** *"That gray is not the middle code. It is the brighter patch — the one at one eighty-six."* — The simulated melt crossfades in: the board's blurred twin, flat gray, with the measured readout chip ("The board, blurred: code 186 — measured"). The eye confirms the geometry: melted board ≡ patch 186, both visibly brighter than patch 128. The arithmetic's claim is now a thing the viewer has seen from two directions.
- **S5→S8 (37.78–44.06)** *"Now run the simplest composite there is: black and white, at fifty percent coverage."* — As now: black and white swatches appear in the lower row. The melted reference stays on screen above them.
- **S6→S9 (44.06–51.30)** *"In linear light the answer is half the light, which re-encodes for display as one eighty-six."* — As now: the linear-result patch (computed, 185.4) — now visibly **matching the melted board** still on screen, not merely matching patch 186.
- **S7→S10 (51.30–63.33)** *"Average the encoded codes instead and the answer is one twenty-eight — a blend visibly, measurably too dark, darker than the physics it claims to mix."* — As now: the encoded-result patch (computed, 127.0), red outline — now visibly matching patch 128 and visibly **darker than the reference**, which is the sentence's whole claim, staged.
- **S8→S11 (63.33–65.94)** *"Nothing in the example is exotic."* — Hold on the full arrangement: reference, patches, results.
- **S9→S12 (65.94–76.06)** *"Every gradient, every anti-aliased edge, every semi-transparent pixel in every composite is this average, computed somewhere."* — Hold; the arrangement stays as the beat's summary picture.
- **S10→S13 (76.06–81.02)** *"The only question is whether it was computed on the light, or on the codes."* — Closing hold, as now.

### 3.3 Narration impact — exact draft, and the re-record consequences

The squint instruction and the reference claim are **argument steps**, and this series puts argument steps in the narration: a text-only squint line would compete with the patch labels for attention, scroll past for anyone listening rather than reading, and leave the "by construction" claim — the load-bearing fact of the sequence — unspoken. **Recommendation: spoken insertion.** The exact draft (3 sentences, inserted between current S4 and S5; current S5–S10 renumber to S8–S13):

> "Half the light can be built by hand, with no arithmetic at all: a fine checkerboard, half its squares full on and half off, sends out exactly half the light, by construction. Squint at it. Squinting blurs the squares together, and your eye receives their average — one flat gray. That gray is not the middle code. It is the brighter patch — the one at one eighty-six."

(Counted as 3 sentences in the map above — ★S5, ★S6, ★S7, with ★S7 carrying two short sentences in the script's established style; the subtitle sentence tables will carry them as four units if the splitter prefers, a production detail.)

**Costs, stated plainly:**
- **Words:** 183 → **246** (+63). Episode total 798 → **861**.
- **Duration:** at Beat 2's fitted pace (134.3 wpm) the insertion is ≈ **+28 s**: Beat 2 segment 81.75 → ≈ **109.8 s**; plain total 355.85 → ≈ **383.9 s**; expected final 372.85 → ≈ **400.9 s**. Against the owner's Dec 23, 2026 forward length standard (~660-word hard cap), this episode was already a recorded-fleet exception at 798 words; the insertion deepens that by ~8% to buy the beat its missing reference. Flagged, not hidden — if he wants the growth back, the honest trim is ★S5's "with no arithmetic at all" clause and ★S7's second sentence (≈ −14 words, ≈ −6 s), and the draft survives both cuts; the squint sentence itself is the owner's own device and is not offered up.
- **Whole-beat rule:** Beat 2 is re-recorded **whole** (Rueful Umbrella, no splices); timings.json Beat 2 re-derived; anchors for renumbered S8–S13 remapped in panels.py / make_clips.py; `make_subtitles.py` tables and all 7 translated scripts updated for the inserted passage; **all 9 subtitle tracks regenerated** — beats 3–4 cue *content* is unchanged but their cue *times* in the assembled cut shift by the beat's growth (≈ +28 s), and the studio SRTs keep the +10 s shift; chapters.md regenerated (Beat 3 start 2:56 → ≈ 3:24, Beat 4 start 4:31 → ≈ 4:59; exact values computed from the new takes at production).

---

## 4. Beats 3–4 — explicitly out of scope

Beat 3 ("Why Alpha Aims the Error") is **untouched** — narration, clip (94.467 s), anchors. Beat 4 ("The Linear Pipeline") is **untouched** — narration (including the Dec 23, 2026 line fix, "Six episodes ago, alpha was just the number that blends…"), clip (94.733 s), and the re-fitted Porter-Duff chip onsets (over 12.848, in 13.565, atop 14.196, xor 14.913, plus 15.717) all stand — **unless** the §5 closing line is approved, in which case Beat 4 gets exactly the §5 treatment and nothing more.

---

## 5. Closing line — the owner's "outdated" flag, verified

**(a) Verification result, plainly:** the episode's **only** forward reference is Beat 4's final sentence:

> "What runs this pipeline for a living — the color-managed tools of the trade — is the next story this series tells."

Every other cross-reference in the episode points backward (Episode Eight, the SDR episodes, the HDR episodes). Under the current color-first order the sentence is **accurate in substance**: Ep27 closes Alpha Compositing (22–27), and the next section is **Color in Software (Ep28–33)** — OpenColorIO (28), ACES (29), DaVinci Resolve (30), Blender (31), Unreal Engine (32), ICC Profiles (33) — which *is* the color-managed tools of the trade, for six episodes. What is outdated is the wording, not the fact: the sentence was drafted under the pre-renumber map (the script header still carries its "Episode 63" draft-era framing), and "the next story this series tells" is vague — it names neither the section nor its first subject, and its singular "story" undersells a six-episode section the viewer is about to enter.

**(b) Sharpened successor (one draft, owner's call):**

> "What runs this pipeline for a living is where the series goes next: Color in Software — the color-managed tools of the trade, beginning with OpenColorIO."

It keeps the current sentence's opening clause and its "color-managed tools of the trade" phrase verbatim, and replaces only the vague tail with the section's actual name and its actual first episode. (Production detail: "OpenColorIO" is pronounced as Ep28's own narration pronounces it; the written form is the product name.) Word count 20 → 25 (+5 words, ≈ +2 s).

**(c) Knock-on cost:** approving this line means a **whole-beat re-record of Beat 4 — its second re-record** (the first was Dec 23, 2026, for the alpha line fix). Timings for Beat 4 re-derived; the Porter-Duff chip onsets re-fitted against the new take and `clips/beat4.mp4` re-rendered (the closing sentence plays over the closing suite-plate scene; the rail sequence's anchors are sentence-fitted); the one sentence updated in `make_subtitles.py` and all 7 translated scripts; all 9 subtitle tracks regenerated (Beat 4 start in chapters is unchanged — only the total runtime moves ≈ +2 s, to ≈ **402.9 s** expected final). **Bundling:** if this line is approved **with** the Beats 1–2 package, all of it is **one production pass** — one re-record session covering Beats 2 and 4, one Mac rebuild, one staging replacement — and the incremental cost of the line over the Beat 2 work is small. Deferred to later, the same line costs a second full pass (rebuild + re-stage) of its own. Recommendation: decide it with this package, either way.

---

## 6. Knock-ons (whole package, once approved)

- **Clips:** `clips/beat1.mp4` re-rendered, identical duration (85.133 s); `clips/beat2.mp4` re-rendered at the new duration (≈ 109.9 s); `clips/beat3.mp4` untouched; `clips/beat4.mp4` untouched, or re-rendered (≈ 96.7 s) if §5 is approved.
- **Narration / timings / subtitles:** Beat 1 — nothing. Beat 2 — whole-beat re-record, timings re-derived, all 9 subtitle tracks + 7 translated scripts regenerated/updated, anchors remapped (+3 sentence shift after the insertion). Beat 4 — only under §5 (one sentence; whole-beat re-record per the standing rule).
- **Chapters:** regenerated — 0:10 / 1:35 / ≈ 3:24 / ≈ 4:59 (exact from the new takes); the staging `description.txt` chapters and runtime updated to match.
- **Verification (production-time):** Beat 1 — seam presence/absence sampled from the rendered frames in both passes (rim pixels over bright backdrop detail, encoded vs linear arrays); Beat 2 — melted-board mean measured on the rendered frame (must read 186 ± 1), patch means re-measured (127.6 / 185.7 baseline), composite results re-computed (185.4 / 127.0 baseline); portrait simulation re-run on both new layouts; full decode clean on every re-rendered clip.
- **Build + staging:** François rebuilds `linear-vs-gamma-blending` on the Mac (one tee'd clean + build command, as usual) — expected landscape-with-intro-outro ≈ **400.9 s** (≈ 402.9 s with §5). Staging package `ep27-linear-vs-gamma-blending` refreshed (new final, subtitles, description, notes.md); replacement upload follows the established Alpha-section flow — new UNLISTED upload with metadata/end screen copied from the current staged upload **https://youtu.be/9usgyeJHJ5o**, Alpha playlist swap with order verified, Ep26's Next re-pointed, **old upload 9usgyeJHJ5o deleted**. Nothing public at any point. (This will be Ep27's third staged cut: Dec 23 rework → Dec 23 line fix → this package.)
- **Records:** manifest.md dated note (Beat 1 blending-first redesign; Beat 2 checkerboard reference + inserted passage verbatim; §5 decision and its outcome; new durations; all measured verification values); source.md gains the checkerboard anchor (true by construction; blur-on-the-light discipline); ready list annotated after the rebuild.

**Net scope once approved:** 2 clips re-rendered (3 with §5), 1 beat re-recorded (2 with §5), all 9 subtitle tracks regenerated, 1 Mac rebuild, 1 staging-package refresh + 1 unlisted replacement upload. Beats 3 (and 4, absent §5) and every other episode untouched.

---

**Decisions the owner is being asked for:** (1) Beat 1 blending-first redesign — approve as designed in §2; (2) Beat 2 checkerboard sequence + the §3.3 inserted passage verbatim (or with the flagged trims) — approve; (3) §5 closing line — approve the successor sentence (bundled into this pass) or leave the current line standing.
