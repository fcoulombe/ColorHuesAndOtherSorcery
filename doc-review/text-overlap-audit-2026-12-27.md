# Text-Overlap Audit — CHAOS staged episodes (Dec 27, 2026)

Commissioned by François after flagging the same defect four times in two days (Ep30's TRANSDUCE arrow-overlap and LMS collision, Fresnel's garbled subtitles, Refraction's end text, Diffraction's Airy-scene pile-up): "It could be worth reviewing for this kind of common error."

**Defect class audited (only this):** overlapping or garbled on-screen text in any frame —
(a) two in-scene text elements (headers, chips, annotations, labels, bar captions) overlapping or touching illegibly;
(b) in-scene text colliding with the burned subtitle band (bottom ~15% of frame) while a subtitle is up;
(c) two subtitle cues rendered on top of each other.
Mid-transition frames count. NOT counted: normal two-line subtitles, line wrapping, letterboxing, graphic lines/shapes crossing text (logged as observations where notable), design taste.

**Severity:** *illegible* = text unreadable due to superimposition · *touching* = elements overlap/abut, letters collide, content partly readable · *near-miss* = crowded within a few px but fully readable (tallied separately, not counted as defects).

**Method:** each package's landscape master sampled at base frames every 2 s (960 px wide) plus extra frames at bottom-third pixel-diff spike moments (annotation changes; spikes >3× episode median, ±0.7 s, clustered in two groups). Every suspect was re-extracted at native 1280×720 and confirmed individually before logging. ~4,455 frames inspected across 23 episodes. Defect frames are saved under `files/hidden_files/text-overlap-audit-2026-12-27/<episode-folder>/` (paths below are relative to that folder). Per-group working fragments: `findings-light1.md`, `findings-light2.md`, `findings-optics1.md`, `findings-optics2.md`, `findings-cameras1.md`, `findings-cameras2.md` in the same folder.

## Headline result

**138 confirmed defects (38 illegible, 100 touching) + 17 near-misses, across 22 of 23 audited episodes. Only one episode is clean (Ep41 Absorption).**

This is not four isolated accidents — it is one systemic layout behaviour with a few accomplices:

1. **The section-header pill is composited directly over the beat's own title/headline line at beat changes.** Present in nearly every episode, typically first visible at ≈10.7 s (the first beat change) and recurring at every beat. In the Optics episodes the chip sits top-centre and hides the headline's middle words (11 of Optics-1's 27 defects; all 4 of Ep43's defects are this, all illegible).
2. **Subtitle/caption crossfades superimpose the old cue under the new one** — sometimes for the entire following cue (up to ~13 s in Ep56), and in Ep37 the cues pile up three deep for ~23 s.
3. **Corner chips are placed on the header line** and swallow its first or last words for whole scenes (Cameras especially: Ep56 @180 s, @270 s; Ep57 @220 s, @326 s; Ep60 @44 s for ~46 s).
4. **Headline/sub-line pairs are stacked with overlapping glyph bands** (Optics: Ep45, Ep46, Ep47, Ep50, Ep51, Ep52).
5. **Bottom in-scene captions and chip rows sit inside the burned subtitle band** and collide with subtitles (class b) — Ep48 @76 s, Ep49 @130 s/@280 s, Ep50 @70 s/@198 s/@246 s, Ep52 @72 s/@110 s/@146 s/@284 s, Ep57 @160 s, Ep58 @232 s/@244 s, Ep61 @82 s.
6. **Chip titles/sub-lines wider than their chip boxes** — the near-miss population (17), everywhere; occasionally the text also runs off the frame edge (Ep61 @22 s, final letter clipped).

A structural note: the masters are inconsistent about burned subtitles. The Scattering/Absorption/Rainbow and Ep43–47 masters carry **no** burned subtitle cues (subtitles are separate tracks), so classes (b)/(c) cannot occur there; the other masters burn cues in, and that is where the class-(b)/(c) defects live.

## Totals per episode

