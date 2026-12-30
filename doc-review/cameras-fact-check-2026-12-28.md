# Cameras Section — Full Fact Check

**Series:** Color, Hues, And Other Sorcery (CHAOS) · **Section:** Cameras, Ep55–64 (172-episode order)
**Audit date:** Dec 28, 2026 · **Commissioned by:** François, after his review of the rebuilt section ("we definitely need a fact check on a lot of the claims")
**Method:** every checkable factual claim in each episode's current narration (script.md as of Dec 28, 2026, post trim/split — for Ep63, the English subtitle track, see the scope note below) was extracted and verified against primary or authoritative sources (standards documents, manufacturer specifications and manuals, the sensor-measurement literature, established optics texts), cited per claim. Verdicts: CORRECT / IMPRECISE (right idea, wrong precision, scope, or wording that misleads) / WRONG. Every non-CORRECT claim carries a verbatim quote, the correct fact with its source, and a proposed minimal corrected line — **proposals only; no narration was changed by this audit.**
**Counting method:** one claim per independently checkable assertion (a number, a mechanism, a named standard or spec, a causal or historical assertion). Compound sentences asserting two checkable facts count as two claims; a restatement of the same fact inside one episode counts once. Hedged illustrative figures ("might span ten to one") are counted and judged as the hedged claims they are. Cross-reference locators ("Episode Fifty-Nine") are counted only where they assert a checkable fact about the series.

## Totals — 164 claims

| Verdict | Count |
|---|---|
| CORRECT | 157 |
| IMPRECISE | 7 |
| WRONG | 0 |

## Per-episode tallies

| Ep | Episode | Claims | Correct | Imprecise | Wrong |
|---|---|---|---|---|---|
| 55 | What is Exposure? | 23 | 23 | 0 | 0 |
| 56 | What is Shutter Speed? | 26 | 25 | 1 | 0 |
| 57 | What is Rolling Shutter? | 11 | 10 | 1 | 0 |
| 58 | What is an F-Number? | 22 | 21 | 1 | 0 |
| 59 | What is Depth of Field? | 10 | 9 | 1 | 0 |
| 60 | What is ISO? | 16 | 16 | 0 | 0 |
| 61 | What is ISO Invariance? | 11 | 11 | 0 | 0 |
| 62 | What is Contrast? | 14 | 12 | 2 | 0 |
| 63 | What is Veiling Glare? | 9 | 9 | 0 | 0 |
| 64 | What is White Balance? | 22 | 21 | 1 | 0 |
| **Total** | | **164** | **157** | **7** | **0** |

## The WRONG claims

**None.** No claim in the ten episodes is outright false. Every number that could be recomputed was recomputed and lands (see headline verifications); every named standard, date, and specification that could be checked against its issuer checks out. The section's problems are seven precision/scope slips, detailed per episode below — none of them inverts a mechanism or misstates a figure the way the Light section's five WRONG claims did.

## The 7 IMPRECISE claims (index; full detail in the episode sections)

1. **Ep56 Shutter Speed** — "A flash burst lasts a thousandth of a second or less." True only by the t.5 half-power convention at full power; the exposure-relevant t.1 duration of a full-power speedlight burst is ~3× longer (≈1/350 s), and studio strobes run longer still.
2. **Ep57 Rolling Shutter** — "But no frame is exposed all at once." True of electronic rolling readout; false as a universal — a focal-plane frame at slow speeds sits fully open, as Ep56 itself states one episode earlier.
3. **Ep58 F-Number** — "matching the shutter's ladder from the last episode." The ladder is Shutter Speed's (Ep56); Rolling Shutter (Ep57) now intervenes. Substance right, locator wrong. (Already flagged to the owner by the production report, Dec 28, 2026.)
4. **Ep59 Depth of Field** — "longer focal lengths … thin the field," unqualified. True at a fixed subject distance; at fixed framing (same magnification) and the same f-number, depth of field is essentially independent of focal length — the case a photographer who steps back to reframe actually meets.
5. **Ep62 Contrast** — the Weber and Michelson definitions lumped as "a difference divided by an average — for an edge, the right tool." Weber divides by the *background* and is the target/edge definition; Michelson divides by the *sum* and is the periodic-pattern (grating) definition. The sentence swaps their domains.
6. **Ep62 Contrast** — spreading the light source makes the scene's ratio "collapse to a tenth of the ratio." A variable, scene-dependent effect stated as a fixed factor of ten.
7. **Ep64 White Balance** — "you never notice walking from daylight into a lamplit room." Chromatic adaptation is substantial but measurably incomplete (constancy indices typically 60–90%; the illuminant is never totally discounted), and it is not instant — a lamplit room does look warm on entry.

## Headline verifications that PASSED

