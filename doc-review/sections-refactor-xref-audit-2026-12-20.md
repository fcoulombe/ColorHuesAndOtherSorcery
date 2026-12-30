# CHAOS — Spoken / On-Screen Cross-Reference Audit After the Sections Refactor Renumber

**Date:** Dec 20, 2026 · **Type:** READ-ONLY audit. Nothing was edited, spliced, or rebuilt; this file is the only output.
**Scope:** every produced episode's `script.md` (NARR + DISPLAY forms) and `panels.py` (on-screen strings, headers, chips, drawn labels), checked against the NEW flat order below. Translated scripts (`script.<lang>.md`), `chapters.md`, manifests, and the unproduced codec drafts (doc-review ep24–ep32) and Rainbow were out of scope.
**Method note:** every spoken finding below also lives verbatim in that episode's `panels.py` NARR list (the caption copy). Any splice must be applied to both places, plus the translated scripts, when the fix is eventually made.

**New order used (authoritative):** 1 Intro · 2 Color Model · 3 HSV · 4 LMS/Pantones/LUV/XYZ · 5 Color Space · 6 Dynamic Range · 7 SDR · 8 sRGB Texture · 9 LUT · 10 BT Standards · 11 Y′CbCr · 12 Y′CbCr Matrix · 13 Y′CbCr Texture · 14 DCI-P3 · 15 HDR · 16 PQ · 17 HLG · 18 HDR10/HDR10+ · 19 Dolby Vision · 20 Swapchain · 21 HDR Color Data (new) · 22 RGBM · 23 BC6H · 24–32 planned codecs (not produced) · 33 H.273/CICP · 34 Light and Perception · 35 Optics and Lenses · 36 Display Fundamentals · 37 Projectors · 38 Screens · 39 Paint · 40 Rainbow (not produced).

**Headline result:** the renumber is in much better shape than feared. Only **two spoken lines are broken outright**, **one more breaks as soon as the planned codec block exists**, and **one is ambiguous**. No episode number is spoken anywhere in any narration except the two by-number references in Episodes 9 and 15, and both of those remain correct (see Section C). All drawn on-screen episode mastheads in `panels.py` already carry the new numbers.

---

## (A) Spoken lines needing a splice

### A1 — BROKEN · Episode 35 · `optics-lenses` · Beat 1
- **File / line:** `episodes/optics-lenses/script.md` line 14 (Beat 1); caption copy at `episodes/optics-lenses/panels.py` line 42.
- **Exact sentence (NARR):** "So before displays and files, we need the language of light itself, measured at the lens."
- **Why it breaks:** the sentence promises that both displays *and* files are still ahead. Displays are (Display Fundamentals is 36, Projectors 37, Screens 38). Files are not: the file-labelling episode, H.273/CICP, is now Episode 33 — it sits *before* Light and Perception (34) and before this episode. Under the Dec 19 order (Optics 24, CICP 29) both halves were ahead and the line was true; the CICP move to 33 is what kills the "and files" half.
- **Proposed replacement:** "So before displays, we need the language of light itself, measured at the lens."

### A2 — BROKEN (distance claim) · Episode 36 · `display-fundamentals` · Beat 1
- **File / line:** `episodes/display-fundamentals/script.md` line 14 (Beat 1); caption copy at `episodes/display-fundamentals/panels.py` line 14.
- **Exact sentence (NARR):** "If that sounds familiar, it should: contrast ratio is a close cousin of the dynamic range we met a few episodes ago."
- **Why it breaks:** Dynamic Range is Episode 6. From Episode 36 that is thirty episodes back (it was nineteen back under the Dec 19 order, when Display Fundamentals was 25 — already a stretch for "a few"). The renumber materially worsens a distance claim that is now simply false.
- **Proposed replacement:** "If that sounds familiar, it should: contrast ratio is a close cousin of the dynamic range we met earlier in the series."

