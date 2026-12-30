# Ep24 "What is Porter-Duff?" — Practical Operator Examples + Animated Finale: Scoping + Draft Proposal (Dec 23, 2026)

**Status: PROPOSAL ONLY — no production files modified.** Owner directions (Dec 23, 2026, 17:20 and 17:22 EST): (A) the Beat 3 examples for IN, OUT, ATOP and XOR are "hard to understand" — replace them with a PRACTICAL example of each (his anchor: ATOP can be used to color an icon). (B) The episode's final sequence is text over a black background — "way too boring" — replace it with an animated sequence.

**Scope in one line:** Beat 3 panel content and Beat 4's closing scene only. **No narration changes anywhere** — every current sentence survives verbatim against the new visuals (shown sentence-by-sentence in §3), so there is no re-record, no timings change, and no subtitle change. Both beats re-render at identical durations (beat 3 = 91.10 s, beat 4 = 81.73 s). Beat 2's smoke-over-landscape over demo and everything else in the episode are untouched.

---

## 1. What is being replaced — the current form, exactly

**Beat 3 today** (`beat3()` in make_clips.py, after the Dec 23, 2026 rework): four panels in a 2×2 grid. Every panel shows the SAME pair at identical positions — the dusk-landscape card (290×150) as back, the warm smoke wisp (310×172, real partial alpha 0→~0.85) laid over its right side — composited once per operator with the true `_pd` factors. Each panel's finished result simply fades in on its narration anchor (In at A[1], Out at A[2], Atop at A[4], Xor at A[6]); nothing moves, and the viewer must already understand coverage geometry to read why the four results differ. The math is honest (pixel-verified Dec 23, including Xor's correct (1−αf)-weighted landscape ghost in the overlap), but the content is abstract: a wisp over a landscape is nobody's compositing job, so the operators read as four slightly different blends instead of four different *tools*.

**Beat 4's final sequence today** (`beat4()`, t ≥ A[7] — the last ~30.9 s of the 81.73 s clip, carrying sentences 8–10): the frame is the flat near-black BG (12, 12, 16) and nothing else. The header "The arithmetic underneath it all" fades in; then three lines of white text fade in one at a time, centered — "A photo editor stacking its layers" / "An operating system drawing one window over another" / "A game engine blending a particle into the scene" — and at A[9] the chip "Next — premultiplied alpha / The storage the algebra quietly assumed" appears at bottom-right. For ~31 seconds, the only motion in the episode's finale is text fading in over black. That is the sequence the owner called "way too boring," and he is right.

---

## 2. (A) Beat 3 — one practical job per operator, one shared pair

### The pair (same in all four panels, as now — only the operator changes)

- **BACK = an icon glyph:** a gear (settings-style icon) drawn in pale slate grey, opaque inside, with genuinely antialiased edges (real partial alpha on the silhouette rim). The gear's teeth make the footprint unmistakable — every notch is evidence when an operator preserves, clips, or punches the silhouette.
- **FRONT = a translucent paint wash:** a broad diagonal sweep of warm amber "paint" dragged across the glyph — a soft-edged band whose alpha grades honestly from 0 at its edges to ~0.85 at its core. The wash is deliberately **narrower than the glyph and spills past it on both sides**: part of the gear is washed, part is not, and wash exists outside the gear too. That geometry is what makes all four operators instantly distinguishable (see the IN/ATOP note below).

The scene family is one any viewer has met: an icon, and paint being applied to it. Each operator is then a real job:

| Panel | The job | What the viewer sees in the result |
|---|---|---|
| **IN** — factors (αb, 0) | **Stencil print.** The wash, cut to the icon's exact shape — paint laid through a stencil. | A gear-shaped piece of the amber wash, and nothing else. Where the wash never reached, there is no gear at all. The glyph's grey appears *nowhere* (back factor is 0 — the narration says exactly this). |
| **OUT** — factors (1−αb, 0) | **Holdout / mask.** The paint everywhere *except* where the icon sits — the protective mask when you spray around an emblem. | The full wash with a clean gear-shaped hole punched through it; the dark panel shows through the hole. |
| **ATOP** — factors (αb, 1−αf) | **Coloring the icon** (the owner's example). The tint is laid *into* the existing glyph. | The whole gear, complete: amber where the wash passed, original grey where it didn't, and **nothing outside the teeth** — the wash's spill beyond the glyph is discarded, and the edges are the glyph's own. Result alpha = the glyph's alpha, exactly. |
| **XOR** — factors (1−αb, 1−αf) | **The overlap must cancel.** Two elements that may each appear only where the other is not — the double-print that must not happen. | The wash outside the gear, plus the gear's *unwashed* part standing alone; where wash and gear overlapped, both are gone — a transparent bite taken out of both. |

### Choreography per panel (identical rhythm, so the viewer compares operators, not staging)

Each panel runs the same three-step animation inside its existing panel box and on its existing anchor (In A[1], Out A[2], Atop A[4], Xor A[6]):

1. **Ingredients:** the gear fades in; the wash sweeps across it and settles, spilling past the silhouette — for a moment the panel shows the plain overlap (both present, un-combined).
2. **The operation lands** as the operator is named: the picture resolves to the true `_pd` result — spill vanishing (In, Atop), the hole punching through (Out), the overlap cancelling (Xor). The transformation *is* the explanation: the viewer watches which regions survive.
3. **Hold** on the verified result, with the panel's existing label ("In — clipped to the back", "Out — held out by the back", "Atop — inside the back's shape", "Xor — each where the other is not" — all four labels still describe the new content accurately).

### Partial alpha, honestly, per operator

All results are computed by the existing `_pd` compositor on real float arrays; readouts sampled from the arrays, never painted in — the Dec 23 discipline, unchanged. Per panel:

- **IN:** result alpha = αf·αb. Inside the gear (αb = 1) the wash keeps its own grading; on the antialiased rim αb grades 1→0, so the wash feathers exactly along the silhouette — the stencil's edge is the glyph's edge.
- **OUT:** result = wash × (1−αb). Inside the gear the wash is exactly zero (a true hole, not a darkened wash); the rim feathers in mirror image to In.
- **ATOP:** result alpha = αb *exactly* — the footprint is the glyph's, rim included. Color inside is front *over* back: dense wash → full amber; thin wash → amber blended over the grey; no wash → the grey itself. This gradient of outcomes inside one silhouette is what separates Atop from In at a glance.
- **XOR:** result = wash × (1−αb) + glyph × (1−αf). Where the wash is dense over the gear, the result is transparent; where the wash is *thin* over the gear, a faint grey ghost of the gear remains, weighted (1−αf) — mathematically required, the same honest nuance the Dec 23 smoke version showed with the landscape. It will be visible and it is correct; the proposal flags it so it is not mistaken for a rendering bug.

### Wrong-intuition risks, and how the design avoids them

- **IN vs ATOP confusion (the real risk of this beat).** With an opaque front the two are indistinguishable; that is precisely why the wash covers only *part* of the gear. In deletes the unwashed gear entirely; Atop keeps it, grey and intact. Side by side in the grid, the difference is one glance: In's gear is a fragment, Atop's is whole.
- **IN read as "the icon tints the paint."** The glyph is neutral grey and contributes zero color (fb = 0); the result contains no grey anywhere. The narration's own clause — "the back pixel's own color never appears at all" — lands on a picture where that is visibly true.
- **OUT read as "the icon erased the paint" (a destructive edit).** The choreography shows both ingredients first and the selection resolving per-pixel; nothing is "erased" — the wash was never admitted there. The holdout-matte framing is the narration's own (sentence 4).
- **XOR read as "the colors cancel."** Colors don't cancel; coverage does. The design keeps the two survivors visibly unrelated in kind (amber wash outside, grey gear-fragment inside), so the eye reads *regions* surviving and cancelling, not hues mixing. The thin-wash grey ghost is the honest remainder, flagged above.
- **A new coherence note, stated plainly:** Beat 2 keeps the smoke-over-landscape pair for *over*; Beat 3 gets its own pair. That is deliberate — the practical jobs need a shaped, icon-like back, and the owner's objection was to this pair for *these four operators*. Beat 3's narration frames the operators as stencils and cookie cutters, which the gear-and-wash pair matches literally.

---

## 3. Narration impact for (A): none — every sentence survives verbatim

Beat 3's script was already written in practical language; the Dec 23 panels were the abstract ones. Checked sentence by sentence against the new visuals:

- *"In keeps the front pixel only where the back pixel covers: front in back shows the foreground clipped to the background's shape — the alpha equivalent of a cookie cutter — and the back pixel's own color never appears at all."* — The wash clipped to the gear's shape; no grey in the result. **Survives.**
- *"Out is the stencil inverted: front out back keeps the front only where the back is absent. The background punches a hole in the foreground, which is why its full name is held out by…"* — The wash with the gear-shaped hole. **Survives.**
- *"Atop puts the front over the back, but only inside the back's coverage: the result has exactly the back pixel's alpha — its silhouette — with the front's appearance laid into it. Recoloring a shape without touching its edges is atop."* — The owner's icon-coloring example *is* this sentence, already in the script. **Survives.**
- *"Xor keeps each pixel only where the other is absent: where the two overlap, both are cancelled and the result is transparent — an exclusive-or, run on coverage."* — The cancelled overlap, the two survivors. **Survives.**
- *"In and out are how mattes cut, atop is how a texture is fitted inside a shape, and every one of them is computed from the same four regions as over."* — Matte, holdout, fitted texture: the four jobs shown. **Survives.**

**Consequence: no re-record, no timings re-derivation, no subtitle regeneration for (A).** The reverse-twin chips (rover / rin / rout / ratop at A[7]) are unaffected.

---

## 4. (B) The finale — an animated closing sequence for Beat 4, sentences 8–10

The sequence must carry these sentences (timings from the current beat-4 take; clip ends at 81.73 s):

> **S8** (50.8–65.0 s): "When a photo editor stacks its layers, when an operating system draws one window over another, when a game engine blends a particle into the scene, the arithmetic underneath is this paper's."
> **S9** (65.0–75.8 s): "Nineteen eighty-four is also the year the algebra quietly assumed something about how color should be stored — multiplied by its alpha in advance."
> **S10** (75.8–81.3 s): "That assumption has a name, and it is the next episode: premultiplied alpha."

Design — one continuous stage, no black holds, the header "The arithmetic underneath it all" riding over the first vignette instead of sitting alone on black:

- **S8 — three vignettes, each performing its own sentence clause (~4.5 s each, crossfading):**
  1. *Photo editor:* two picture layers (small landscape cards, the episode's own asset) slide in from opposite sides and stack with a real `over` composite — the stack visibly accumulates into one image. The caption line "A photo editor stacking its layers" sits under the moving stack.
  2. *Operating system:* a window card with a soft shadow slides over a darker desktop backdrop and settles — one window drawn over another, with the shadow's partial alpha honestly composited.
  3. *Game particle:* a warm glow (the beat's own `_glow` asset) bursts into a dark scene plate and adds with real `plus` — the overlap brightens past either source, closing the loop with the beat's opening scene.
  Each caption arrives *with* its vignette's motion, not instead of it — the three lines survive as captions, demoted from being the whole picture.
- **S9 — the storage cascade (~11 s):** a row of pixel swatches, each shown as a color chip beside its alpha chip. Left to right, in a cascade, each color chip *scales by its alpha* — bright colors with low alpha visibly dim toward their premultiplied stored values, opaque pixels unchanged — until the whole row sits stored the way the algebra assumes. The viewer watches "multiplied by its alpha in advance" happen, pixel by pixel. (This illustrates the narration's own claim; it does not front-run Ep25's argument — no filtering, no interpolation, no halo talk.)
- **S10 — the chip as the end of motion (~5.5 s):** the stored row folds into a single strip, which slides down and *clicks into place as* the existing "Next — premultiplied alpha / The storage the algebra quietly assumed" chip fades in around it. The chip survives, but it is arrived at — the destination of the cascade — not pasted onto a static card.

Plus scene (S1–S4, the two glows) and the algebra plate over the panes plate (S5–S7) are unchanged; only the t ≥ A[7] scene is replaced. Duration is the narration's: the new scene fills exactly the same ~30.9 s.

---

## 5. Knock-ons (both items, once approved)

- **Clips:** `clips/beat3.mp4` re-rendered (91.10 s, unchanged duration) with the gear-and-wash panels; `clips/beat4.mp4` re-rendered (81.73 s, unchanged duration) with the new closing scene. Beats 1–2 clips untouched. New procedural assets (gear glyph, paint wash, finale vignettes/cascade) live inside make_clips.py, built with the existing `_pd` compositor — no external footage, nothing new to sync beyond make_clips.py and the two clips.
- **Narration / timings / subtitles:** untouched, both items — the Dec 23 beat-4 re-record (with the Plus dedupe text) stands; all 9 subtitle tracks, chapters.md, and timings.json are unaffected.
- **Verification (production-time):** per-panel pixel sampling against the `_pd` arrays (the Dec 23 standard), frame checks at each choreography step, portrait-derivation legibility check for the new panels, full decode clean on both clips.
- **Build + staging:** François rebuilds porter-duff on the Mac (one tee'd command, as usual); staging package `ep24-porter-duff` refreshed (new final, description/chapters unchanged); replacement upload follows the established Alpha-section flow — new UNLISTED upload with metadata/end screen copied from the current staged upload **https://youtu.be/kPZl-mvYGf4** (lowercase L), Alpha playlist swap with order verified, Ep23's Next and Ep25's Previous re-pointed, **old upload kPZl-mvYGf4 deleted**. Nothing public at any point. (This will be Ep24's second replacement upload.)
- **Records:** manifest.md dated note covering both items (practical-example pair + choreography, finale redesign, verification results); ready list annotated after the rebuild.

**Net scope once approved:** 2 clips re-rendered, 0 beats re-recorded, 0 subtitle files changed, 1 Mac rebuild, 1 staging-package refresh + 1 unlisted replacement upload. Every other episode untouched.