| Episode | Defects | Illegible | Touching | Near-miss | Frames inspected |
|---|---|---|---|---|---|
| Ep56 exposure | 13 | 5 | 8 | 0 | 282 |
| Ep46 concave-lens | 7 | 6 | 1 | 0 | 202 |
| Ep47 focal-length | 6 | 4 | 2 | 0 | 127 |
| Ep43 optics-lenses | 4 | 4 | 0 | 0 | 187 |
| Ep58 f-number | 9 | 3 | 6 | 0 | 358 |
| Ep44 convex-lens | 5 | 3 | 2 | 0 | 133 |
| Ep45 real-image | 5 | 3 | 2 | 0 | 118 |
| Ep37 interference | 4 | 2 | 2 | 0 | 113 |
| Ep35 total-internal-reflection | 3 | 2 | 1 | 0 | 99 |
| Ep51 aspheric-lens | 11 | 2 | 9 | 2 | 224 |
| Ep61 white-balance | 10 | 1 | 9 | 3 | 236 |
| Ep59 iso | 3 | 1 | 2 | 3 | 212 |
| Ep42 rainbow | 2 | 1 | 1 | 0 | 223 |
| Ep48 angle-of-view | 4 | 1 | 3 | 1 | 149 |
| Ep52 zoom-lens | 14 | 0 | 14 | 1 | 217 |
| Ep49 lens-aberration | 12 | 0 | 12 | 1 | 229 |
| Ep50 lens-coating | 10 | 0 | 10 | 3 | 244 |
| Ep57 shutter-speed | 6 | 0 | 6 | 1 | 266 |
| Ep31 reflection | 3 | 0 | 3 | 0 | 138 |
| Ep60 contrast | 3 | 0 | 3 | 2 | 212 |
| Ep34 dispersion | 2 | 0 | 2 | 0 | 84 |
| Ep40 scattering | 2 | 0 | 2 | 0 | 206 |
| Ep41 absorption | 0 | 0 | 0 | 0 | 196 |
| **Total** | **138** | **38** | **100** | **17** | **≈4,455** |

## Worst five defects