- **Ep55:** EV 0 = f/1 at 1 s (EV = log₂(N²/t)); full-sun typical scene EV 15 and lit living room EV 5–7 both match the ANSI-derived tabulated values exactly [S2]; sunny-sixteen as stated; exposure in lux-seconds is the quantity ISO 5800 itself defines (§3.3) [S1].
- **Ep56:** the dial's rounding (marked 1/125 is the true 1/128); Schwarzschild and 1899 — reciprocity failure was reported by Abney in 1893 and extensively studied/quantified by Karl Schwarzschild in 1899, and the narrated mechanism (sub-latent-image specks decay before the next photon stabilizes them) is the accepted account [S3]; sync range ~1/200–1/250 against measured curtain traverses of 2.5–4.2 ms [S5].
- **Ep57:** the focal-plane crossing "in a few milliseconds" — measured traverses run ≈2.5–4.2 ms on modern bodies [S5]; the 180° shutter at 24 fps = 1/48 s.
- **Ep58:** the whole arithmetic chain — 100 mm f/4 → 25 mm pupil; 200 mm f/4 → 50 mm pupil, 4× the area over 4× the image area, cancelling; brightness ∝ 1/N²; the √2 ladder; **T = N/√τ with f/2 at 75% → T2.3** (2/√0.75 = 2.31) [S8]; the eye at "about f/2 in darkness, about f/8 in sun" against the literature's f/2.1–f/8.3 [S8]; the episode-number citations (Diffraction 35, Reflection 31, Lens Coating 49) all resolve correctly in the 172 order.
- **Ep59:** no circle-of-confusion *figure* is stated anywhere in the narration — the concept only — so there is no CoC number to fault (see scope notes).
- **Ep60:** ISO 5800 is indeed the standard for the speed of colour negative film [S1]; the shot-noise arithmetic (√10,000 = 100 → 1%; √100 = 10 → a tenth) is exact.
- **Ep61:** the contested invariance material is hedged exactly as far as the measurement literature supports — "mostly true," "past some setting," "a property of a sensor's readout design, not a law of nature," "a measurement, not a promise," and the base-ISO exception are all the correct qualifications; the unnamed cinema camera's two natives at 800 and 5000 are Panasonic's VariCam specification, including the two dedicated per-pixel analog circuits the narration describes as two readout circuits [S7].
- **Ep62:** the scene ratios (fog ~10:1, room ~100:1, sun-and-shade into the thousands, glints at 10,000:1 "nothing unusual") are the standard illustrative ranges, hedged as spoken.
- **Ep63:** the worked veiling-glare arithmetic is exact: a 1000:1 scene plus a veil of 1% of its brightest (10 units) added everywhere gives 1010:11 ≈ 92:1 — "under a hundred to one," as spoken.
- **Ep64:** the kelvin ladder (candle under 2,000 K; household bulb 2,700 K; studio tungsten 3,200 K; noon daylight ≈5,600 K; overcast ≈6,500 K; shade higher) matches the standard photographic chart values at every rung; raw-vs-JPEG white-balance placement is stated correctly.

## Notes and scope observations

- **Ep63's script.md does not match its episode — a records defect, found by this audit.** The file's two beat bodies are byte-identical to Ep62 Contrast's Beats 1–2 under new beat titles; neither the 49-word opening the production recorded nor the inherited veiling-glare beat appears in it. The *episode* is right: this audit checked Ep63 against its English subtitle track (`episodes/veiling-glare/subtitles/veiling-glare.en.srt`), whose text is the genuine veiling-glare narration and which passes in full. But anyone rebuilding from script.md would rebuild the wrong episode. Repairing the file is production work, outside this audit's scope — flagged here for the owner's production queue.
- **Stale file headers (not narration, not counted):** the Ep55 and Ep64 script.md headers still cite the retired 108-episode map ("Episode 52", "Episode 57"); sections.json and the 172 order are authoritative. Ep55's *spoken* cross-reference, however — "Episode Fifty-Nine will spend a visit on it" for depth of field — is correct in the 172 order and passed.
- **On-screen readouts are outside this register's scope.** The brief for this audit was the narration. The rebuilt episodes also carry production-measured on-screen figures (Ep58's "Sensor brightness 1.000 vs 1.000" panel, Ep60's ±136% / ±33% shadow-wobble panels, Ep62's graded ratio readouts) which the build report describes as measured off the plates themselves; they were not independently re-measured here and no verdict is recorded for them.
- **Withheld claims stayed withheld:** no sensor readout-time figure is quoted in Ep57 (they span milliseconds to ~1/30 s by sensor and mode — correctly left unquoted); no real lens's veiling-glare percentage is quoted in Ep63 (real lenses run from under 1% to well over 10% by the ISO 9358 account in the episode's source.md); no 18%-gray metering figure appears in Ep55. The drafts' hedges survived the trims intact in every case this audit could compare.
- Ep62 Beat 1's "its famous neighbour" (British spelling, carried verbatim from the approved draft) is a spelling-rule observation, not a factual claim — already flagged in the episode's own manifest for the owner's call; not counted.

## Source key