### A3 — BROKEN under the full new order (true only until the codec block lands) · Episode 33 · `h273-cicp` · Beat 1
- **File / line:** `episodes/h273-cicp/script.md` line 32 (Beat 1, NARR) and line 46 (DISPLAY form); caption copy at `episodes/h273-cicp/panels.py` line 27.
- **Exact sentence (NARR):** "Every episode so far has been about meaning."
- **Why it breaks:** against the produced episodes alone (1–23) the sentence is still literally true today. But the new order places nine codec episodes (24–32: codec fundamentals, JPEG/PNG, DXT/ASTC, BC7, H.264, H.265, VP9, AV1) between BC6H (23) and this episode. Those episodes are about compression and storage, not about what color numbers mean — so the moment they exist in the playlist ahead of Episode 33, a playlist viewer reaches this line having just watched nine episodes that were *not* about meaning, and the episode's whole framing ("Primaries say what the colors are. A transfer function says… A matrix says…") no longer describes "every episode so far". This is a retroactive break: it will happen on insertion, not on any future edit to this episode.
- **Proposed replacement:** "Every color episode so far has been about meaning."
- **Note:** splicing this one can safely wait until the codec episodes are actually produced — but it must be on that checklist, because nothing will flag it at insertion time.

### A4 — AMBIGUOUS (splice optional, not required) · Episode 36 · `display-fundamentals` · Beat 1
- **File / line:** `episodes/display-fundamentals/script.md` line 14 (Beat 1); caption copy at `episodes/display-fundamentals/panels.py` line 14.
- **Exact sentence (NARR):** "So displays are where this series lands."
- **Why it is ambiguous, not broken:** read as "the series ends on displays", it is false — Paint (39) and Rainbow (40) follow the displays block (36–38), and it was never literally true (Paint, CICP and Rainbow also followed in the Dec 19 order). Read as "the series arrives at displays", it still works: the displays block is the last technical section before the Paint/Rainbow coda. No splice is required; if this beat is ever re-voiced for another reason, a wording that survives both readings is available.
- **Proposed replacement (only if re-voicing anyway):** "So this is where the series turns to displays."

**Verified, no change — the Dec 20 CICP splice:** Episode 33, Beat 1's "The swapchain episode showed the display being told, live, at the swapchain." (`h273-cicp/script.md` line 32 NARR / line 50 DISPLAY; `panels.py` line 27) and Beat 4's "They convert nothing — the swapchain lesson, one level down." are both **still the best form under the new order, and should be kept as-is**. They name the episode instead of pointing at it positionally, which is exactly why they survived: Swapchain is still earlier (Episode 20), even though it is now thirteen episodes and one whole section back instead of nine episodes back, and this episode's immediate predecessor is now the codec block (Episode 32), not Paint. Any positional form ("the last episode…") would now be false. No splice proposed.

---

## (B) On-screen / text-only fixes

**No on-screen string shown to a viewer is wrong.** Every drawn episode masthead in `panels.py` already carries its new number — verified: Episode 1 (intro), 3 (hsv), 4 (lms-pantone-xyz), 5 (color-space), 6 (dynamic-range), 10 (bt-standards, drawn text), 34 (light-perception), 35 (optics-lenses), 37 (projectors), 39 (paint). The caption-only episodes' `panels.py` header docstrings for the moved episodes were likewise updated by the refactor pass (rgbm = 22, bc6h = 23, h273-cicp = 33, display-fundamentals = 36, screens = 38, hdr-color-data = 21 — all correct). The one DISPLAY-form block in the series (h273-cicp) mirrors its NARR, so it carries finding A3 and the verified swapchain lines above, and nothing else — **there are no DISPLAY-only breaks**.

What remains is production-note staleness — file headers and code comments that no viewer ever sees or hears. No rebuild or re-voice is implied by any of it; fix opportunistically when a file is next touched.

### B1 — Stale episode numbers in `panels.py` header docstrings (comments only, never rendered)
| File | Docstring says | New number |
|---|---|---|
| `bt-standards/panels.py` line 2 | Episode 14 | 10 (its drawn masthead correctly says "Episode 10 · BT Standards") |
| `ycbcr-texture/panels.py` line 2 | Episode 10 | 13 |
| `dci-p3/panels.py` line 2 | Episode 11 | 14 |
| `hdr/panels.py` line 2 | Episode 12 | 15 |
| `pq/panels.py` line 2 | Episode 17 | 16 |
| `hlog/panels.py` line 2 | Episode 18 | 17 |
| `swapchain-colorspace/panels.py` line 2 | Episode 16 | 20 |