1. **Ep37 interference @ 184.0s — illegible.** Subtitle cues stack on one baseline instead of clearing; three cues deep, pile-up sustained ≈164–187 s (~23 s). Frame: [ep37-interference/defect-0304.png](sandbox://workspace/goals/color-science-book-for-computer-graphics/files/hidden_files/text-overlap-audit-2026-12-27/ep37-interference/defect-0304.png)
2. **Ep61 white-balance @ 40.0s — illegible.** Kelvin ruler name labels overlap into a garbled string ("Noon dayligOvercast sky") and value labels collide ("≈2,7003,200 K", "≈5,600 K6,500 K") for the entire ruler beat, ≈36–92 s (~56 s). Frame: [white-balance/defect-0040.png](sandbox://workspace/goals/color-science-book-for-computer-graphics/files/hidden_files/text-overlap-audit-2026-12-27/white-balance/defect-0040.png)
3. **Ep35 total-internal-reflection @ 40.0s — illegible.** Glass/Water/Diamond chip row sits on top of the header line "Bending away from the normal has a limit"; only the top slivers of the header glyphs remain visible; sustained ≈32–67 s (~35 s). Frame: [ep35-total-internal-reflection/defect-0040.png](sandbox://workspace/goals/color-science-book-for-computer-graphics/files/hidden_files/text-overlap-audit-2026-12-27/ep35-total-internal-reflection/defect-0040.png)
4. **Ep51 aspheric-lens @ 190.0s and @ 200.0s — illegible.** "Ground and polished" and "Molded glass" card captions are each doubled — two caption lines rendered on top of each other, glyph-for-glyph garble; sustained ≈190–218 s (~28 s). Frames: [aspheric-lens/defect-0310.png](sandbox://workspace/goals/color-science-book-for-computer-graphics/files/hidden_files/text-overlap-audit-2026-12-27/aspheric-lens/defect-0310.png), [aspheric-lens/defect-0320.png](sandbox://workspace/goals/color-science-book-for-computer-graphics/files/hidden_files/text-overlap-audit-2026-12-27/aspheric-lens/defect-0320.png)
5. **Ep56 exposure @ 244.0s — illegible.** Two subtitle cues superimposed, the old cue ghosted under the new one for the whole next cue (≈238–251 s, ~13 s). Runner-up in the same episode: @ 190.0s, an annotation line runs under the header into the EV chip, garbling its title, settled ≈184.7–211 s (~26 s). Frames: [exposure/defect-0404.png](sandbox://workspace/goals/color-science-book-for-computer-graphics/files/hidden_files/text-overlap-audit-2026-12-27/exposure/defect-0404.png), [exposure/defect-0310.png](sandbox://workspace/goals/color-science-book-for-computer-graphics/files/hidden_files/text-overlap-audit-2026-12-27/exposure/defect-0310.png)

Also severe: Ep46 concave-lens @ 186.0s (headline × sub-headline fully superimposed/interleaved, ≈180–217 s, illegible) and Ep37 interference @ 166.0s (two cues on one baseline, illegible).

## Skipped — fix in flight (not audited)

- Ep30 light-perception — TRANSDUCE/LMS fix in flight.
- Ep32 fresnel-effect — metal-panel + subtitle fix in flight.
- Ep33 refraction — ladder rework in flight.
- Ep36 diffraction — opening rework in flight (its Airy-scene flag is what prompted this audit).
- Ep38 thin-film-interference — dropped mid-audit: full-episode text sweep in its active rework.
- Ep39 polarization — dropped mid-audit: full-episode text sweep in its active rework.

## Clean bill

- **Ep41 absorption — no defect found at this sampling density** (121 base + 75 spike = 196 frames inspected). This is a statement about the sampling density used (base every 2 s + spike frames), not a guarantee: a sub-second overlap between samples with no bottom-third spike signature could still exist.

Every other audited episode has at least one confirmed defect.

---
## Defect register by episode (worst first)

### Ep46 concave-lens — 7 defects (6 illegible, 1 touching) · 202 frames
- @ 10.7s — header chip "Thin in the Middle" × headline "Thin in the middle, thick at the rim" (chip covers the headline's middle) — illegible — concave-lens/defect-0010.png
- @ 71.7s — header chip "The Point the Light Never Visits" × headline "A focal point no ray ever visits" (only "A focal" readable outside the chip) — illegible — concave-lens/defect-0111.png
- @ 144.0s — header chip "Only Virtual Images" × headline "Only virtual images — upright, smaller" — illegible — concave-lens/defect-0224.png
- @ 186.0s — headline × sub-headline "The convex lens's images flip and invert — this one never changes its story" fully superimposed/interleaved (persistent ≈180–217 s) — illegible — concave-lens/defect-0306.png
- @ 208.7s — bottom captions crossfade superimposed: "A specialist with two great jobs waiting for it" × "The peephole in a door: the whole hallway, upright and miniature" (≈208–217 s) — illegible — concave-lens/defect-0328.png
- @ 217.7s — header chip "Fixing the Eye, and Teaming Up" × headline "The nearsighted eye gathers too strongly" — illegible — concave-lens/defect-0337.png
- @ 170.0s — focal marker label "F" × "Virtual image" axis label, rendered as one string "FVirtual image" (persistent ≈166–217 s) — touching — concave-lens/defect-0250.png

### Ep56 exposure — 13 defects (5 illegible, 8 touching) · 282 frames
- @ 43.3s — two subtitle cues superimposed: "How a photographer buys that amount of light…" under "Start with the shape of the bargain" (42.0–43.3 s) — illegible — exposure/defect-0043.png
- @ 190.0s — annotation line runs under the header into the EV chip, garbling the chip title "Exposure value (EV)" (settled ≈184.7–211 s) — illegible — exposure/defect-0310.png
- @ 244.0s — two subtitle cues superimposed, old cue ghosted for the whole next cue (≈238–251.3 s) — illegible — exposure/defect-0404.png
- @ 290.0s — red annotation line printed on top of the white bottom line, same baseline (settled ≈283.7–295 s) — illegible — exposure/defect-0450.png
- @ 338.0s — two subtitle cues superimposed: "When nothing fits, you cheat…" ghosted under "The HDR episodes earlier in this series begin exactly there" (≈336–341.3 s) — illegible — exposure/defect-0538.png
- @ 11.0s — beat title over header "Exposure — brightness × time" (transition) — touching — exposure/defect-0011.png
- @ 90.7s — beat title "Stops, and the Two Honest Controls" over header — touching — exposure/defect-0131.png
- @ 96.0s — "Stop" chip covers the "+1 stop" annotation above the 16× bar (settled ≈92–99.3 s) — touching — exposure/defect-0136.png
- @ 170.0s — beat title "Exposure Value: One Number for the Light Itself" over header — touching — exposure/defect-0250.png
- @ 180.0s — "Exposure value (EV)" chip covers the header's tail "…fam[ily]" (settled ≈176–183.3 s) — touching — exposure/defect-0300.png
- @ 252.3s — beat title "The Third Control, and Where to Stand in the Range" over the ISO header — touching — exposure/defect-0412.png
- @ 270.0s — "ISO" chip covers the header's tail "…li[ght]" (settled ≈258–295 s) — touching — exposure/defect-0430.png
- @ 320.0s — "Set low — shadows crush to black" / "Set high — highlights blow to white" labels overlap mid-line (settled ≈308–341.3 s) — touching — exposure/defect-0520.png

### Ep43 optics-lenses — 4 defects (4 illegible) · 187 frames
- @ 65.7s — "Candela" header chip × headline "CANDELA (cd) — SI unit of luminous intensity" (chip covers "unit of luminous") — illegible — optics-lenses/defect-0105.png
- @ 99.3s — "Exposure" header chip × headline "EXPOSURE = time × aperture × scene luminance" (chip covers "aperture") — illegible — optics-lenses/defect-0139.png
- @ 155.7s — "Exposure Range" header chip × headline "EXPOSURE RANGE — stops = log₂ (contrast ratio)" — illegible — optics-lenses/defect-0235.png
- @ 184.0s — "White Balance" header chip × headline "WHITE BALANCE — interpreting the light" — illegible — optics-lenses/defect-0304.png

### Ep47 focal-length — 6 defects (4 illegible, 2 touching) · 127 frames
- @ 10.7s — header chip "The Number on the Barrel" × headline "One number, engraved on the barrel" — illegible — focal-length/defect-0010.png
- @ 80.0s — bottom-left captions collide on one line: "The Moon…" × "The Moon at 21 — twice across", garbled, also running into the "Focal length" bar label (persistent ≈74–95 s) — illegible — focal-length/defect-0120.png
- @ 96.7s — header chip "Measured at Infinity" × headline "Measured at infinity" — illegible — focal-length/defect-0136.png
- @ 166.0s — bottom caption × bar caption "400 mm of focal length — in a shorter lens" superimposed on the same baseline (≈164–172 s) — illegible — focal-length/defect-0246.png
- @ 22.0s — bottom caption "That number is the focal length" strikes through the "24 mm" and "200 mm" chips (≈20–29 s) — touching — focal-length/defect-0022.png
- @ 48.0s — headline "The definition" × sub-line stacked with vertical overlap (persistent ≈46–95 s) — touching — focal-length/defect-0048.png

### Ep44 convex-lens — 5 defects (3 illegible, 2 touching) · 133 frames
- @ 10.7s — header chip "The Lentil That Gathers Light" × headline "Shaped like a lentil — plump in the middle" (chip covers all but "Shaped") — illegible — convex-lens/defect-0010.png
- @ 62.0s — bottom captions crossfade superimposed: "Everything in this section starts here…" × "A single piece of shaped glass does it alone" (ghosting ≈62–72 s) — illegible — convex-lens/defect-0102.png
- @ 143.0s — bottom captions superimposed: "How far back the rays agree to cross…" × the three-ray-rules caption (ghost ≈143–157 s) — illegible — convex-lens/defect-0223.png
- @ 42.0s — headline "The convex lens" × "Convex" annotation chip box (persistent ≈40–72 s) — touching — convex-lens/defect-0042.png
- @ 72.0s — header chip "Two Bends, One Crossing" × headline "Two bends, one crossing" — touching — convex-lens/defect-0112.png

### Ep45 real-image — 5 defects (3 illegible, 2 touching) · 118 frames
- @ 10.7s — header chip "Real Images: Light That Actually Arrives" × headline "Real images — the light actually arrives" — illegible — real-image/defect-0010.png
- @ 94.0s — header chip "The Magnifier: An Image That Isn't There" × headline "Closer than the focal point — the answer changes" — illegible — real-image/defect-0134.png
- @ 112.0s — axis labels collide on one line: "Virtual image — upright, larger" × "Object F — inside the focal length" (persistent ≈106–164 s) — illegible — real-image/defect-0152.png
- @ 64.0s — headline × sub-headline "Focusing means sliding the lens…" stacked, letters collide (persistent ≈60–93 s) — touching — real-image/defect-0104.png
- @ 128.0s — headline × yellow sub-line "No screen can catch it — the light never goes there" (persistent ≈124–164 s) — touching — real-image/defect-0208.png

### Ep58 f-number — 9 defects (3 illegible, 6 touching) · 358 frames
- @ 34.0s — two subtitle cues superimposed: "50 mm of focal length behind a 25 mm opening is an f/2 lens" ghosted under "Why report a ratio?…" (settled ≈28–37.7 s) — illegible — f-number/defect-0034.png
- @ 232.0s — subtitle rendered on top of in-scene caption "Stop from f/2 to f/16…", same baseline (settled ≈226–238 s) — illegible — f-number/defect-0352.png
- @ 244.0s — subtitle on top of the same in-scene caption (settled ≈240–247.3 s) — illegible — f-number/defect-0404.png
- @ 11.0s — beat title "A Ratio, Because Brightness Is a Ratio" over header — touching — f-number/defect-0011.png
- @ 64.0s — card captions "Image 1×" and "Image 2× tall, 2× wide…" struck through by their own image-rectangle outlines (both lens cards, ≈38–91 s) — touching — f-number/defect-0104.png
- @ 91.8s — beat title "The Ladder of Square Roots of Two" over header — touching — f-number/defect-0132.png
- @ 169.8s — beat title "Depth of Field: What the Aperture Does…" over header — touching — f-number/defect-0250.png
- @ 249.0s — beat title "Two Walls, and the Tax the Glass Collects" over header — touching — f-number/defect-0409.png
- @ 344.0s — yellow subtitle "The pupil is the original aperture" over header "Your own eye runs the same system" — touching — f-number/defect-0544.png

### Ep37 interference — 4 defects (2 illegible, 2 touching) · 113 frames
- @ 166.0s — two subtitle cues on one baseline: "At the thinnest point every color cancels at once…" under "Green reinforces here, magenta there…" — illegible — ep37-interference/defect-0246.png
- @ 184.0s — subtitle cues keep stacking instead of clearing; three cues deep, pile-up sustained ≈164–187 s — illegible — ep37-interference/defect-0304.png
- @ 10.7s — section header pill "When Waves Add, and When They Erase" over beat line "When waves meet, they add" (mid-transition) — touching — ep37-interference/defect-0010.png
- @ 104.0s — section header pill "Thin Films: Color from a Layer of Almost Nothing" over beat line "A film a few hundred nanometres thick" — touching — ep37-interference/defect-0144.png

### Ep35 total-internal-reflection — 3 defects (2 illegible, 1 touching) · 99 frames
- @ 40.0s — Glass/Water/Diamond chip row sits on the header line; only the top slivers of the header glyphs remain visible (sustained ≈32–67 s) — illegible — ep35-total-internal-reflection/defect-0040.png
- @ 66.0s — two subtitle lines crossfaded onto the same baseline: "No silvered mirror is this good…" under "Engineers build on it everywhere" — illegible — ep35-total-internal-reflection/defect-0106.png
- @ 10.7s — section header pill "Total Internal Reflection: The Bend That Gives Up" over beat line "Bending away from the normal has a limit" — touching — ep35-total-internal-reflection/defect-0010.png

### Ep51 aspheric-lens — 11 defects (2 illegible, 9 touching) + 2 near-misses · 224 frames
- @ 190.0s — "Ground and polished" card caption doubled, two lines superimposed, garbled (sustained ≈190–218 s) — illegible — aspheric-lens/defect-0310.png
- @ 200.0s — "Molded glass" card caption likewise doubled (sustained ≈200–218 s) — illegible — aspheric-lens/defect-0320.png
- @ 10.7s — header pill over beat title line — touching — aspheric-lens/defect-0010.png
- @ 30.0s — grey sub-line tucked under header, overlapping its descender band (≈28–37 s) — touching — aspheric-lens/defect-0030.png
- @ 38.0s — white sub-line under the same header (≈38–64 s) — touching — aspheric-lens/defect-0038.png
- @ 82.0s — header pill over beat title line — touching — aspheric-lens/defect-0122.png
- @ 122.0s — chip title straddles its box and collides with the "Curvature…" caption, whose start the chip covers (≈120–149 s) — touching — aspheric-lens/defect-0202.png
- @ 146.0s — blue line "The asphere: a formula…" rendered over the "Spherical arc" label, garbling it (≈144–149 s) — touching — aspheric-lens/defect-0226.png
- @ 150.0s — header pill over beat title line — touching — aspheric-lens/defect-0230.png
- @ 222.0s — header pill over beat title line — touching — aspheric-lens/defect-0342.png
- @ 278.0s — yellow line superimposed over the "Flagship camera lenses" chip title, interleaved (≈276–286 s) — touching — aspheric-lens/defect-0438.png
- Near-misses: @ 174.0s card caption wider than its card (aspheric-lens/defect-0254.png); @ 262.0s "Flagship camera lenses" chip sub-line wider than box, reaching the frame edge (aspheric-lens/defect-0422.png)

### Ep61 white-balance — 10 defects (1 illegible, 9 touching) + 3 near-misses · 236 frames
- @ 40.0s — kelvin ruler name labels overlap into one garbled string ("Noon dayligOvercast sky" etc.), throughout the ruler beat ≈36–92 s — illegible — white-balance/defect-0040.png
- @ 40.0s — kelvin ruler value labels overlap ("≈2,7003,200 K", "≈5,600 K6,500 K"), same beat — touching — white-balance/defect-0040.png
- @ 10.7s — header pill over in-scene line "Heat it, and it glows" — touching — white-balance/defect-0010.png
- @ 22.0s — "Black body" chip sub-line wider than the frame; runs off the right edge, final letter clipped ("…temperature alon") — touching — white-balance/defect-0022.png
- @ 82.0s — burned subtitle strikes through in-scene sub-lines "Cold on the ruler" / "The hottest of all" — touching — white-balance/defect-0122.png
- @ 92.0s — header pill over "Why does the white page still look white?" — touching — white-balance/defect-0132.png
- @ 172.7s — header pill over "Three volume knobs" — touching — white-balance/defect-0252.png
- @ 262.0s — header pill over "Film: the decision lived in the material" — touching — white-balance/defect-0422.png
- @ 288.0s — "Raw" chip covers the ending of the header "Digital moved the decision — the file decides where" (≈286–314 s) — touching — white-balance/defect-0448.png
- @ 328.0s — two in-scene caption lines cross-faded on top of each other at the bottom of frame — touching — white-balance/defect-0528.png
- Near-misses: @ 120.0s "Chromatic adaptation" chip inside the subtitle band, both texts readable (white-balance/defect-0200.png); @ 210.0s "Gray world" chip sub-line overflow, flush at frame edge (white-balance/defect-0330.png); @ 288.0s Raw card line spans card edge-to-edge (white-balance/defect-0448.png)

### Ep59 iso — 3 defects (1 illegible, 2 touching) + 3 near-misses · 212 frames
- @ 76.0s — two subtitle cues on top of each other in the bottom band (visible ≈75.3–82.0 s) — illegible — iso/defect-0116.png
- @ 10.7s — header pill "On Film, the Number Was True" over in-scene sentence "On film, the number was simply true" — touching — iso/defect-0010.png
- @ 160.0s — header pill "The Noise Was Never the ISO's Fault" over "Scarce light means few photons" — touching — iso/defect-0240.png
- Near-misses: @ 54.0s and @ 210.0s chip sub-lines wider than their chip boxes (iso/defect-0054.png, iso/defect-0330.png); @ 270.0s in-scene line a few px above the subtitle, both readable (iso/defect-0430.png)

### Ep42 rainbow — 2 defects (1 illegible, 1 touching) · 223 frames
- @ 248.0s — bottom-left chip crossfade: "Two Reflections" × "Colors Reversed" superimposed in the same chip, glyphs unreadable mid-transition — illegible — rainbow/defect-0408.png
- @ 84.0s — bottom-left chip crossfade: "Refraction" × "Reflection" on top of each other in the same chip — touching — rainbow/defect-0124.png

### Ep48 angle-of-view — 4 defects (1 illegible, 3 touching) + 1 near-miss · 149 frames
- @ 76.0s — bottom chip row (Wide-angle/Normal/Telephoto) sits on the burned subtitle; only glyph fragments visible between chips (sustained ≈70–88 s) — illegible — angle-of-view/defect-0116.png
- @ 10.7s — header pill over beat title line — touching — angle-of-view/defect-0010.png
- @ 88.7s — header pill over beat title line — touching — angle-of-view/defect-0128.png
- @ 154.0s — yellow sub-line tucked under header, glyphs interleaving (sustained ≈153–179 s) — touching — angle-of-view/defect-0234.png
- Near-miss: @ 130.0s chip title "Advertised as 24 mm" wider than its chip box (angle-of-view/defect-0210.png)


### Ep52 zoom-lens — 14 defects (14 touching) + 1 near-miss · 217 frames
- @ 10.7s — header pill over beat title line — touching — zoom-lens/defect-0010.png
- @ 52.0s — sub-line tucked under header, overlapping its descender band (≈50–59 s) — touching — zoom-lens/defect-0052.png
- @ 62.0s — "Ten, fifteen, twenty elements" chip overlaps header and covers the sub-line's start (≈60–79 s) — touching — zoom-lens/defect-0102.png
- @ 72.0s — burned subtitle strikes through the "24 mm" chip (class b; ≈70–79 s) — touching — zoom-lens/defect-0112.png
- @ 80.7s — header pill over beat title line — touching — zoom-lens/defect-0120.png
- @ 88.0s — animated labels "Zooming group" / "Compensator" collide as the elements converge (recurs ≈88–107 s) — touching — zoom-lens/defect-0128.png
- @ 102.0s — "Parfocal" chip covers the caption's start (≈100–128 s) — touching — zoom-lens/defect-0142.png
- @ 110.0s — burned subtitle strikes through the Parfocal chip's sub-line (class b; ≈106–128 s) — touching — zoom-lens/defect-0150.png
- @ 146.0s — burned subtitle strikes through the "Varifocal" chip and sub-line (class b; ≈142–153 s) — touching — zoom-lens/defect-0226.png
- @ 154.0s — header pill over beat title line — touching — zoom-lens/defect-0234.png
- @ 186.0s — sub-line "F number = focal length ÷ pupil width" tucked under header (≈182–221 s) — touching — zoom-lens/defect-0306.png
- @ 220.0s — two subtitle cues superimposed at the same position, glyphs interleaved (class c) — touching — zoom-lens/defect-0340.png
- @ 224.0s — header pill over beat title line — touching — zoom-lens/defect-0344.png
- @ 284.0s — burned subtitle strikes through the Shapes/Measure/Errors/Skin/Motions chip row (class b; ≈282–289 s) — touching — zoom-lens/defect-0444.png
- Near-miss: @ 24.0s focal-length chip sub-line wider than its box, recurs ≈20–79 s (zoom-lens/defect-0024.png)

### Ep49 lens-aberration — 12 defects (12 touching) + 1 near-miss · 229 frames
- @ 10.7s — header pill over beat title line — touching — lens-aberration/defect-0010.png
- @ 74.0s — header pill over beat title line — touching — lens-aberration/defect-0114.png
- @ 106.0s — "Longitudinal chromatic aberration" chip covers the tail of the annotation "Focus for the green…" (≈104–113 s) — touching — lens-aberration/defect-0146.png
- @ 120.0s — "Lateral chromatic aberration" chip overlaps header, covering its left descenders (≈116–137 s) — touching — lens-aberration/defect-0200.png
- @ 130.0s — burned subtitle renders over the in-scene label "The frame" (class b) — touching — lens-aberration/defect-0210.png
- @ 133.0s — yellow line "The lateral kind it cannot touch at all" runs behind the "Lateral chromatic aberration" chip; the two yellow texts collide at the chip's edge — touching — lens-aberration/defect-0213.png
- @ 138.0s — header pill over beat title line — touching — lens-aberration/defect-0218.png
- @ 184.0s — card title "Distortion" superimposed over its own annotation "Barrel bows out — pincushion bows in" (≈182–211 s) — touching — lens-aberration/defect-0304.png
- @ 202.0s — yellow sub-line tucked under header, glyphs interleaving (≈200–211 s) — touching — lens-aberration/defect-0322.png
- @ 212.7s — header pill over beat title line — touching — lens-aberration/defect-0332.png
- @ 268.0s — "Apochromat" chip overlaps header; its sub-line collides with the annotation tail "…ve, fierce dispersion" (≈266–285 s) — touching — lens-aberration/defect-0428.png
- @ 280.0s — burned subtitle renders over the label "Crown — positive, gentle dispersion" (class b) — touching — lens-aberration/defect-0440.png
- Near-miss: @ 54.0s chip title "Spherical aberration" wider than its box (lens-aberration/defect-0054.png)

### Ep50 lens-coating — 10 defects (10 touching) + 3 near-misses · 244 frames
- @ 10.7s — header pill over beat title line — touching — lens-coating/defect-0010.png
- @ 34.0s — white sub-line tucked under header, glyphs interleaving (≈34–46 s) — touching — lens-coating/defect-0034.png
- @ 48.0s — white sub-line under the same header, overlapping its descender band (≈48–75 s) — touching — lens-coating/defect-0048.png
- @ 70.0s — burned subtitle renders over the caption "Flare — a wash that lifts the shadows" (class b) — touching — lens-coating/defect-0110.png
- @ 76.7s — header pill over beat title line — touching — lens-coating/defect-0116.png
- @ 140.7s — header pill over beat title line AND sub-line (triple stack) — touching — lens-coating/defect-0220.png
- @ 144.0s — settled sub-line overlapping header, glyphs interleaved (sustained ≈142–181 s) — touching — lens-coating/defect-0224.png
- @ 198.0s — burned subtitle strikes through the Purple/Green/Amber chip row (class b; ≈194–213 s) — touching — lens-coating/defect-0318.png
- @ 216.0s — header pill over beat title line — touching — lens-coating/defect-0336.png
- @ 246.0s — "Eyeglasses"/"Solar cells" chips cover the caption and both ends of the burned subtitle; only its middle third visible (sustained ≈244–285 s) — touching — lens-coating/defect-0406.png
- Near-misses: @ 108.0s "Thin-film interference" chip sub-line wider than box (lens-coating/defect-0148.png); @ 158.0s chip title "A good multicoated surface" wider than box, reaching the frame's right edge (lens-coating/defect-0238.png); @ 176.0s yellow annotation crowded a few px after the "Glass" label (lens-coating/defect-0256.png)

### Ep57 shutter-speed — 6 defects (6 touching) + 1 near-miss · 266 frames
- @ 10.3s — beat title over header (transition) — touching — shutter-speed/defect-0010.png
- @ 160.0s — subtitle rendered on top of the in-scene bottom captions (leaf/electronic shutter; settled ≈139–167.7 s) — touching — shutter-speed/defect-0240.png
- @ 168.3s — beat title "The Frame Is Not an Instant" over header — touching — shutter-speed/defect-0248.png
- @ 220.0s — "Rolling shutter" chip covers the header's tail "…friendlier fa[ce]" (settled ≈209.7–227.7 s) — touching — shutter-speed/defect-0340.png
- @ 252.0s — beat title over header — touching — shutter-speed/defect-0412.png
- @ 326.0s — "Reciprocity failure" chip covers the header's first word (settled ≈316–335.7 s) — touching — shutter-speed/defect-0526.png
- Near-miss: @ 250.0s yellow line a few px under a grey caption (shutter-speed/defect-0410.png)

### Ep31 reflection — 3 defects (3 touching) · 138 frames
- @ 10.7s — section header pill over beat line "Every photograph begins with a bounce" (mid-transition) — touching — ep31-reflection/defect-0010.png
- @ 84.0s — section header over beat line "Diffuse reflection — the untidy bounce" (two lines superimposed during the header transition) — touching — ep31-reflection/defect-0124.png
- @ 150.0s — in-scene yellow caption "The missing share is the object's color" overlaps the burned subtitle in the bottom band (sustained ≈141–166 s) — touching — ep31-reflection/defect-0230.png

### Ep60 contrast — 3 defects (3 touching) + 2 near-misses · 212 frames
- @ 44.0s — "Weber and Michelson" chip permanently covers the first words of the panel header "In the photographer's working sense" (every sampled frame ≈42–88 s) — touching — contrast/defect-0044.png
- @ 167.5s — header pill over in-scene line "The lens takes a cut — of ratio" — touching — contrast/defect-0247.png
- @ 256.7s — header pill over in-scene line "Steepen the middle — the midtones spread apart" — touching — contrast/defect-0416.png
- Near-misses: @ 80.0s subtitle rendered inside the panel on its bottom border, readable (contrast/defect-0120.png); @ 200.0s "Veiling glare" chip sub-line overflow, flush at frame edges (contrast/defect-0320.png)

### Ep34 dispersion — 2 defects (2 touching) · 84 frames
- @ 10.7s — section header pill over beat line "Dispersion — one glass, many indices" — touching — ep34-dispersion/defect-0010.png
- @ 18.7s — "Blue light"/"Red light" chips slide over the outgoing "Crown glass" chip; the covered chip's text fragments garble in the seam — touching — ep34-dispersion/defect-0018.png

### Ep40 scattering — 2 defects (2 touching) · 206 frames
- @ 148.0s — bottom chip "Blue Scattered Several Times More Than Red" and the "Scatter Strength vs Wavelength" panel overlap the line "Why the Sky Is Blue" beneath them, tops of "Why" clipped (sustained ≈137–172 s) — touching — scattering/defect-0248.png
- @ 284.0s — header chip "The Direct Beam, Filtered by Subtraction" overlaps the top of "One Beam, Two Fates — Both of Them Scattering" (sustained ≈283–292 s) — touching — scattering/defect-0444.png

### Ep41 absorption — CLEAN
- No defect found at this sampling density (121 base + 75 spike = 196 frames inspected).

## Observations outside the defect class (not counted)

Logged by the auditors for the parent's judgment; graphic-vs-text or frame-edge cases:
- Ep31 ≈93–122 s: incoming-ray line strikes through the final letter of the "Light arrives" annotation (settled).
- Ep34 ≈28–40 s: yellow index-graph curve passes through the word "Blue" in a graph label.
- Ep37 ≈54–64 s: right-side annotation "A whole number of wavelengths — in phase" runs off the right frame edge for the whole beat (clipped text, no overlap).
- Ep37 ≈128–148 s: diagram's blue V lines cross the "Flips" label; ≈150–186 s the bubble's black spot darkens the middle of "nanometres" in the header line (letters still visible).
- Ep42 ≈142–144 s: a translucent droplet graphic overlaps the "T" of the header "The Forty-Two-Degree Cone" (text legible; overlapping element is a graphic).
- Ep48–52: ray/arc/diagram lines crossing text occur throughout (e.g. Ep49's blue ray strikes "Blue — nearest"; Ep51's blue arc crosses "Aspheric profile — flatter at the rim"; Ep52's Zoom card third caption line sits on the card's bottom border, fully readable).
- Ep58: chip captions wider than their chip boxes occur in all three Cameras-1 episodes without overlapping other text (not counted there; the same behaviour was logged as near-miss by the Cameras-2/Optics-2 auditors — a borderline call between groups, noted for consistency).
- Cleared at native resolution (suspects NOT counted): Ep46 @ 66.0s and @ 278.0s line stacks; Ep58 @ 85.7s stacked lines and the "Focus plane" label pair.

## Method limits (read before acting on the clean bill)

- **Cadence:** base sampling is one frame every 2 s. An overlap that exists only between samples can be missed unless the bottom-third spike pass caught its transition. The spike pass keys on the bottom third only — a short-lived overlap confined to the top of frame, with no bottom-third change, relies on the base cadence alone. Very short transition overlaps (~0.3 s beat-title superimpositions in the Cameras episodes) were caught because they recur at every beat; a one-off sub-second overlap could slip through.
- **Inspection resolution:** frames were scanned on 6-up contact sheets at 960 px wide; suspects were confirmed at native 1280×720, but a small-text collision invisible at sheet scale could have been missed at the scanning stage.
- **Spike clustering:** in two groups (Light-2, Optics-2) raw spike counts ran 79–105 per episode and were clustered (peaks ≤3 s apart merged) to keep the inspection feasible; the frame counts in this register are the frames actually inspected.
- **Counting bases differ slightly between groups:** the Cameras-1 group deduplicated overlapping base/spike frames (906 unique frames); the other groups report sampled counts. The ≈4,455 total is therefore approximate.
- **Severity is a visual judgment** at native resolution; "touching" spans a range from a clipped letter-top to a half-covered line. Sustained durations are read from sampled frames, so their endpoints are approximate (±~2 s).
- **Landscape masters only** (per the brief). The portrait masters were not audited and may carry their own instances, particularly in the subtitle band where the portrait layout differs.
- Three masters in the Light group and five in Optics-1 carry no burned subtitle cues, so classes (b)/(c) are structurally impossible there; their absence from those episodes' registers is not evidence their subtitle *tracks* are clean — only the burned-in rendering was audited.