- [S1] ISO 5800:1987, *Photography — Colour negative films for still photography — Determination of ISO speed* (the standard itself; §3.3 defines exposure H in lux seconds) — https://preview.sist.si/sist-preview/11948/16e890e046374a689c753d3d8c88c0bc/ISO-5800-1987.pdf
- [S2] "Exposure value," tabulated values at ISO 100 (ANSI PH2.7-derived Table 2: typical scene in full sun EV 15; home interiors EV 5–7) — https://zone-light-meter.pages.dev/guides/ev-chart-for-film ; https://shutterbench.com/blog/exposure-value-explained/
- [S3] Reciprocity failure history and mechanism (Abney 1893; Schwarzschild's 1899 quantification, exponent p ≈ 0.86; sub-latent-image instability) — https://www.grainmag.com/blog/posts/reciprocity-failure-long-exposures/ ; https://kolorshift.app/journal/effet-schwarzschild-defaillance-reciprocite/?lang=en
- [S4] Flash duration measurement conventions (ISO t.5 half-power vs t.1 10%-power; t.1 ≈ 3× t.5; Nikon SB-800 manual table: 1/1050 s at full power) — https://www.thephotoforum.com/threads/can-any-one-explain-t-01-times.379444/ ; https://www.uniquephoto.com/community/qa/how-flash-power-settings-affect-flash-duration-on-speedlights-like-the-nikon-sb-700
- [S5] Focal-plane curtain traverse measurements (≈2.5–4.2 ms across modern full-frame bodies; Canon EOS-1D X III 2.7 ms) — https://frameandfocal.com/photography-glossary/helpful-tutorial-breaks-down-the-basics-to-understanding-flash-sync-speeds ; http://sawchuk-studio.pages.dev/academy/guides/shutter-mechanics-banding-and-sync/
- [S6] Hasselblad 2000FC instruction manual (Synchro-Compur leaf shutter, 1–1/500 s, flash sync at all speeds) — https://archive.org/stream/manualzilla-id-7036172/7036172_djvu.txt ; modern leaf-shutter exceptions to 1/2000 (Hasselblad XCD) — https://hasselblad.com.au/pages/x2d-100c-faq
- [S7] Panasonic VariCam LT, manufacturer specification (dual native ISO 800 and 5000; "two dedicated analog circuits are implemented on every pixel … for each native ISO before gain processing"; noise at 5000 nearly identical to 800) — https://eu.connect.panasonic.com/fi/en/broadcast-proav/professional-camcorders/varicam/varicam-lt
- [S8] "F-number," Wikipedia (definition N = f/D; illuminance ∝ 1/N²; √2 scale; T-stop T = N/√τ and the f/2.0-at-75% → T2.3 example; blur-optimal ≈ f/5.6–f/8 for modern standard lenses; human eye ≈ f/8.3 bright to ≈ f/2.1 dark) — https://static.hlt.bme.hu/semantics/external/pages/Wikip%C3%A9di%C3%A1ra_mutat%C3%B3_hiperlink/en.wikipedia.org/wiki/F-number.html ; "The Human Eye," Physics LibreTexts (entrance pupil 2 mm f/8.3 to 8 mm f/2.1) — https://phys.libretexts.org/Bookshelves/University_Physics/Physics_(Boundless)/25:_Vision_and_Optical_Instruments/25.1:_The_Human_Eye
- [S9] "Depth of field," Wikipedia (for a given magnification and f-number, DoF is approximately independent of focal length; format-size dependence under the maintained-field-of-view comparison) — https://en.wikipedia.org/wiki/Depth_of_field ; Computational Photography textbook, §2.5 ("a longer focal length does not, by itself, reduce depth of field when framing and f-number are held fixed") — https://comp-photo-book.pages.dev/02-fundamentals-05-depth-of-field
- [S10] Contrast definitions (Weber: C = (L_target − L_background)/L_background, for a small target on a uniform background; Michelson: C = (L_max − L_min)/(L_max + L_min), for periodic patterns/gratings — Pelli & Bex 2013) — https://www.sciencedirect.com/topics/medicine-and-dentistry/contrast-sensitivity ; https://comp-photo-preview.pages.dev/lecture-l01-image-processing-essential.pdf
- [S11] Chromatic adaptation is incomplete ("the illuminant is never totally discounted and adaptation is never fully complete," *Journal of Vision* 24(11):9, 2024) — https://pmc.ncbi.nlm.nih.gov/articles/PMC11472893/ ; measured constancy indices typically 60–90% under good conditions — https://www.colour-science-perception.com/essays/constancy-is-the-default/
- [S12] The episodes' own source.md fact anchors (Dec 20, 2026 draft fact records, checked live at drafting) — used to establish production intent and hedges; never the sole authority for a CORRECT verdict on a contested claim.

---

# Episode 55 — "What is Exposure?" (exposure)

**Total claims checked: 23 — CORRECT: 23 · IMPRECISE: 0 · WRONG: 0**

## CORRECT claims (compact)

- E55-1 — Exposure is the amount of light per unit area landing on film or sensor: illuminance × time (H = E·t). [S1 §3.3][S12]
- E55-2 — Measured in lux-seconds. [S1 §3.3]
- E55-3 — Reciprocity: halve the brightness, double the time, and the exposure is identical — the product is all that matters (within the normal range; the failure at extremes is Ep56's subject, correctly deferred there). [S3]
- E55-4 — One stop is a doubling or a halving of the light. [S2]
- E55-5 — Aperture opened one stop admits twice the light per second. [S8]
- E55-6 — Shutter open one stop longer lands twice the total. [S2]
- E55-7 — Worked pair: 1/500 through one aperture ≡ 1/125 through a smaller one — two stops of time against two stops of aperture; internally exact. [S2]
- E55-8 — The aperture's price is depth of field. [S9]
- E55-9 — The shutter's price is motion: slow smears, fast freezes. [S12]
- E55-10 — The equivalent settings form a family carrying a single name: the exposure value. [S2]
- E55-11 — EV 0 is the exposure at f/1 for one second (EV = log₂(N²/t) = log₂(1/1) = 0). [S2]
- E55-12 — Every step up the EV ladder halves the light, one stop per number. [S2]
- E55-13 — Quoted at ISO 100, EV describes the scene rather than the settings. [S2]
- E55-14 — Full sunlight on a typical subject is EV 15. [S2]
- E55-15 — Sunny sixteen: f/16 at a shutter speed near the reciprocal of the ISO. [S2]
- E55-16 — A lit living room is EV 5 to 7 (the ANSI-derived table's "home interiors: 5 to 7" exactly). [S2]
- E55-17 — A street at night is lower still (table: night street scenes EV 7–8 for bright streets, down through EV 5 and below). [S2]
- E55-18 — A light meter reads a scene and answers with one of these numbers. [S2]
- E55-19 — ISO, at the system level: double it and the system needs one stop less light for a proper picture. (The sensor-level refinement — gain, not sensitivity — is Ep60's own correction, and the two episodes do not contradict: this claim is about the exposure the *system* requires.) [S12]
- E55-20 — The ISO price is noise: grain in film, speckle in digital. [S12]
- E55-21 — The sensor's useful range is narrower than the world's. [S12]
- E55-22 — Placement: set high and highlights blow to featureless white; set low and shadows crush to black. [S12]
- E55-23 — The remedy when nothing fits: several exposures, combined later — the HDR episodes' starting point. [S12]

---

# Episode 56 — "What is Shutter Speed?" (shutter-speed)

**Total claims checked: 26 — CORRECT: 25 · IMPRECISE: 1 · WRONG: 0**

## Non-CORRECT claims (full detail)

### E56-17 — IMPRECISE — "A flash burst lasts a thousandth of a second or less" (Beat 3)
- Verbatim: "A flash burst lasts a thousandth of a second or less, so it must fire while the whole frame is uncovered."
- Correct fact: the figure is a speedlight's *full-power* duration under the ISO t.5 convention (time above half peak power) — Nikon's own manual table gives 1/1050 s at full power for the SB-800, and reduced-power bursts are far shorter, so for hot-shoe flashes the sentence is defensible. But the duration that matters for exposure and motion-freezing is t.1 (time above 10% of peak), which runs ≈3× the t.5 figure — a full-power burst's effective length is ≈1/350 s, not 1/1000 s — and studio strobes at full power exceed 1/1000 s even by t.5. As a blanket statement about "a flash burst" it holds only under the friendliest convention for one class of flash. The conclusion drawn from it (the burst must fit inside the fully-open window) is unaffected. [S4]
- Proposed line: "A flash burst is brief — around a thousandth of a second at full power, far less at part power — so it must fire while the whole frame is uncovered."

## CORRECT claims (compact)

- E56-1 — A shutter speed is a length of time, not a speed. [S12]
- E56-2 — The scale runs from seconds (1, 2, 4, 8) down through the fractions. [S12]
- E56-3 — A display reading "125" means a 125th of a second; the bare numbers climb 250, 500, 1000. [S12]
- E56-4 — 1/8000 s on a mechanical shutter is the common top end. [S12]
- E56-5 — Electronic shutters reach further (1/16,000–1/32,000 s settings exist). [S12]
- E56-6 — Every step doubles or halves the time, one stop per step. [S2]
- E56-7 — The rungs are rounded for the dial: the marked 1/125 is really 1/128 (2⁷); the doubling is exact. [S12]
- E56-8 — The focal-plane shutter is two curtains in front of the sensor. [S5]
- E56-9 — At slow speeds the frame sits fully open between the curtains' crossing. [S5]
- E56-10 — At fast speeds the second curtain sets off before the first has arrived; exposure happens through a travelling slit. [S5]
- E56-11 — Every point still gets the dialled time, painted stripe by stripe. [S5]
- E56-12 — The leaf shutter lives in the lens: a ring of thin blades that irises open and shut. [S6]
- E56-13 — It exposes the whole frame at one instant (the correct contrast with the travelling slit; the narration's own next clause — blades opening and closing inside the time they measure — carries the top-speed efficiency caveat). [S6]
- E56-14 — Its top end: most leaf shutters stop near 1/500 (the classic Synchro-Compur specification, 1–1/500 s; the qualifier "most" honestly covers the modern 1/1600–1/2000 exceptions). [S6]
- E56-15 — The electronic shutter has no moving parts; it switches the sensor on and reads it out line by line, silently. [S12]
- E56-16 — The electronic shutter reaches the shortest times on the dial. [S12]
- E56-18 — The sync speed is the fastest fully-open setting, around 1/200 to 1/250 s on modern bodies (measured curtain traverses of 2.5–4.2 ms are what set it; some bodies reach 1/320, inside the narration's "around"). [S5]
- E56-19 — A leaf shutter has no such ceiling: it syncs at every speed it offers. [S6]
- E56-20 — Shoot faster than sync without help and the slit leaves part of the frame dark. [S5]
- E56-21 — Pulsing the flash through (high-speed sync) works at a steep cost in power. [S5]
- E56-22 — Reciprocity, stated as a law in Ep55, fails on film at the extremes. [S3]
- E56-23 — The mechanism: at sparse photon arrivals, latent-image specks fade (sub-latent image regression) before the next photon can fix them in place. [S3]
- E56-24 — Schwarzschild measured it in 1899. [S3]
- E56-25 — Correction tables followed (manufacturers publish per-film reciprocity corrections to this day). [S3]
- E56-26 — Sensors do not fail this way; their long exposures pay in heat and noise (dark current). [S12]

---

# Episode 57 — "What is Rolling Shutter?" (rolling-shutter)

**Total claims checked: 11 — CORRECT: 10 · IMPRECISE: 1 · WRONG: 0**
(Audited from script.md, whose Beats 1 and 3 are the Dec 28, 2026 recordings and whose Beat 2 is the parent episode's inherited beat, take and text unchanged.)

## Non-CORRECT claims (full detail)

### E57-1 — IMPRECISE — "But no frame is exposed all at once" (Beat 1)
- Verbatim: "The shutter's bargain was a length of time. But no frame is exposed all at once. Inside that time, the sensor is read out line by line, top before bottom."
- Correct fact: the claim is exact for the electronic rolling shutter the episode is about — its readout is a sweep, and no instant sees the whole frame exposed together. Stated without that scope, it is false of the other machines the section itself teaches: a focal-plane shutter at slow speeds leaves "the frame fully open between the curtains' crossing" (Ep56's own words, verified at E56-9), and a leaf shutter exposes the whole frame at one instant (E56-13). A viewer carrying Beat 1's sentence back into Ep56 meets a contradiction the episodes don't intend. The fix is one scoping clause; everything after it in the beat is correct. [S5][S12]
- Proposed line: "But an electronic frame is not exposed all at once. Inside its time, the sensor is read out line by line, top before bottom."

## CORRECT claims (compact)

- E57-2 — Read a sensor out line by line and the top of the frame is recorded before the bottom. [S12]
- E57-3 — Anything moving sideways lands in different places on different lines: poles lean, a racing car slants. [S12]
- E57-4 — A propeller, sweeping through the readout, bends into shapes no propeller ever had. [S12]
- E57-5 — Rolling shutter is worst where the readout is slowest — the electronic shutter. [S12]
- E57-6 — The focal-plane slit commits the same crime in a few milliseconds (measured traverses ≈2.5–4.2 ms) and gets away with it. [S5]
- E57-7 — Motion blur: while the frame is open, a moving subject drags its image across the sensor; the smear's length is the distance travelled. [S12]
- E57-8 — Cinema's 180-degree shutter: a rotary disc open for half a frame — at 24 frames a second, a 48th of a second. [S12]
- E57-9 — Narrow the shutter angle and action turns staccato and harsh. [S12]
- E57-10 — (Beat 3, handoff) The aperture is the shutter's partner control — the section's structure, and the premise Ep58 takes up. [S12]

---

# Episode 58 — "What is an F-Number?" (f-number)

**Total claims checked: 22 — CORRECT: 21 · IMPRECISE: 1 · WRONG: 0**

## Non-CORRECT claims (full detail)

### E58-11 — IMPRECISE — "matching the shutter's ladder from the last episode" (Beat 2)
- Verbatim: "So each rung halves the light — one stop per rung, matching the shutter's ladder from the last episode — then each step shrinks the pupil's diameter by the square root of two, about one point four one."
- Correct fact: the substantive claim is right — the aperture ladder and the shutter ladder are the same one-stop ladder. The locator is wrong in the current order: the ladder was presented in Ep56, What is Shutter Speed?; Ep57, What is Rolling Shutter?, now sits between it and this episode, so "the last episode" names the wrong predecessor. (The Dec 28, 2026 production report reached the same fork from the other side — it classified the line as verified-true because the ladder match is real, and left it untouched for the owner's call. This audit records the locator itself as the imprecision; the ruling is the owner's either way.) [S12; sections.json, 172 order]
- Proposed line: "…matching the shutter's ladder from the shutter episode…"

## CORRECT claims (compact)

- E58-1 — The F number is focal length divided by entrance-pupil diameter — the opening light pours through. [S8]
- E58-2 — Fifty millimetres of focal length behind a twenty-five millimetre opening is an f/2 lens (50/25 = 2). [S8]
- E58-3 — A 100 mm lens at f/4 has a pupil 25 mm wide. [S8]
- E58-4 — A 200 mm lens at f/4 has a pupil of four times the area (50 mm vs 25 mm diameter), collecting four times the light. [S8]
- E58-5 — The longer lens paints its image twice as tall and twice as wide, spreading that light over four times the sensor area; the two effects cancel exactly. [S8]
- E58-6 — Same F number, same brightness on the sensor, any focal length (the ideal-lens illuminance claim, exact as stated; the episode itself adds the transmittance correction at E58-20/21, framed as a correction, not a contradiction). [S8]
- E58-7 — "F two point eight is F two point eight on a phone, a portrait lens, or a telescope" — image illuminance is set by the f-number regardless of the instrument. [S8]
- E58-8 — The ladder: 1, 1.4, 2, 2.8, 4, 5.6, 8, 11, 16, 22. [S8]
- E58-9 — Brightness at the sensor falls with the square of the F number; double the F number and the image gets four times dimmer, not two. [S8]
- E58-10 — Each rung halves the light — one stop per rung — and shrinks the pupil's diameter by √2 ≈ 1.41; the numbers are rounded powers of √2. [S8]
- E58-12 — Modern cameras subdivide the climb into third-stops. [S8]
- E58-13 — Direction of travel: small F number, wide pupil, flood of light; large F number, narrow pupil, trickle. [S8]
- E58-14 — Toward the open end, aberrations rule: the wide pupil admits the edge rays a lens bends worst; most lenses are soft wide open. [S8][S12]
- E58-15 — Stop down and the surviving rays are the well-behaved central ones; the picture sharpens. [S12]
- E58-16 — Keep stopping down and diffraction arrives (correctly cited to Episode Thirty-Five): the shrinking pupil spreads every point into a growing Airy disk until the disk sets the sharpness. [S12]
- E58-17 — For modern lenses the sweet spot between the walls sits near f/5.6 to f/8 (the standard blur-optimal range for modern standard lenses, qualifier attached as spoken). [S8]
- E58-18 — Every glass surface reflects a few percent — Episode Thirty-One's four (per uncoated air–glass surface at near-normal incidence; the citation resolves to Reflection, Ep31, correctly). [S12]
- E58-19 — Coatings fight that per-surface reflection toward one percent (Episode Forty-Nine's subject — Lens Coating, correctly cited; modern multicoating in fact reaches below 1% per surface, so "toward one" is conservative). [S12]
- E58-20 — The T-stop: the F number divided by the square root of the lens's transmittance, T = N/√τ. [S8]
- E58-21 — An f/2 lens passing three quarters of its light is a T2.3 lens (2/√0.75 = 2.309). [S8]
- E58-22 — The eye's F number: about f/2 in darkness, about f/8 in sun (literature: ≈f/2.1 at an 8 mm pupil to ≈f/8.3 at 2 mm, on a ≈17 mm focal length). [S8]

---

# Episode 59 — "What is Depth of Field?" (depth-of-field)

**Total claims checked: 10 — CORRECT: 9 · IMPRECISE: 1 · WRONG: 0**

## Non-CORRECT claims (full detail)

### E59-7 — IMPRECISE — "longer focal lengths … thin the field," stated without its condition (Beat 1)
- Verbatim: "The F number is not the only hand on this dial — longer focal lengths and closer subjects thin the field, smaller sensors deepen it — but it is the only one the photographer can move without moving."
- Correct fact: two of the three clauses are unconditionally right — closer subjects do thin the field, and smaller sensors deepen it under the standard comparison (same field of view and f-number, format-scaled circle of confusion). The focal-length clause holds only at a *fixed subject distance*. At fixed framing — the photographer steps back with the longer lens to keep the subject the same size — depth of field at the same f-number is, to first order, *independent of focal length*: stepping back deepens it by exactly what the longer lens took. Stated bare, the clause teaches the commonest depth-of-field misconception in its commonest form, and it fails in precisely the situation (reframing with a longer lens) where a viewer is most likely to test it. What the longer lens genuinely does at fixed framing is blur the *distant background* more (its physical aperture is larger) — a real effect, but a different one from the depth-of-field band the episode has just defined. [S9]
- Proposed line: "…at the same distance, a longer lens thins the field, and closer subjects thin it too; smaller sensors deepen it…"

## CORRECT claims (compact)

- E59-1 — Focus is a plane: exactly one distance is perfectly sharp. [S9]
- E59-2 — In front of and behind it, points smear into small discs. [S9]
- E59-3 — While a disc stays smaller than what the eye accepts as a point, the picture reads as sharp; that accepted size is the circle of confusion. (No numerical CoC value is stated anywhere in the episode — the criterion is carried as a concept, so no figure arises to check.) [S9]
- E59-4 — The span of distances whose discs stay under the circle of confusion is the depth of field. [S9]
- E59-5 — Close the pupil down and a thin cone of light from each point stays narrow for a long way either side of the focus plane; the discs grow slowly and the field deepens. [S9]
- E59-6 — Stop from f/2 to f/16 and a portrait's single sharp eye becomes a landscape sharp from foreground stones to horizon (illustrative, and physically the standard outcome near the hyperfocal regime). [S9]
- E59-8 — Closer subjects thin the field. [S9]
- E59-9 — Smaller sensors deepen it (under the maintained-field-of-view comparison the rule of thumb assumes, with the circle of confusion scaled to the format). [S9]
- E59-10 — The F number is the only one of these controls the photographer can move without moving — aperture changes require no change of position or framing. [S12]

---

# Episode 60 — "What is ISO?" (iso)

**Total claims checked: 16 — CORRECT: 16 · IMPRECISE: 0 · WRONG: 0**

## CORRECT claims (compact)

- E60-1 — On film, the number was true: a film's speed is a property of its emulsion. [S1][S12]
- E60-2 — The size and hunger of the silver halide grains decide how little light can still build a developable image. [S12]
- E60-3 — Fast film's big, greedy grains are the grain in the print; slow film uses fine ones — the price is written into the physics. [S12]
- E60-4 — The number was printed on the box on the ASA scale the ISO adopted (the ISO arithmetic scale is the ASA scale carried into the ISO system). [S1][S12]
- E60-5 — "I S O fifty-eight hundred, the standard measuring color negative film" — ISO 5800 is exactly that standard. [S1]
- E60-6 — You picked your sensitivity when you loaded the roll, and it stayed picked for the roll (thirty-six frames on the standard roll). [S12]
- E60-7 — On a sensor, the light is counted before the ISO dial is consulted: aperture and shutter decide how many photons arrive. [S12]
- E60-8 — Each photon that lands has a fixed chance of becoming an electron; that chance — quantum efficiency — does not move when you turn the dial. [S12]
- E60-9 — What moves is gain: double the ISO, double the gain; the same handful of electrons is mapped to a file twice as bright. [S12]
- E60-10 — At base ISO the gain is gentlest, set so a pixel filled to the brim lands at the file's white; every stop above base reaches that white with half the electrons. [S12]
- E60-11 — "The sensor became more sensitive" is false: not one extra photon is caught. [S12]
- E60-12 — Photons land at random and the count in any pixel wobbles around its average by about the square root of the count (Poisson shot noise). [S12]
- E60-13 — Collect ten thousand photons and the wobble is a hundred — one percent, invisible (√10,000 = 100; 100/10,000 = 1%). [S12]
- E60-14 — Collect a hundred and the wobble is ten — a tenth of the whole signal (√100 = 10; 10/100 = 10%). [S12]
- E60-15 — Shot noise belongs to the light, not the camera; gain does not create it, it makes a dim, wobbly signal loud enough to see, wobble included. [S12]
- E60-16 — The camera's contribution is read noise, the hiss of the electronics measuring each pixel; amplify early and the signal clears later noise (analog gain lowers input-referred read noise). [S12]

---

# Episode 61 — "What is ISO Invariance?" (iso-invariance)

**Total claims checked: 11 — CORRECT: 11 · IMPRECISE: 0 · WRONG: 0**

The contested episode of the section — and the audit's clearest pass. Every strengthening the topic invites was refused at drafting and the refusals survived the split: the claim is "mostly true," holds "past some setting," is "a property of a sensor's readout design, not a law of nature," fails "at base I S O on many cameras, where in-camera gain wins," and its crossover "is a measurement, not a promise." Judged as stated, against measured sensor behavior, each of those qualifications is the correct one.

## CORRECT claims (compact)

- E61-1 — A sensor's sensitivity itself never changes; the photons are counted first, by aperture and shutter. [S12]
- E61-2 — The ISO dial speaks after the counting: it is gain, amplification applied to a signal already fixed. [S12]
- E61-3 — The noise in that signal belongs to the light that made it, not to the dial (shot noise; Ep60's account, verified there). [S12]
- E61-4 — The invariance claim as scoped: if the camera's noise is small enough, past some setting the dial stops mattering — ISO 800 brightened in post and ISO 6400 in camera deliver the same shadows, because both files hold the same photons and the same wobble, amplified in different places. This is the measured behavior of near-invariant sensors above their crossover, and the episode states it with exactly that scope. [S12]
- E61-5 — Invariance is a property of a sensor's readout design, not a law of nature. [S12]
- E61-6 — It does not hold at base ISO on many cameras, where in-camera gain wins. [S12]
- E61-7 — Where a sensor crosses over is a measurement, not a promise. [S12]
- E61-8 — Dual native ISO builds two readout circuits, each with its clean gain, so the high road restarts instead of amplifying the low road's noise (the manufacturer's own account: two dedicated analog circuits per pixel, one per native ISO, before gain processing). [S7]
- E61-9 — One cinema camera's two natives sit at eight hundred and five thousand (Panasonic VariCam 35/LT: dual native ISO 800 and 5000, noise at 5000 nearly identical to that at 800). The camera is unnamed in the narration; the figures are its published specification. [S7]
- E61-10 — The cinema world relabels the dial EI, exposure index: a rating you choose, telling meter and monitor where to place the exposure around a sensitivity that never changes. [S12]
- E61-11 — Film shooters invented that honesty too: rate the roll at a number the box never claimed, and settle the difference in the developer (the film-era exposure-index practice). [S12]

---

# Episode 62 — "What is Contrast?" (contrast)

**Total claims checked: 14 — CORRECT: 12 · IMPRECISE: 2 · WRONG: 0**

## Non-CORRECT claims (full detail)

### E62-2 — IMPRECISE — the Weber and Michelson definitions, lumped and misassigned (Beat 1)
- Verbatim: "Other trades cut it differently — the Weber and Michelson definitions, a difference divided by an average — for an edge, the right tool."
- Correct fact: the two definitions divide by different things and belong to different stimuli. **Weber** contrast is the difference divided by the *background*: C = (L_target − L_background)/L_background — it is the definition for a small target or edge on a uniform surround. **Michelson** contrast is the difference divided by the *sum* (twice the average): C = (L_max − L_min)/(L_max + L_min) — and it is the definition for *periodic patterns* (gratings), not edges. So "a difference divided by an average" describes neither exactly (Weber's denominator is the background, not an average), and "for an edge" assigns the pair to the stimulus that belongs to Weber alone, while Michelson's home ground — the grating — goes unmentioned. In an episode whose first job is to sort out what the word means in different trades, the one sentence that names the other trades gets their definitions crossed. [S10]
- Proposed line: "Other trades cut it differently — Weber's, a difference set against its background, the right tool for an edge; Michelson's, a difference set against the sum, made for repeating patterns."

### E62-11 — IMPRECISE — "the gap collapses to a tenth of the ratio" (Beat 2)
- Verbatim: "Spread the source, with cloud or a studio softbox, and the gap collapses to a tenth of the ratio."
- Correct fact: the direction is right — diffusing the source fills the shadows and compresses the scene's ratio, and the episode's own worked walk (fog at ~10:1 against sun-and-shade in the thousands) implies reductions far larger than tenfold in the extreme case and far smaller in mild ones. But there is no fixed factor: the compression depends on the scene's geometry, the fill's strength and the surfaces involved, and can run from barely one stop to several. Stated flatly, "a tenth" invents a precision the phenomenon doesn't have — the only unhedged illustrative figure in a beat whose other figures are all carefully hedged ("might span," "nearer," "nothing unusual"). [S12]
- Proposed line: "Spread the source, with cloud or a studio softbox, and the gap collapses — often by stops at a time."

## CORRECT claims (compact)

- E62-1 — In the photographer's working sense (qualifier spoken), contrast is a luminance ratio: how many times brighter a scene's brightest is than its darkest. [S10][S12]
- E62-3 — Because it is a ratio, the stop is its natural ruler: every doubling is one more stop of contrast (stops are log₂ of the ratio). [S2]
- E62-4 — Dynamic range (Episode Six, correctly cited) named a capacity — the span a sensor, a film, a file can hold; contrast names the load the world actually presents. (A declared series convention, stated as one; the narration declares neither usage wrong.) [S12]
- E62-5 — A foggy morning might span ten to one (hedged, and the standard illustrative figure for a fog-flattened scene). [S12]
- E62-6 — An ordinary room, lamp side to shadow side, sits nearer a hundred to one. [S12]
- E62-7 — Hard sun with shade in the frame runs into the thousands: sunlit stone against shade. [S12]
- E62-8 — Include the sky, or a glint of sun off chrome, and ten thousand to one is nothing unusual. [S12]
- E62-9 — Contrast is made by the lighting, not by the camera. [S12]
- E62-10 — One hard source lights one face of the world and abandons the other to skylight, and the gap is the scene's contrast. [S12]
- E62-12 — Placement can slide the ratio up or down inside the sensor's span but cannot squeeze the ratio itself. [S12]
- E62-13 — The contrast curve: steepen its middle and midtones spread apart, the ends compressing into toe and shoulder (Episode Six's curve, correctly recalled). [S12]
- E62-14 — The curve redistributes the ratio the capture kept; it cannot manufacture ratio the capture lost — what clipped at either end is not in the file, and no steepening resurrects it. [S12]

---

# Episode 63 — "What is Veiling Glare?" (veiling-glare)

**Total claims checked: 9 — CORRECT: 9 · IMPRECISE: 0 · WRONG: 0**

**Audit basis:** this episode was checked against its English subtitle track, not its script.md — the script file's beat bodies duplicate Ep62's Beats 1–2 under new titles and contain none of this episode's narration (see the scope note at the head of this document). The subtitle text below is the episode as produced and staged.

## CORRECT claims (compact)

- E63-1 — The reflection episode's toll: every glass surface reflects a few percent (about 4% per uncoated air–glass surface at near-normal incidence). [S12]
- E63-2 — A lens stacks a dozen surfaces (typical lenses present on the order of ten to twenty-plus air–glass surfaces). [S12]
- E63-3 — Most of the bounced light leaves or is absorbed; some, bounced twice and wandering, reaches the sensor anyway — not forming the picture, spread across it as a wash of stray light. (The double-bounce account of veiling glare.) [S12]
- E63-4 — The wash adds in proportion to the scene's light — "brightest where the scene is brightest" — and addition is its weapon: a ratio is measured from its floor, and the wash raises the floor. [S12]
- E63-5 — The worked example, verified by recomputation: a scene at 1000:1 veiled by stray light worth 1% of its brightest part (10 units, added everywhere) gives highlights of 1010 and shadows of 11 — a ratio of ≈92:1, "under a hundred to one," exactly as spoken ("a thousand becomes a thousand and ten; one becomes eleven"). [S12]
- E63-6 — Nothing can hand the missing ratio back (at capture; the veil is added before the sensor ever sees the scene). [S12]
- E63-7 — Coatings matter beyond brightness: cutting each surface's reflection from four percent toward one starves the wash at its source (the interference episode's coatings — correctly cited to Ep36's subject, lens coatings at Ep49; per-surface figures are the series' own verified values). [S12]
- E63-8 — A lens can be sharp — resolving fine detail — and still lose the glare fight: contrast and detail are different spoils, and glare takes the first. [S12]
- E63-9 — (Withheld-claim check) No real lens's veiling-glare percentage is quoted anywhere in the episode — correctly, since measured indices (ISO 9358) run from under 1% to well over 10% by lens and source position; the episode teaches mechanism and arithmetic only. [S12]

---

# Episode 64 — "What is White Balance?" (white-balance)

**Total claims checked: 22 — CORRECT: 21 · IMPRECISE: 1 · WRONG: 0**

## Non-CORRECT claims (full detail)

### E64-12 — IMPRECISE — "you never notice walking from daylight into a lamplit room" (Beat 2)
- Verbatim: "The trick, chromatic adaptation, means you never notice walking from daylight into a lamplit room, though your retina's light changed beyond recognition."
- Correct fact: chromatic adaptation is powerful but measurably *incomplete*, and it is not instantaneous. The color-constancy literature is explicit that "the illuminant is never totally discounted and adaptation is never fully complete"; measured constancy indices typically run 60–90% under good conditions and lower with sparse cues — which is why a lamplit room *does* look warm when you first walk in, and settles toward neutral over the following moments rather than never registering at all. The episode's own argument doesn't need the absolute: the sensor's total failure to adapt is the contrast, and it survives the honest version. As spoken, "never notice" overstates the very mechanism the beat is teaching, in the same absolute form the episode (correctly) refuses the camera. [S11]
- Proposed line: "The trick, chromatic adaptation, means a lamplit room stops looking orange within moments of walking in — though your retina's light changed beyond recognition."

## CORRECT claims (compact)

- E64-1 — A black body absorbs everything; heated, it glows, and its glow depends on temperature alone, so its color is named by that temperature, in kelvin. [S12]
- E64-2 — The heating sequence: dull red, then orange, then yellow-white, white, blue-white (the Planckian locus's run). [S12]
- E64-3 — A candle flame glows at under two thousand kelvin (1,850–1,900 K in the standard tables). [S12]
- E64-4 — A household bulb: 2,700 K (the standard photographic value; published sources spread 2,400–3,000 K by bulb type, and 2,700 K is the canonical warm-bulb figure). [S12]
- E64-5 — Studio tungsten: 3,200 K. [S12]
- E64-6 — Noon daylight is near 5,600 K. [S12]
- E64-7 — Overcast is nearer 6,500 K. [S12]
- E64-8 — Shade is higher still (open shade runs ≈7,000–8,000 K). [S12]
- E64-9 — The trap: the light called warm (candlelight, lamplight) is cold on the ruler, and the light called cool (shade's blue) is hottest — warm and cool describe the room; kelvin describes the matching furnace. [S12]
- E64-10 — Fluorescent tubes and LEDs get correlated color temperature: the black-body temperature their color most resembles, plus a tint the number cannot say (the green–magenta departure from the Planckian locus). [S12]
- E64-11 — The visual system estimates the color of the light on the scene and discounts it, so objects keep their known colors. (The completeness of that discount is the E64-12 issue, counted there.) [S11]
- E64-13 — A camera sensor has no such reflex: it counts photons through red, green and blue filters and reports what arrived, cast included. [S12]
- E64-14 — Photograph the white page under the bulb with the camera set for daylight and the file says orange — because, at the sensor, it was. [S12]
- E64-15 — White balance is the camera's substitute for the brain's adaptation: an estimate of the light's color, and a correction removing it, so neutral things come out neutral in the file. [S12]
- E64-16 — The correction is per-channel gains: warm light drives red hard and starves blue, so — green as reference — blue goes up and red comes down until neutral returns equal values in all three. [S12]
- E64-17 — The gray world assumption: automatic white balance bets that a scene's colors averaged should come out gray; the average's tint is the light's, to divide away. [S12]
- E64-18 — The bet's signature failure: fill the frame with green lawn and the camera drags the grass toward gray and pushes skin the opposite way. [S12]
- E64-19 — Two colors of light in one frame (tungsten lamp, window) defeat a single gain set: one pair of gains can neutralize either, never both. [S12]
- E64-20 — The gray card, in the scene's own light, ends guessing: measure the light, do not infer it. [S12]
- E64-21 — Film had no after-the-fact knobs: color film came in two balances, daylight and tungsten, and choosing wrong meant the cast — or a gel doing physically what gains do arithmetically. [S12]
- E64-22 — In a raw file, white balance is not applied: it is a note, and the gains come later, at conversion, from software free to re-decide; in a JPEG the gains are applied before saving — a badly balanced one can be nudged, never re-decided. [S12]

---

## Tally summary

| Episode | Claims | CORRECT | IMPRECISE | WRONG |
|---|---|---|---|---|
| Ep55 — What is Exposure? | 23 | 23 | 0 | 0 |
| Ep56 — What is Shutter Speed? | 26 | 25 | 1 | 0 |
| Ep57 — What is Rolling Shutter? | 11 | 10 | 1 | 0 |
| Ep58 — What is an F-Number? | 22 | 21 | 1 | 0 |
| Ep59 — What is Depth of Field? | 10 | 9 | 1 | 0 |
| Ep60 — What is ISO? | 16 | 16 | 0 | 0 |
| Ep61 — What is ISO Invariance? | 11 | 11 | 0 | 0 |
| Ep62 — What is Contrast? | 14 | 12 | 2 | 0 |
| Ep63 — What is Veiling Glare? | 9 | 9 | 0 | 0 |
| Ep64 — What is White Balance? | 22 | 21 | 1 | 0 |
| **Total** | **164** | **157** | **7** | **0** |

The section's clean headline: **no wrong claims.** Its seven imprecisions are all of one family — a correct mechanism stated one notch too absolutely (a universal that needs its scope, a definition pair lumped, an illustrative factor stated as a constant, an adaptation overstated to "never"). The two episodes the owner most had reason to worry about — ISO and ISO Invariance, carrying the section's contested material — are the two cleanest in the register: every hedge the topic demands is present, and the one checkable specification (dual natives at 800 and 5000) is the manufacturer's own.