Most of these predate the Dec 20 refactor (leftovers of earlier renumbers); only the swapchain one (16 → 20) is a product of this move.

### B2 — Stale episode numbers in `script.md` title lines and header notes (production notes only, never spoken)
Title lines still carrying a pre-refactor number: `bt-standards` "Episode 9" (→ 10), `ycbcr-texture` "Episode 11" (→ 13), `dci-p3` "Episode 12" (→ 14), `hdr` "Episode 13" (→ 15), `pq` "Episode 17" (→ 16), `hlog` "Episode 18" (→ 17), `swapchain-colorspace` "Episode 16" (→ 20), `rgbm` "Episode 20" (→ 22), `bc6h` "Episode 21" (→ 23), `h273-cicp` "Episode 21" (→ 33), `light-perception` "Episode 20" (→ 34), `optics-lenses` "Episode 21" (→ 35), `display-fundamentals` "Episode 22" (→ 36), `projectors` "Episode 23" (→ 37), `screens` "Episode 24" (→ 38), `paint` "Episode 25" (→ 39).

The header *bodies* carry the same vintage and should not be trusted as order references until refreshed — examples: `rgbm`'s header places it "after Episode 19 (Dolby Vision) and before Episode 21 (BC6H)"; `bc6h`'s places it "before Episode 22 (Light and Perception)"; `h273-cicp`'s says it sits "immediately after Episode 20 (swapchain)"; `display-fundamentals`' header says "Episodes 11 and 12 go deep on projectors and screens" (the deep dives are now Episodes 37 and 38). None of this reaches a viewer; the risk is only that a future edit session reads a header and believes it.

---

## (C) Checked and clear

Every episode below was read in full (all beats, NARR and DISPLAY forms, plus `panels.py`). "Clear" means: every episode-number, positional, and ordering reference it contains is still true under the new order. Episodes 1–20 keep their numbers and their internal adjacency, so their internal references could only have broken if they pointed at a moved topic — each such pointer is named.

