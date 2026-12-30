# Ep26 — Retitle to "What is Additive Blending?", New Beat-1 Opening, and Content Refocus: Scoping + Draft Proposal (Dec 23, 2026)

**Status: PROPOSAL ONLY — no production files modified.** Owner directions (Dec 23, 2026, 17:32 EST and 18:01 EST): (1) retitle Ep26 from "What is Additive and Blend Modes?" to **"What is Additive Blending?"**; (2) the Beat 1 opening sequence — flat triangles demonstrating that light adds — is "plain ugly" and must be replaced by a much flashier animated sequence; (3) a CONTENT REFOCUS, now the proposal's main question, in the owner's words in substance: "I'm not sure talking about blend modes is what we want. I kinda wanted to focus on additive blending. We have an appendix going through all the blend modes one by one and we have Porter-Duff to present alternative blend operators."

**Scope in one line:** §1 itemizes the retitle's knock-ons (records, cards, staging — no narration impact). §2 designs the new opening (visuals only; it replaces exactly one scene in `beat1()`). §3–§5 take up the refocus: diagnosis of the current beat structure, a fully drafted refocused episode, and the honest costs — including the one real decision the refocus forces (the fate of Multiply / Screen / Overlay / Soft Light / Hard Light, §3.3). The retitle and the opening can be approved without the refocus; the refocus cannot be approved without deciding §3.3.

**Reference numbers used throughout:** current episode — narration 828 words (Beat 1: 247 · Beat 2: 196 · Beat 3: 187 · Beat 4: 198), plain total 347.17 s, current staged final **364.23 s** (landscape with intro/outro), fitted narration pace 143.1 words/min. Ep26 hue (golden angle, unchanged by everything in this proposal): ((26−1) × 137.508) mod 360 = **197.7°**.

---

## 1. The retitle — "What is Additive and Blend Modes?" → "What is Additive Blending?"

### 1.1 What changes at approval (records pass, immediate)