- **1 · `intro`** — No episode or positional references. Beat 7's "how color actually works, from light, to numbers, to your screen" describes the pipeline, not the playlist order, and is true under any order.
- **2 · `whats-a-color-model`** — No positional references. Its paint mention ("blue and yellow paint make green, not grey") is a topic mention with no ordering claim; Paint (39) is later, as implied by nothing and contradicted by nothing.
- **3 · `hsv`** — Beat 1 "Last time, R G B wrote every color as three numbers…" — Episode 2 is still the immediate predecessor and is exactly that. True.
- **4 · `lms-pantone-xyz`** — No series-position references. "For the first time, color had a universal mathematical definition" (1931) and "later models, C I E L U V and C I E L A B, were built on top of X Y Z" are historical, not series, claims.
- **5 · `color-space`** — Beat 7 "Next time, we go deep on transfer functions." — Episode 6 (Dynamic Range) is still next and does go deep on transfer functions (gamma, BT.1886, tone mapping). True.
- **6 · `dynamic-range`** — Beat 2 "Last episode we met the transfer functions that move light into numbers and back." — Episode 5 introduced the OETF/EOTF/OOTF. True.
- **7 · `sdr`** — Beat 2 "the Rec. seven oh nine, s R G B gamut we met earlier" and Beat 3 "We already bent signals with gamma in Episodes five and six…" — both targets are earlier, both numbers unchanged. True. (This is one of only two by-number references in the whole series; it is correct.)
- **8 · `srgb-texture`** — Beat 1 "In the last episode, we took the s R G B transfer function apart: the power curve, the linear toe, the exact constants." — Episode 7 (SDR) is still the predecessor, and its Beat 4 is precisely that piecewise dissection. True. Beat 3's "the cost and the approximation risk from earlier" refers to this episode's own Beat 1, not to another episode.
- **9 · `lut`** — Beat 1 "Every color transform you have met so far is math" (Episodes 1–8 — true) and Beat 2 "The transfer functions from Episode Seven — gamma, the s R G B curve…" — Episode Seven is SDR, which covers gamma and the sRGB curve; the number is unchanged by this refactor. True. (The second of the series' two by-number references; correct.)
- **10 · `bt-standards`** — No positional or by-number references in the narration; the old H.273/CICP beat was removed from this episode on Dec 3, 2026 and is confirmed absent. The `panels.py` caption converter still contains vestigial `.replace(...)` entries for "H dot two seven three" / "C I C P" — dead code with no on-screen effect.
- **11 · `ycbcr`** — Beat 3 "Next time, we take the conversion itself apart." — Episode 12 (Y′CbCr Matrix) is still next and is exactly that. True.
- **12 · `ycbcr-matrix`** — Beat 1 "Last time, we split the picture: one brightness channel, and two color channels…" — Episode 11 is still the predecessor and does exactly that. True. No closing forward pointer in the narration.
- **13 · `ycbcr-texture`** — Beat 1 "In the last episode, we took YCbCr apart: luma and color difference, the conversion matrix, full and narrow range, chroma subsampling, and the plane layout." — Episode 12 is still the predecessor and covers every item in that list. True.
- **14 · `dci-p3`** — No series-position references in narration or DISPLAY text. Beat 4's "First… Second…" are internal list markers. Its Pointer's-gamut comparisons are against spaces already covered (sRGB, Rec. 2020), with no ordering claim.
- **15 · `hdr`** — Beat 1 "…that whole package is what Rec. twenty-one hundred standardizes, and Episode Ten takes that standard apart." — Episode 10 (BT Standards) does cover Rec. 2100 (its Beat 4), and the number is unchanged. True. Beats 3–6 preview PQ, HLG, HDR10 and Dolby Vision, all of which still follow (16–19). "Dolby Vision came first" (Beat 6) is the 2014 historical claim, not a series claim.
- **16 · `pq`** — Beat 1 "One episode back, P Q got a paragraph." — Episode 15 (HDR) is still the predecessor and gives PQ its Beat 3. True. Beat 4 "The swapchain color space, when we get to it, only labels the result." — Swapchain is still ahead (Episode 20). True, and it is the one forward pointer from the 1–20 block into the moved block that had to survive; it does, because it names the topic and Swapchain did not move relative to PQ.
- **17 · `hlog`** — Beat 1 "Last episode took apart P Q…" — Episode 16 is still the predecessor. True.
- **18 · `hdr10-hdr10plus`** — Beat 1 "The H D R episode left two names sharing a single beat: H D R ten and H D R ten plus." — Episode 15, Beat 5–6, true and still earlier. Beat 4 "One dynamic-metadata system remains… That is the next episode." — Episode 19 is Dolby Vision. True.
- **19 · `dolby-vision`** — Beat 1 "the H D R episode told that story" and "the same S T twenty eighty-four P Q from the P Q episode" — named, both earlier (15, 16). Beat 3 "H D R ten plus — last episode's subject —" — Episode 18 is still the predecessor. Beat 4 "So the arc closes where it started" — the HDR arc is still 16–19 and still closes here. All true.
- **20 · `swapchain-colorspace`** — Beat 1 "The last episodes took H D R apart — P Q, H L G, Dolby Vision — and left one question hanging." — Episodes 15–19 are still the immediately preceding block, and PQ (16), HLG (17) and Dolby Vision (19) are all in it. True. (Pre-existing note, *not* a renumber break and not flagged for a splice: the list omits HDR10/HDR10+ (18), which also sits in that block — it did so under the Dec 19 order too.) Beat 2's "the full wide gamut from the H D R episodes" and Beat 3's "the two encodings you have already met" (PQ, HLG) are both true. The episode makes no forward promise about CICP, so CICP's move does not touch it.
- **21 · `hdr-color-data`** — Written for its new slot, and it shows. Beat 3 "It is also the sc R G B of the swapchain episode" — Swapchain (20) is now its immediate predecessor; true and tighter than before. Beat 3's closing "Remember that shape. It comes back." — the shared-exponent shape returns in the very next episode, RGBM (22), Beat 2 (Radiance / RGBE: "R G B M keeps the shape"). True. Beat 4's closing "And that is where R G B M comes in." is a topic handoff with no positional claim, and RGBM is indeed next (22). Beat 1's "the ordinary texture every picture so far has lived in" is true of Episodes 1–20. BC6H is never named, as designed. Clear.
- **22 · `rgbm`** — No positional or episode references anywhere in the narration — which is why the insertion of Episode 21 in front of it breaks nothing. Beat 1's "no half floats, no H D R block compression" is a hypothetical-hardware premise, not a series claim, and it now lands as the direct continuation of Episode 21's own closing hypothetical ("where all the hardware gives you is an ordinary eight-bit texture and an alpha channel — you smuggle the range through instead"). Beat 2's Radiance / RGBE passage is what Episode 21's "Remember that shape. It comes back." was pointing at. Beat 4's "When the hardware offers you real H D R storage, you take it" is generic. Clear.
- **23 · `bc6h`** — Beat 4 "Which brings the comparison this pair of episodes is really about." — the pair is RGBM (22) + BC6H (23), still adjacent, still a pair. True. Beat 3's "usually plain half float" (for HDR data that needs alpha) is a backward topic reference to Episode 21's format, two episodes back, with no positional claim. Beats 1 and 3 name BC7 ("the same B P T C family as B C seven", "Alpha belongs to B C seven") — format facts with no ordering claim; BC7's planned episode (in the 24–32 block) coming *after* this one does not make either sentence false. Clear.
- **33 · `h273-cicp`** — Clear apart from finding A3. Beat 1's swapchain lines verified above (keep as-is). Beat 3's carriers — H.264, H.265, AV1, MP4, PNG — carry no positional claim; note the renumber actually *improves* this beat, since under the new order the H.264 (29), H.265 (30) and AV1 (32) episodes will precede this one, turning what were forward name-drops into backward references. Beat 4's "the swapchain lesson, one level down" is a named reference, still true. No reference to Paint anywhere — the old adjacency (Paint → CICP) is not depended on by either episode.
- **34 · `light-perception`** — No positional, episode-number, or ordering references in any beat. Its predecessor changed (BC6H under the old order, CICP now) and nothing in the script depends on who its predecessor is. Clear.
- **35 · `optics-lenses`** — Clear apart from finding A1 (Beat 1). Beats 2–7 contain no series references. Beat 1's first sentence ("Before color ever becomes numbers, it passes through glass") is a pipeline statement, not an ordering claim.
- **36 · `display-fundamentals`** — Clear apart from findings A2 and A4 (both Beat 1). Beat 3 "the next episode goes deep on projectors" — Projectors is 37, still next. Beat 4 "the next-but-one episode goes deep on screens" — Screens is 38, still next-but-one. Beat 5 "Which is exactly why the fundamentals come first" refers to this episode preceding the two deep dives (37, 38) — still true. The internal displays chain survived the move intact because the whole block moved together.
- **37 · `projectors`** — No positional or episode references. Its "rainbow fringes" / "no rainbow effect" lines (Beats 2–3) are the DLP color-separation artefact, not references to Episode 40 (Rainbow). Clear.
- **38 · `screens`** — No positional or episode references. Beat 6's "Micro L E D is the promised best of both" is the industry sense of "promised", not a series promise. Clear.
- **39 · `paint`** — No positional or episode references, and no claim to be last or second-to-last. It does not mention CICP or Rainbow, and nothing in any other episode references Paint as preceding anything — so Paint's move from "second-to-last, followed by CICP" to "followed by Rainbow (40)" breaks nothing in either direction. Its predecessor is still Screens (38, previously 27). Clear.

---

## Summary for the fix pass (when one is ordered)

1. **Two splices are needed now:** A1 (Optics, Ep 35, Beat 1) and A2 (Display Fundamentals, Ep 36, Beat 1).
2. **One splice is needed before the codec episodes are inserted ahead of CICP:** A3 (Ep 33, Beat 1) — put it on the codec-insertion checklist.
3. **One optional softening** (A4) only if Display Fundamentals Beat 1 is re-voiced for another reason.
4. **Text-only hygiene** (B1/B2) whenever the files are next touched; no rebuilds, no re-voices.
5. Everything else — including the Dec 20 CICP swapchain splice, the new Episode 21's handoffs to and from its neighbours, and the RGBM/BC6H pairing — is verified true under the new order.