| # | File / record | Change |
|---|---|---|
| 1 | `files/build-tools/sections.json` — `/sections/3/episodes/4/title` | Title becomes "What is Additive Blending?". This is the single source of truth; cards and the dashboard derive from it. |
| 2 | `files/build-tools/sections.json` — Blend Modes section note (`/sections/18/note`) | The note frames Ep26 as "the survey episode Ep26 (Additive and Blend Modes: Plus / Linear Dodge, Multiply, Screen, Overlay, Soft Light, Hard Light; …)". Retitle-only wording: "(What is Additive Blending?: Plus / Linear Dodge, Multiply, Screen, Overlay, Soft Light, Hard Light; …)". If the refocus (§3) is also approved, this note needs the fuller rewrite drafted in §5.2. |
| 3 | `files/series-episode-map.md` | Three spots: the §4.5 entry line ("**26 · 4.5 — What is Additive and Blend Modes?** (`additive-blend-modes`)"), the Alpha-section parenthetical at line ~190 ("Ep26 (Additive and Blend Modes: Plus / Linear Dodge, Multiply, …)"), and the Blend Modes atlas header at line ~403 (mirrors the sections.json note — same wording rule as #2). |
| 4 | `files/Context.md` | The Dec 23, 2026 BLEND MODES ATLAS PASS paragraph names "the survey episode Ep26 (What is Additive and Blend Modes?: Plus / Linear Dodge, Multiply, Screen, Overlay, Soft Lig…" — title updated (and, under the refocus, the coverage list per §5.2). This is the only "Additive" hit in Context.md. |
| 5 | `files/publishing/toc-post-sections-draft-2026-12-20.md` line 173 | "Episode 26 — What is Additive and Blend Modes? — coming soon" → new title. **The live Facebook TOC post is NOT touched by this pass** — the publishing chat re-mirrors it later, per the standing precedent of the Dec 23 atlas/A2C passes. |
| 6 | `files/publishing/release-calendar.md` line 23 | The Alpha Compositing row lists all six episode titles; Ep26's becomes "What is Additive Blending?". Dates/positions unchanged (calendar is position-keyed). |
| 7 | `files/publishing/mega-build-ready-list-2026-12-21.md` line 74 | Title column for slug `additive-blend-modes` updated; readiness state unchanged. |
| 8 | `files/doc-review/wikipedia-mapping-2026-12-20.md` line 22 | Ep26 row's title cell updated (this file is a living mapping that past renumber passes have maintained; the governing-article cells — "Blend modes" / "Alpha compositing" — do not change on a retitle alone; under the refocus the row's primary article arguably becomes "Alpha compositing" — flagged, owner's call, one-cell change either way). |
| 9 | Episode folder headers (cosmetic, no functional effect) | `script.md` H1 and header paragraph, `manifest.md` title line, `source.md` header, and the docstrings in `panels.py`, `make_clips.py`, `build_umbrella.py` all carry the old title (and the stale "Episode 62" numbering from the draft era). Production updates them in the same pass for consistency; nothing reads them at build time. |

### 1.2 What changes at rebuild (production pass)

| # | Item | Change |
|---|---|---|
| 10 | Intro/outro cards — `intro-card.mp4`, `intro-card-portrait.mp4`, `outro-card-landscape.mp4`, `outro-card-portrait.mp4` in the episode folder | Regenerated by `build-tools/make_intro_cards.py` / `make_outro_cards.py`, which read the title from sections.json. **Verified from the rendered frame itself** (the owner's standing rule): landscape card reads **"Episode 26"** and **"What is Additive Blending?"** in exact Title Case; accent hue for Ep26 = 197.7° golden-angle rotation (the Dec 22 staging verification sampled the accent rule at ~220.7°, blue, on the current card); portrait card carries the new title only, no number. Cards do not ride the sync cron — pushed to the Mac byte-verified, serial. |
| 11 | Dashboard | `gen_dashboard.py` derives from sections.json; the sync cron's next dashboard regeneration picks the new title up automatically. No manual edit. |
| 12 | Staging package `files/publishing/staging/alpha-section/ep26-additive-blend-modes/` | `notes.md` header and verification lines updated; `thumbnail.png` re-extracted from the new final's intro card (6.5 s frame, as now); `description.txt` — its body does not carry the episode title (it opens "Episode 26 of Color, Hues, And Other Sorcery…"), so only the YouTube title metadata changes (see #13). `STAGED.md` lines 10 and 26 updated at replacement. |
| 13 | YouTube (replacement flow, publishing chat executes) | The replacement upload for the current staged upload **https://youtu.be/HqDz4ieby4U** carries the title **"What is Additive Blending?"**; the old upload is deleted; the Alpha playlist order is re-verified; Ep25's Next and Ep27's Previous are re-pointed. Ep27's staged `description.txt` (line 9) names Ep26 by title — "Previous episode: Episode 26 — What is Additive and Blend Modes? — [pending staging upload]" — and is updated to the new title + new URL in that same flow. Ep25's staged description has no Next line yet; the publishing chat writes it with the new title when it wires the chain. Nothing public at any point. |

### 1.3 What does NOT change

- **Slug / folder:** `additive-blend-modes` — folders never rename (sections.json's own rule).
- **Episode number:** 26. **Hue:** 197.7°. **Section, position, calendar dates:** unchanged.
- **Narration (retitle alone):** no re-record. No subtitle track contains the episode title (subtitles carry narration only — verified against the script); `chapters.md` carries beat titles, not the episode title; the episode's YouTube tags already include "additive blending".
- **Publishing checklist:** there is **no Ep26 instance yet** in `files/publishing/publishing-checklist.md` (the only "Ep26" hit in that file is a historical DCI-P3 note citing QLED under pre-renumber numbering). When the Ep26 checklist instance is written at publish time it will use the new title; nothing to edit now.
- **Dated historical records — deliberately NOT rewritten:** the owner-approved draft of record `doc-review/ep62-blend-modes-script-draft-2026-12-20.md`, the Dec 20, 2026 planning records (`alpha-compositing-section-plan-2026-12-20.md`, `alpha-compositing-mapping-2026-12-20.md`), the Ep22 restructure proposal's passing mention, `episodes/porter-duff/manifest.md`'s Dec 23, 2026 note ("Additive and Blend Modes stay separate episodes, but Plus is…"), and sections.json's own dated note history. They describe what was true when written, per the precedent of every previous renumber/title pass.

### 1.4 Spoken cross-references — grep results (all `episodes/*/script.md`, plus records)

- **No episode speaks Ep26's title.** Across every episode's `script.md`, the string "Additive" appears only in Ep26's own script header (a document heading, not narration). The retitle therefore falsifies **zero** spoken lines.
- **Ep24, Beat 4** names the *topic*, not the title: *"It is the family's odd one out — and it comes back two episodes from now, opening the blend modes, where adding light is the whole subject."* Under the retitle alone this stays accurate. Under the refocus it does not — see §5.1 (flagged, owner's call, not changed here).
- **Ep27, Beat 4** — *"Composite there — over, in, atop, xor, plus, the Porter-Duff family and every blend mode — …"* — generic, unaffected by either decision.
- **Ep26's own Beat 4** (current text) — *"Porter-Duff decides how coverages combine. Blend modes decide what color the combination carries."* — not a title reference; it is the distinction framing, and its fate is a refocus question (§3.4).

---

## 2. The new Beat 1 opening — replacing the triangles

### 2.1 What is being replaced, exactly

In `make_clips.py beat1()`, the scene from anchor **A[5]** (fitted 29.48 s) onward draws the "two lamps" as flat PIL polygons: two gold triangles for lamp heads and two larger translucent triangles (`fill=mix(BG, (120, 100, 40), 0.55·u)`) as light cones above a flat grey rectangle "wall" (y 520–545). Three honest defects, beyond being plain: **(i)** the cones are flat `mix()` fills — alpha-style blending toward a fixed color, **not addition**; the one scene in the series whose subject is addition does not add. **(ii)** The cones never overlap (they span x 130–470 and x 690–1030), so the wall never receives both anywhere — the narration's claim is nowhere visible. **(iii)** The "wall" is an unlit grey bar; nothing in the scene can brighten, saturate, or blow out.

Everything else in `beat1()` **survives unchanged**: the flame-plate scene under the opening sentences (t < A[5], frame-verified Dec 23, 2026), the "Plus — the member that never divided anything" header (A[2]), the "Add the two pixels" band (A[3]), the Linear Dodge chip (word onset of "linear" in sentence 8, measured 53.54 s), the 8-bit/float panels (A[10]), and the Fire/Sparks/Lightning/Bloom chips (A[12]).

### 2.2 The design — two real light fields, added

**Scene:** a dark interior wall — cinematic register, photographic, no people, no readable text (a new plate generated at production in the Ep1 register, or the dark end of the episode's existing plate family; the plate is only the ambient backdrop). On it, **two lamp pools of light in different tints** — Lamp A warm amber, Lamp B cool blue-white — so the addition is readable per channel and the crossing visibly whitens as the channels sum.

**The computation (the honesty contract):** each lamp is a **float32 light field**, not a picture: `field = intensity × cone falloff`, where the falloff is a smooth angular cone profile × distance falloff, computed per pixel from the lamp's position. Every frame is

```
frame = display( clip01( ambient_linear + A(t)·fieldA + B(t)·fieldB ) )
```

— a real per-pixel sum of the two float arrays over the ambient plate, clipped only at display, exactly the operation the episode teaches. The current code's polygon cones and `mix()` fills are **deleted in full**; nothing is painted in. Readout chips are **sampled from the arrays** at a marked pixel (a small ring marker at the crossing point), per the series' sampled-readout discipline — the numbers on screen are the numbers in the buffer.

**Sentence-by-sentence map** (Beat 1 fitted anchors, current take; narration verbatim — §2.3):

- **S6 (idx 5, 29.48 s)** — *"In a linear pipeline a pixel's value is light, and light — as this series established back in the color model episode — simply adds."* Header "Light simply adds" (kept). The flame plate crossfades to the dark wall. **Lamp A is already on**: one warm pool on the wall. A compact readout chip beside the marker: **"Lamp A alone: 0.62"** — the sampled float value at the marked pixel.
- **S7 (idx 6, 39.52 s)** — *"Two lamps aimed at one wall do not take turns; the wall receives both."* Lamp B fades up over ~2.5 s from the other side. Where the pools cross, the sum climbs past either lamp alone and **blooms to white at the core**, the white region growing through a soft halo as B's intensity ramps — saturation arriving the way real overexposure arrives, through a gradient, not as a hard-edged blob. The caption "Two lamps, one wall — the wall receives both" lands as now (A[6]). The readout updates live from the arrays: **"Lamp B alone: 0.58"** → **"Where they cross: 0.62 + 0.58 = 1.20"**.
- **S8 (idx 7, 45.02 s)** — *"Plus is the compositing operator that tells the truth about light, and in image editors it survives under a plainer name: linear dodge, which is just the two layers summed."* The two-lamp scene holds; the existing **Linear Dodge chip** lands on the spoken word "linear" (53.54 s), unchanged, now over a photographic scene that is visibly doing what the chip names.
- **S9–S10 (idx 8–9, 57.67 / 60.28 s)** — *"Its character follows from the arithmetic." / "Adding black changes nothing — black is no light at all."* Scene holds (as the triangles scene did); no new element. (Under the refocus these sentences are unchanged; see §4.)
- **S11 (idx 10, 64.44 s)** — the existing 8-bit/float panels replace the scene, unchanged: *"Adding anything bright enough clips to white and stays there…"* The audience has just **watched** a sum cross 1.20 and clip at the crossing — the panels now name what the opening already showed. The float panel's "Sums pile past 1.0 — intact" is the same 1.20, kept.
- **S13 (idx 12, 86.80 s)** — Fire / Sparks / Lightning / Bloom chips over the closing passage, unchanged.

**Why the blow-out reads as physics, not as a rendering error:** the displayed core *does* clip to white — it is supposed to. Three things keep it honest on screen: (i) the float readout (1.20) is visible at the same moment, so the white is explained by a number the viewer can audit; (ii) the white arrives through each lamp's soft falloff, so the crossing shows a graded halo → core, the signature of real summed light, not a mask edge; (iii) the very next scene (the A[10] panels) names the phenomenon — 8-bit clips, float keeps headroom — so the episode itself closes the loop within the same beat.

**Portrait:** the scene is built from full-frame float fields, so the portrait derivation (band over blurred pad, the series recipe) carries it unchanged; the readout chips sit inside the landscape safe area the current chips already use. Production verifies portrait legibility the Dec 23 way.

### 2.3 Narration impact of the opening (retitle + opening only)

**Every Beat 1 sentence survives verbatim.** No sentence describes the triangles (the narration says "Two lamps aimed at one wall" — the new scene shows exactly that, literally, where the old one drew it abstractly). No re-record, no timings change, no subtitle change for the opening or the retitle. The only Beat 1 narration change anywhere in this proposal is the refocus's successor sentence in §4.1, which is a separate decision.

---

## 3. The refocus — diagnosis

### 3.1 The current episode, beat by beat

| Beat | Title | Words | What it is |
|---|---|---|---|
| 1 | "Plus: The Operator That Adds Light" | 247 | **The additive spine.** Plus defined ("Plus adds the two pixels together — color to color — and the result is brighter than either"), light adds ("Two lamps aimed at one wall do not take turns; the wall receives both"), linear dodge, black as neutral, 8-bit clip vs float headroom, and the close: "That is why additive blending is the native language of glow: fire, sparks, lightning, and the bloom the H D R episodes kept naming are all plus, applied over and over." |
| 2 | "Multiply and Screen: The Layer Pair" | 196 | **Catalogue.** Full treatments of Multiply and Screen: neutral elements, floors/ceilings, commutativity of the pair, the absorbers-vs-lights reading. |
| 3 | "The Contrast Family" | 187 | **Catalogue.** Full treatments of Overlay, Hard Light, Soft Light — including the Soft Light no-single-formula passage. |
| 4 | "Modes Still End in Over" | 198 | **Meta + bridge.** "A blend mode, by itself, computes only a color… What puts that color into the picture is still alpha"; the Porter-Duff/blend-modes division restated; and the encoded-space warning that bridges to Ep27: "The formulas are defined on values from zero to one — the encoded values of an eight-bit editor… Multiply two encoded values and the answer is easy to compute and quietly wrong as physics… What that costs — and what the linear alternative looks like when alpha is doing the weighting — is the last episode of this section." |

**The count:** the catalogue (Beats 2–3) is **383 of 828 words — 46% of the episode** — and Beat 4's frame is about blend modes as a class. The owner's instinct is borne out by the structure: the episode named for additive blending spends nearly half its length as a blend-mode survey, and the survey is now triply redundant — Porter-Duff (Ep24) presents the alternative operators, and the Blend Modes atlas (Ep127–146) exists to take modes one at a time.

### 3.2 What the refocus makes room for

The additive topics the current episode touches but cannot develop — each is one sentence today — become the new Beats 2–3 (§4): addition as the physics of light superposition; **commutativity** (order stops mattering — the anti-painter's-algorithm, and a deliberate callback to Ep23); saturation and blow-out to white with HDR accumulation; where addition runs the world (glow, fire, particles, light shafts, exposure stacking); plus in premultiplied form (the tie to Ep25); and additive vs over's occlusion (over spends the background; plus never hides anything).

### 3.3 The catalogue's fate — options with honest costs

Cutting Beats 2–3 as full treatments is recommended. But the cut has a consequence that must be decided with it, because of how the atlas was set up on Dec 23, 2026: **the atlas's 20 entries deliberately exclude Multiply, Screen, Overlay, Soft Light and Hard Light — because Ep26 treated them.** If Ep26 stops treating them and nothing else changes, the five most-used blend modes in every editor would be covered **nowhere** in the series. Three ways to handle it:

- **Option 1 (RECOMMENDED): full cut + compressed coda + atlas append.** Beats 2–3 are cut as treatments; the new Beat 4 (§4.4) names the five modes in one breath and points to the atlas. Companion decision: **append five entries to the Blend Modes atlas** — Multiply, Screen, Overlay, Soft Light, Hard Light (Ep147–151) — in a setup-only pass exactly like the Dec 23, 2026 atlas passes (stubs + entry template + records + calendar slots; no drafting commissioned). Series total 146 → 151; the atlas note is rewritten per §5.2. *Costs:* one more setup pass; the atlas grows past its Dec 23 shape; the five modes' full treatments move from "recorded" to "atlas stubs, drafting not commissioned" — i.e., their in-depth coverage becomes future work, not existing work.
- **Option 2: full cut + coda, no atlas append.** Cheapest. *Cost, stated plainly:* a real hole — Multiply and Screen are the two modes every viewer has used, and the series would treat Dissolve and Pin Light (atlas) but never them. The atlas note would have to stop claiming they are treated anywhere (§5.2, variant B).
- **Option 3: keep Screen as the foil.** One compressed contrast beat survives — Screen as the editor's almost-addition: it lightens like plus but saturates softly and lives on encoded values, the pre-float substitute for adding light. *Costs:* +~120 words (total ≈ 774 — back near the current episode's length, defeating the length benefit); Multiply/Overlay/Soft Light/Hard Light still gapped (Option 2's hole, smaller); and the episode's spine gets a permanent asterisk — it is "purely additive" except for one catalogue beat. Not recommended.

**The §4 draft below implements Option 1** (with the coda written so it stays true under Option 2 as well — it points to "an atlas at the end" generically; under Option 2 the five named modes would not be in that atlas, so Option 2 also requires trimming the coda's mode list to modes the atlas actually carries — flagged here so the choice is made with open eyes).

---

## 4. The refocused episode — "What is Additive Blending?" (draft)

Structure: Beat 1 survives with **one sentence replaced**; Beats 2 and 3 are **newly written**; Beat 4 is a **new compressed coda** that recycles the current Beat 4's encoded-space warning and its Ep27 bridge. All new text is drafted exactly below, in series voice with spoken number forms. New claims (superposition as the physicist's term; star-trail exposure stacking; premultiplied plus) require Draft-facts anchoring in `source.md` before any recording, per the standing claim-audit rule — production scope, noted in §6.

### 4.1 Beat 1 — "Plus: The Operator That Adds Light" — SURVIVES, one sentence replaced

Sentences 1 and 3–13 stand verbatim. Sentence 2 — the second half of the Dec 23, 2026 distinction opening — cannot stand: *"Blend modes answer a different question: when two colors meet in that pixel, what color do they make?"* frames the episode as a blend-modes episode. **Successor (draft, 19 words vs the original's 18):**

> "This episode is about what happens when two colors meet in that pixel and the answer is a sum."

Sentence 1 stands in front of it unchanged — *"Porter-Duff decided where a layer's paint survives — which parts of the pixel it covers."* — and sentence 3 follows exactly as now: *"Porter-Duff's family had one member that never divided anything: plus."* The opening keeps its Porter-Duff contrast (Ep24's thread) and drops only the blend-modes framing. (Alternative successor, if the owner prefers the light framing up front: *"This episode is about the one member of that family that treats a pixel as what it is in a linear pipeline: light."* — it costs sentence 3 a small echo, "never divided" / "treats a pixel as light" being two different claims, so it reads cleanly; the primary draft is recommended because it preserves the original line's question shape.) Beat 1 total: **248 words** (was 247). The new §2 opening visuals carry this beat unchanged in structure — the distinction sentences still play over the bare flame plate, as frame-verified Dec 23, 2026.

### 4.2 Beat 2 — "Addition Is What Light Does" — NEW (123 words)

> "Addition is not a graphics trick. It is what light does. Where two beams cross, the wall receives the sum of both — photon for photon. Physicists call that superposition. That is why plus owns the property no operator in Porter-Duff's family could offer: it commutes. Swap the two layers and the sum is the sum. There is no front and no back, no order to get right — the painter's algorithm simply has nothing to decide here. Over spends the background: whatever the front layer covers, the back layer loses. Plus spends nothing. Every layer contributes all of its light, and a stack of additions can be built in any order, by any number of passes, and arrive at the same picture."

*Visual sketch (production designs in full):* the §2 beam rig returns — the two lamp fields swap order on screen (B added first, then A) and the finished frame is pixel-identical to Beat 1's; a two-layer stack diagram is built in both orders side by side, both sums landing on the same values; the over contrast is one beat of the Ep24 smoke-over-landscape pair, where swapping visibly changes the result. The commutativity demonstration is a *comparison the viewer can audit*, not an assertion.

### 4.3 Beat 3 — "Where Addition Runs the World" — NEW (140 words)

> "Once you know its name, plus is everywhere light is faked. A game engine's fire is plus: every particle adds its color to whatever is already in the buffer, so a hundred dim sparks build one bright flame, and the background still shows through the sum. Light shafts, engine glow, the halo around a street lamp — addition, accumulated in float, piling past white until tone mapping decides what white means. Photography runs on it too: stack a night's exposures in one buffer and star trails write themselves, frame added to frame, nothing but sums. And in a real pipeline it wears the form the last episode built. A premultiplied pixel is already its own contribution — color scaled by coverage — so plus needs no weighting and no order: front plus back, color and coverage together, exactly as stored."

Continuity notes: "the form the last episode built" = Ep25 (Premultiplied Alpha), immediately before — accurate. "color and coverage together" deliberately echoes Ep24 Beat 4's plus definition ("it adds them — color to color, coverage to coverage"). Beat 1's closing sentence (fire, sparks, lightning, bloom) stays in Beat 1; this beat *develops* that list rather than repeating it — the overlap is the episode's thesis returning as evidence, and production should vary the visuals (particle accumulation counter, exposure-stack strip) so the two passages don't read as duplicates.

### 4.4 Beat 4 — "The Rest of the Shelf" — NEW coda (143 words)

> "Plus is the only member of the shelf that is physics. The rest are conventions — small functions of two numbers, each with its own career: multiply, which can only darken; screen, its brightening mirror; the contrast family that bends the middle of the range. This series gives them room elsewhere: an atlas at the end takes the blend modes one at a time. What this episode keeps is the one that light itself uses. One warning travels with it. Plus is defined on the numbers in the file, and in an eight-bit editor those numbers are encoded — gamma-compressed, not light. Add encoded values and the sum is easy to compute and quietly wrong, wrong in the same direction as every gamma-space blend. What that costs — and what the linear alternative looks like — is the last episode of this section."

What this preserves from the current Beat 4: the encoded-space warning (narrowed from "every formula on the shelf" to plus itself, which is the version this episode is entitled to make) and the Ep27 handoff, nearly verbatim ("…is the last episode of this section"). What it drops: the "modes still end in over" apparatus (the Normal-mode reference description, the coverage/color division restated) — that division now lives only in Beat 1's opening sentence and in Ep24/Ep27, where it is load-bearing. The current Beat 4's closing division line (*"Porter-Duff decides how coverages combine. Blend modes decide what color the combination carries."*) is **cut with the beat**; nothing downstream quotes it (grep-verified across the Alpha scripts).

### 4.5 Length — honest numbers

| | Words | Plain (est.) | Final with intro/outro (est.) |
|---|---|---|---|
| Current episode | 828 | 347.17 s (actual) | **364.23 s (actual)** |
| Refocused (this draft) | **654** (248 + 123 + 140 + 143) | ≈ 274 s | **≈ 291 s** |

Estimates at the episode's own fitted pace (143.1 wpm); finals add the standard ~17 s of cards. **Against the owner's forward length standard:** 654 words sits **inside the ~660-word hard cap but above the ~530-word complex-topic target**. That is the floor of this rework, and it is set by one choice: Beat 1 (248 words) survives essentially verbatim because it is already the additive spine and was re-recorded on Dec 23, 2026 for the distinction opening. Going materially below 654 means cutting into Beat 1 — possible (the linear-dodge passage and the lamps passage could compress by ~40 words), but it spends a third re-record of the series' most-revised beat to buy ~17 seconds. The draft as written is −174 words and ≈ −73 s against the current episode. **Recommendation: accept 654.**

---

## 5. Continuity

### 5.1 Ep24 Beat 4's closing line — flagged, owner's call, NOT changed by this proposal

Current Ep24 text (recorded, staged at https://youtu.be/kPZl-mvYGf4):

> "It is the family's odd one out — and it comes back two episodes from now, opening the blend modes, where adding light is the whole subject."

- **Retitle only:** still accurate — Ep26 still opens the blend modes.
- **Refocus approved:** "opening the blend modes" becomes false — Ep26 no longer opens anything; adding light is not its opening topic, it is its whole subject. **Successor wording (draft, owner's call):** *"It is the family's odd one out — and it comes back two episodes from now as a whole episode of its own, where adding light is the whole subject."*
- **Knock-on the owner should see before deciding:** Ep24 already has an approved, queued rework (the practical operator examples + animated finale, approved Dec 23, 2026, 17:57 EST) whose low cost rests on being **visuals-only — no re-record**. Adopting this successor line converts Ep24 Beat 4 into a whole-beat re-record (new take, timings re-derived, that beat's subtitle tables regenerated in all languages, finale clip re-rendered against new anchors) inside that same production. Bundling the two is efficient — one Ep24 production instead of two — but it changes the approved Ep24 scope, so it needs its own explicit go. If the line is not changed, Ep24's staged cut keeps a sentence the refocus falsified; the proposal's recommendation is to bundle it.

### 5.2 The Blend Modes atlas note — what it must say after the refocus

Current sections.json atlas note (and its series-episode-map.md mirror): modes are in the atlas if "NOT already treated in the survey episode Ep26 (Additive and Blend Modes: Plus / Linear Dodge, Multiply, Screen, Overlay, Soft Light, Hard Light; Normal is the over operator itself, Ep24 Porter-Duff, and gets no atlas entry)".

- **Variant A (refocus + Option 1 atlas append):** the five modes join the atlas, so the exclusion shrinks to Plus alone: *"…NOT already treated elsewhere in the series: Ep26 (What is Additive Blending?) treats Plus / Linear Dodge in depth, and Normal is the over operator itself (Ep24, What is Porter-Duff?) and gets no atlas entry. Multiply, Screen, Overlay, Soft Light and Hard Light — formerly surveyed in Ep26 — are treated here (entries 147–151), after Ep26's Dec 2026 refocus made it a purely additive episode."* (Exact entry numbers set by the append pass.)
- **Variant B (refocus + Option 2, no append):** the note must stop implying coverage: *"…NOT already treated elsewhere in the series: Ep26 (What is Additive Blending?) treats Plus / Linear Dodge in depth; Normal is the over operator itself (Ep24) and gets no atlas entry. Multiply, Screen, Overlay, Soft Light and Hard Light are named in Ep26's closing beat but receive no full treatment anywhere in the series."* — the hole, on the record.
- **Retitle only (no refocus):** only the title inside the existing sentence changes (§1.1, item 2).

Context.md's atlas-pass paragraph and the map's atlas header mirror whichever variant is chosen, in the same records pass.

### 5.3 Everything else checked

- **Ep25 → Ep26:** Ep25's narration never names Ep26 or its subject (grep: no forward reference) — no impact. Ep25's staged description gains its Next line at the replacement flow (§1.2, item 13).
- **Ep27:** Beat 4's "every blend mode" is generic (§1.4); Ep27's own closing handoff is to Color in Software, not to Ep26 — no impact. Its staged description's Previous line is a records update (§1.2, item 13), not a narration issue.
- **Ep22 (restructured, in production):** no Ep26 title or topic reference (grep clean); its closing question feeds Ep23 only.
- **The Dec 23 distinction line's other half:** Beat 1 sentence 1 (Porter-Duff/coverage) is untouched by every variant in this proposal; only sentence 2 gets the §4.1 successor, and only under the refocus.

---

## 6. Production scope once approved

**Retitle + opening only (no refocus):** sections.json + records pass (§1.1, incl. a GitHub push of the changed records, per the standing pattern of the Dec 23 passes); cards regenerated and frame-verified (§1.2, item 10); `beat1()` lamps scene rebuilt per §2 and `clips/beat1.mp4` re-rendered at the **identical duration** (clip 100.10 s; narration, timings, subtitles untouched); François rebuilds `additive-blend-modes` on the Mac (one tee'd command); staging package refreshed (new final, new thumbnail); replacement upload with the new title (old upload HqDz4ieby4U deleted; chains re-pointed). Manifest dated note. **No re-record anywhere.**

**Refocus (adds, on top of the above):**
- **Re-records:** all four beats, whole-beat rule — Beat 1 (one successor sentence; the whole beat re-records per standing rule), Beats 2–4 (new text). Rueful Umbrella via `build-tools/umbrella_record.py`; ASR verification per beat (faster-whisper small); timings.json re-derived for all four beats and its source field updated.
- **Clips:** all four re-rendered — Beat 1 (the §2 opening plus anchor remap for the successor sentence), Beats 2–3 (new visual designs per §4 sketches), Beat 4 (new coda visuals). New durations from the new takes (est. plain ≈ 274 s).
- **Subtitles:** full regeneration — all 9 tracks (EN plain, EN studio +10 s, FR/ES/IT/PT-BR/PT-PT/ZH/PA) and all 7 translated scripts re-translated for Beats 2–4 and the one Beat 1 sentence; `chapters.md` regenerated (new beat titles: "Plus: The Operator That Adds Light" / "Addition Is What Light Does" / "Where Addition Runs the World" / "The Rest of the Shelf").
- **source.md:** catalogue anchors (Multiply/Screen/Overlay/Soft Light/Hard Light treatments) retired to a note; new Draft-facts anchors added for the new claims (superposition; commutativity of addition; star-trail/exposure stacking; premultiplied plus — the last already anchored via Ep24/Ep25's sources) **before** recording, per the standing claim-audit rule.
- **Records:** manifest dated note (retitle + refocus + new durations + verification); ready list annotated after the rebuild; staging package fully refreshed (video, subtitles, chapters in description, thumbnail from the new card).
- **Companion decisions, separately approved:** the §3.3 atlas append (Option 1) as its own setup pass; the §5.1 Ep24 successor line bundled into Ep24's queued production or deferred — either way, an explicit go.

**Net scope, full package (retitle + opening + refocus):** 4 beats re-recorded, 4 clips re-rendered, 9 subtitle tracks + 7 translated scripts regenerated, cards regenerated, one records/GitHub pass, 1 Mac rebuild, 1 staging refresh + 1 unlisted replacement upload — plus, if approved, one atlas setup pass (5 stubs) and one added sentence re-record inside Ep24's already-queued production. Nothing else in the series is touched.
