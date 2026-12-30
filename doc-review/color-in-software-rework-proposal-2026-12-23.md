# Color in Software — Full Rework: Scoping Proposal (Dec 23, 2026)

**Status: PROPOSAL ONLY — no production files, records, or sections.json modified.** Owner direction (Dec 23, 2026, 18:24–18:28 EST): once the Alpha Compositing rework batch closes, the Color in Software section (currently Ep28–33) gets a full rework. The section is to be "more about explaining the color science of each tool." Three structure points were settled by the owner during scoping and are **not** open decisions in this proposal:

- **OpenColorIO closes the section** — "OCIO to unify all the software section as last episode": the finale that ties the tools together, one configuration carrying the working space and the transforms across every DCC.
- **ACES stays in Color in Software, immediately before the OCIO finale** — ACES the shared framework, OCIO the machinery that carries it. (The alternative — ACES moving to the Color Spaces and Models atlas — was considered and set aside; see §4.)
- **Tool order is the owner's**: Resolve, Unreal, Substance Painter, Blender, Unity.

**Still open (owner's calls, listed in §10):** where ICC Profiles lives, and the intro episode's title.

**Current state (verified from the folders):** the section is Ep28 OpenColorIO, Ep29 ACES, Ep30 DaVinci Resolve, Ep31 Blender, Ep32 Unreal Engine, Ep33 ICC Profiles. All six are fully prepped (script, narration, timings, panels/clips, all subtitle tracks, cards) and sit on the mega-build ready list — but none is built on the Mac, staged, or published. That is what makes this rework cheap to do now and expensive to do later: nothing downstream of a draft has shipped.

---

## 1. Recommended structure

| Slot | Episode | Source |
|---|---|---|
| 28 | **Intro — the working color space** (title: owner's pick, §2) | NEW |
| 29 | What is Color in DaVinci Resolve? | prepped Ep30, moves up |
| 30 | What is Color in Unreal Engine? | prepped Ep32, moves up |
| 31 | What is Color in Substance Painter? | NEW |
| 32 | What is Color in Blender? | prepped Ep31, moves down |
| 33 | What is Color in Unity? | NEW |
| 34 | What is ACES? | prepped Ep29, moves down |
| 35 | What is OpenColorIO? | prepped Ep28, becomes the finale |
| 36 | What are ICC Profiles? — **only if the owner keeps it in the section (§5, option A)** | prepped Ep33 |

The shape is: one idea (every tool has a working space; assets arrive in many spaces; imports are converted into the one space; exports leave uniformly), then five tools examined on those terms, then the framework the film tools share (ACES), then the machinery that carries a single decision about color across all of them at once (OCIO). The tool episodes stop being a tour of interfaces and become five answers to the intro's one question: *what is this tool's working space, how do assets get into it, and where do its defaults bite?*

Section size: **8 episodes** if ICC leaves the section, **9** if it stays — against 6 today. Every variant grows the section by at least two (the intro, Substance Painter, and Unity are three new episodes; ACES and OCIO are repositioned, not added). Numbering costs per variant are in §8.

---

## 2. The intro episode (NEW)

**Job:** state the section's thesis once, so no tool episode has to. Every DCC keeps its own working color space. Assets arrive from everywhere — camera encodings, sRGB textures, scene-linear renders, another studio's files — each with its numbers meaning something different. The tool's color management is the discipline of converting every import into the one working space (and knowing what is *not* color — data, masks, normals — and must never be converted), working there, and rendering out to each deliverable at the end, so everything matches because everything was, underneath, the same numbers.

**Drafting scope (~530 words, complex-topic allowance under the Dec 23, 2026 length standard):** four beats in the series pattern — (1) the problem: five tools, five private ideas of color, one shot that has to match across all of them; (2) the working space: what it is, why it is linear and wide, why the choice is load-bearing and made once; (3) imports: input transforms and roles — color in, data untouched; (4) exports: the rendering happens once, at the end, per screen — and the section's roadmap, naming the five tools and the two bookend ideas (a shared framework, then the unifying machinery) without front-running their substance.

**Title candidates (owner's pick):**
1. **"What is a Working Color Space?"** — pattern-pure, names the concept every later episode reuses. *Recommended.*
2. "What is a Working Space?" — shorter, but the series says "color space" everywhere else; the shorter form invites confusion with geometric workspaces in DCC UIs.
3. "Why Does Every Tool Need a Working Color Space?" — the "Why" form exists in the series (Paint's Yellow vs Green episode), and it states the owner's framing as a question; slightly long for a card.

**Sources:** vendor-neutral concept; vocabulary (roles, color spaces, displays/views, input transforms) governed by the official OpenColorIO documentation — there is no Wikipedia article for OCIO, a known mapping gap — with ACES's published documentation as the worked example of a framework built on the idea. Claim audit before recording, per standing practice.

---

## 3. The OCIO finale — what closing the section does to the prepped Ep28

**The good news first: the prepped episode already argues unification.** Its beat 1 is the owner's thesis stated as history — every program carrying "its own private idea of color," frames looking right in one window and wrong in the next, studio glue that "never traveled" — ending on "one shared piece of machinery… so the conversions would be identical everywhere." Beat 2 is the config carrying exactly what the finale needs it to carry: the spaces in play, the working-space role, data roles, displays and views. Beat 3 is adoption across the industry (Nuke, Maya, Blender, Unreal). Beat 4 is version 2 and the built-in configs. The substance does not change jobs; the framing does.

**What the finale treatment actually requires:**
- **Beat 1 — framing lines re-drafted, beat re-recorded.** Today the beat is a cold open: it introduces a problem the viewer has not yet met. As the finale, the same material should land as a summation — the five tools the viewer just spent five episodes inside each had an answer; this is the one answer they can share. Most of the beat's text survives; its opening and closing lines turn from prospective to retrospective.
- **Beat 3 — one list grows.** The adopter list ("from Nuke and Maya to Blender and Unreal Engine") can now name the section's own tools that embed the library — Blender, Unreal's plug-in, Substance Painter — which converts an external claim into a callback. Line-level change; whole-beat re-record under the no-splice rule.
- **Beat 4 — the close is re-drafted outright.** The current ending is a hard forward pointer: "…its most important cargo deserves an episode of its own. Open Color I O is the plumbing. What flows through it, on most film productions today, is Aces — and Aces is next." ACES is now the *previous* episode. The plumbing/cargo figure inverts cleanly ("What flows through it… is Aces — the framework from the last episode"), and the episode then needs a true section close where the forward pointer used to be. One candidate donor exists: the ICC episode's beat 4 currently holds the section's written farewell ("color in software is never automatic. Somewhere, somebody wrote down what the numbers mean…"). If ICC leaves the section (§5), that passage is orphaned, and its sentiment — not its text — is what the OCIO close should absorb.
- **One honesty point the finale must carry:** unification is available, not universal. Of the section's five tools, Blender and Substance Painter embed OCIO, Unreal reaches it through a plug-in, Unity largely stands outside it with its own settings, and Resolve implements the same architecture privately (RCM, ACES mode, color space transform nodes) without loading OCIO configs. The prepped beat 3's adoption story is all-embracing; the finale version should name the exception — it is the most interesting true thing about the unification claim, and the owner's structure (five unlike tools, then the unifier) sets it up.

**Net for OCIO:** beats 2 survives verbatim; beats 1, 3, 4 re-recorded (1 and 4 with re-drafted passages, 3 for line changes). Roughly **70% of the episode survives**; its clips for beats 2 stand, beats 1/3/4 clips re-render against new anchors. Cards regenerate at the new number regardless (§8).

---

## 4. ACES — settled in the section, before the finale; the atlas move, considered and set aside

ACES sits at slot 34, immediately before OCIO: the shared framework first, then the machinery that carries it — the same plumbing/cargo relationship the two prepped scripts already assert about each other, now in the order the metaphor always implied.

**Atlas move — considered and set aside (short form, per the owner's settlement):** the Color Spaces and Models atlas already holds the ACES *encoding* — ACEScg is entry Ep124, written to the atlas template (coordinates, primaries, linear form, uses, pitfalls). A standalone atlas ACES entry would either duplicate that slot or drift off-template into system territory (input transforms, output transforms, the Academy's governance) that is not a color space at all. ACES the *system* belongs with the software that runs it. No cascade is incurred; Blend Modes numbering (Ep127–151) is untouched by this question.

**What the move costs the prepped Ep29 script:** its substance is already a system treatment — input transforms recovering the scene, ACES2065-1 as the archive encoding, the working spaces (ACEScg, ACEScc, ACEScct), output transforms and ACES 2.0 — and as the section's penultimate episode its job becomes "the framework each tool above implemented a version of." Fallout is confined to beat 4:
- "…its transforms reach most productions inside Open Color I O's built-in configs, **the last episode's plumbing** delivering this episode's cargo" — OCIO is now the *next* episode; the phrase inverts ("the next episode's plumbing"), one phrase, whole-beat re-record.
- The closing handoff — "Next, the grading tool that runs all of this…" — points to Resolve, which is now five episodes *earlier*. It is replaced by a handoff to the machinery: the framework is stated; what carries it into every tool at once is next.
- Beats 1–3 survive verbatim (~90% of the episode). One structural note: Resolve's beat 4 and Unreal's beats 1 and 3 already teach pieces of ACES inline (ACES mode, the filmic mapper, ACEScg as a working-space choice). With ACES arriving at slot 34, those passages become previews rather than recaps. That is the owner's design — tools first, on their own terms; the system named in full afterward — and it works, but the proposal flags one optional trim: Resolve beat 4's ACES passage (§6) can lighten its detail so the ACES episode is not partially spent before it starts.

---

## 5. The ICC question — the one open structural decision

The owner's instinct: "I'm not sure if ICC profile fits here. Seems more like metadata." **The instinct is fair, and the prepped script itself half-agrees with it.** What a profile *is*, in the episode's own telling, is a small file that travels with the work and describes what the numbers mean — a header, a table of contents, tagged data, embedded in a JPEG, a PNG, a PDF. That is metadata in the precise sense: data about the image's data, carried alongside it. What the episode teaches beyond the file — the profile connection space, rendering intents, chromatic adaptation — is the desktop/print world's *answer* to the same question the section asks, arrived at a decade earlier, for finished images between two known devices rather than scene-referred images moving through a pipeline. Whether that answer belongs in a section now defined as "the color science of each DCC" is a genuine judgment call. Three homes, costed:

### Option A — Keep ICC in the section, reframed as profiles-as-metadata
The only seat that works now is **immediately after the intro (slot 29, pushing the tools down one)** — the file-carried agreement, presented first as the oldest form of "somebody wrote down what the numbers mean," before the tools internalize the same idea. (It cannot close the section; OCIO closes it. Seating it between Unity and ACES strands it between two film-pipeline episodes with no transition either way.)
- **Script cost:** beats 1–3 (history, the connection space, intents and the format's anatomy) already *are* the metadata treatment and survive. Beat 4 — "Two Philosophies," a head-to-head with OCIO written as the section's farewell — front-runs the OCIO finale by seven episodes and must be re-drafted: the comparison becomes a forward pointer ("the pipeline world answers differently — this section ends there") and the closing passage moves out. One beat re-drafted and re-recorded; ~75% survives.
- **Section size 9; tail shift +3** (§8, Variant V1).

### Option B — Move ICC to Screens, beside Display Calibration (Ep66)
Pedagogically the strongest alternative seat: calibration is the act that *produces* a profile, and Display Calibration's beat 1 already introduces the ICC profile as its partner concept. Two sub-variants, and the difference between them is one recorded sentence:
- **B-after (ICC immediately after Display Calibration):** Display Calibration's beat-1 line — *"The profile gets its own episode later in the series"* — is **false today** (ICC at Ep33 precedes Ep66) and sits in the owner's rulings pile for exactly that reason. With ICC seated immediately after, the line becomes **true as recorded**: from Ep66's seat, the profile episode *is* later — it is next. No re-record, and a rulings-pile item closes itself. ICC's own beat 4 still needs its close re-drafted (the "this section" farewell and the OCIO comparison, now a 30-episode backward callback, must be re-aimed at the Screens context), so ICC is re-recorded in part under either sub-variant.
- **B-before (ICC immediately before Display Calibration):** the same line becomes false in the opposite direction ("later" → the previous episode) and Display Calibration's beat 1 must be re-recorded to fix it — an extra whole-beat re-record of a *prepped Screens episode* that the rework otherwise never touches. No advantage over B-after. Not recommended.
- **Teaching-order note (both sub-variants):** CMYK (Ep35, Paint) speaks of conversions "run by color management software through I C C profiles" as known machinery. Under option B that use precedes the ICC episode by ~30 episodes. It is a use, not a pointer — the sentence explains itself — but the series would be spending a concept long before it is taught. The same is true in miniature of SDR's profile line (Ep7). Neither blocks the move; both are noted so the owner chooses with eyes open.
- **Section size 8; split tail shift** (§8, Variant V2).

### Option C — Drop ICC from the series
Costed for completeness; **not recommended.** It discards a finished, prepped episode outright; leaves the desktop/print color-management world — the one most viewers have actually lived in — with no episode anywhere; leaves CMYK's and Display Calibration's spoken reliance on profiles permanently untaught (and Ep66's line permanently false, to be fixed by re-record instead); and saves only one episode of tail shift against option B. The owner's doubt was about *fit*, not about worth — and options A and B both answer the fit question without the loss.

**The Ep66 line, summarized:** false as recorded today · true as recorded under B-after · fixable by re-record under A (the line can point back: the profile episode now sits early, so "later in the series" would be re-aimed or cut when Display Calibration is next touched — note Display Calibration is prepped, not produced, so the fix is a beat-1 re-record on the same terms as the section's other re-records) · false and re-recorded under B-before · false and re-recorded under C.

---

## 6. Per-episode assessment — the three prepped tool episodes

All three were drafted to the old ~800-word template and run ~830–850 spoken words each; the Dec 23 length standard applies to *new* drafts. Nothing in this proposal proposes trimming surviving episodes to the new standard — the recorded-fleet principle the owner set for length ("applies to everything forward") is read here as: reworked beats keep their surviving text; only re-drafted passages and new episodes are written to ~450/~530.

### DaVinci Resolve (Ep30 → slot 29) — survives ~80%
Already the closest to the owner's brief: it *is* the color science of the tool. Beat 2 (input / timeline / output — the three-space model) and beat 3 (DaVinci Wide Gamut / Intermediate, and why the container is built larger than any camera) are the thesis in tool form and survive verbatim. Beat 1 survives (its "last creative pass" framing is untouched by the reorder).
- **Beat 4 is the rework:** "the same three menus become **the previous episode's system**" — ACES is no longer previous; it is the section's penultimate episode. The passage re-aims forward ("the framework this section takes up in full near its end") or lightens into a pointer. The closing line — "Next, the same ideas in the tool that costs nothing at all" — points at Blender; **Unreal is next now**, and the line must be re-drafted.
- One beat re-drafted + re-recorded; beat-4 clip re-renders; the rest of the prep (audio, timings, subtitles, panels for beats 1–3) carries over untouched.

### Unreal Engine (Ep32 → slot 30) — survives ~55%
Beats 1 (the day games put on a film curve — UE 4.15 adopting the ACES filmic mapper) and 2 (the renderer works in linear HDR; the tone mapper is a view, not a destination) are pure color-science-of-the-tool and survive verbatim.
- **Beat 3 survives in substance, not in wording:** the working-color-space setting is now the section's *thesis*, stated by the intro two episodes earlier — the beat becomes the thesis's first engine case, which strengthens it. But "the friendlier Aces primaries **from the Aces episode**" cites an episode that now comes *after*; and "the config idea from Open Color I O" cites the finale. Both become forward references and are re-worded as such (the series permits naming what a later episode treats in full; it does not permit citing it as already taught). Whole-beat re-record.
- **Beat 4 is re-drafted:** the OCIO plug-in passage now previews the finale rather than introducing new machinery — it can stay as the plug-in story, re-framed as "the engine can go all the way, and the section ends with what that means." Its closing passage dies in full: "Three tools, three interfaces — a settings page, a view menu, an engine plug-in" was a summary of a three-tool section that no longer exists, and "The last episode of this section leaves the film world entirely, for the older color management…" handed off to ICC, which no longer follows. Substance Painter is next; the new close hands off to a paint tool.
- Two beats re-recorded (one re-drafted); beats 1–2 prep carries over.

### Blender (Ep31 → slot 32) — survives ~65%
Beat 3 (Filmic — teaching the view manners) is the single best "color science of a tool" beat in the current section and survives untouched, as does beat 2's texture/data discipline in substance.
- **Beat 1's framing inverts:** "the library **from three episodes ago** ships inside it" — OCIO is now three episodes *later*, the finale. The beat must either carry a two-sentence inline account of the library (front-running the finale's beat 2, which is the config's anatomy — duplication risk) or defer explicitly ("the library this section ends with"). The deferral is cheaper and honest; the finale then pays it off. "The same architecture the last three episodes built" also re-aims — the intro and two tool episodes have built it by then, which happens to remain true in spirit. Beat re-drafted in its framing lines, re-recorded.
- **Beat 2, one phrase:** "graded in **the previous episode's tool**" — the previous episode is now Substance Painter, not Resolve. Naming Resolve outright fixes it (Resolve is earlier in the section, slot 29). Whole-beat re-record for the phrase, per the no-splice rule.
- **Beat 4 (AgX, and borrowing a studio's config):** the config-borrowing passage now points *forward* to the finale, two episodes later — it converts from a recap into a ramp, and needs only its framing lines re-aimed. Its closing line — "Next, the same machinery at sixty frames per second" — was written for Unreal. Unreal is now *behind* Blender; **Unity is next**, and Unity is also a real-time engine, so the line half-survives: the frame rate fits, "the same machinery" does not (Unity's color pipeline is its own, not the OCIO machinery). Owner's call whether the line is re-drafted or the beat's close is rewritten to hand off honestly.

---

## 7. New episodes — drafting scope

All three are drafted from nothing to the Dec 23, 2026 standard (~450 words standard, ~530 for a complex topic, ~660 hard cap, word count verified before recording), with claim audits anchored in source.md before any narration is recorded, per standing practice.

- **Intro (slot 28)** — §2 above. ~530 words. Sources: OCIO official documentation (vocabulary and config concepts; no Wikipedia article exists), ACES documentation as the worked example.
- **Substance Painter (slot 31)** — "What is Color in Substance Painter?" The color-science angle: a paint tool whose artists author albedo by eye, in display comfort, while the pipeline needs scene-linear truth. Beats in outline: (1) the painter's problem — color picked on a monitor, spent in a renderer; (2) its color management model — Substance 3D Painter's move from fixed sRGB assumptions to OCIO-based color management, what a project config decides; (3) channels are not all color — base color vs roughness/metalness/normal, per-channel space decisions at export, and where the defaults bite (export presets quietly converting, or failing to); (4) its seat in the pipeline — textures painted here are graded and rendered elsewhere, which is why its space decisions are the intro's thesis at the authoring end. Sources: Adobe's Substance 3D documentation governs; Wikipedia coverage is thin and secondary.
- **Unity (slot 33)** — "What is Color in Unity?" The angle: an engine whose most consequential color decision is a single project-wide switch. Beats in outline: (1) the Gamma/Linear project setting — what the toggle actually changes about how lighting math is done and why legacy projects stayed gamma; (2) texture import — the sRGB flag per texture, color vs data, the same discipline as every other tool in the section wearing a checkbox; (3) rendering in linear and the return trip — tonemapping in the render pipelines (URP/HDRP, including their filmic/ACES-style options), output to the display; (4) where its defaults bite — a mis-flagged texture or a gamma project is this section's intro problem in its purest form, one switch wide. Sources: the Unity Manual (color space, linear rendering, texture import, pipeline tonemapping) governs.

Each new episode then runs the full production pipeline the prepped six already completed: draft → claim audit → narration (Rueful Umbrella) → timings → panels/clips (landscape + portrait) → nine subtitle tracks → cards. That is the same per-episode cost the series has paid 100+ times; there is no shortcut version of it, and the schedule should count three full episode productions, not three drafts.

---

## 8. Numbering and records impact, per variant

The calendar is keyed by position: an episode takes the Wednesday slot of its flat position. Every variant below renumbers from Paint (Ep34) onward, so every one of those episodes also moves that many Wednesday slots later. Dates verified: Bilateral Filter currently closes the core at position 112, **Wed Dec 6, 2028**; the last Blend Modes slot is currently Ep151, **Wed Sep 5, 2029**.

| | **V1 — ICC kept (option A)** | **V2 — ICC after Calibration (option B-after)** | **V3 — ICC dropped (option C)** |
|---|---|---|---|
| Section size | 9 (Ep28–36) | 8 (Ep28–35) | 8 (Ep28–35) |
| Series total | 151 → **154** | 151 → **154** | 151 → **153** |
| Core close (Bilateral Filter) | position 115 — **Wed Dec 27, 2028** | position 115 — **Wed Dec 27, 2028** | position 114 — **Wed Dec 20, 2028** |
| Paint → Screens shift | +3 throughout | +2 (Paint 37 … Calibration 68) | +2 throughout |
| ICC's seat | Ep36 | **Ep69**, after Calibration (68) | — |
| Projectors → Convolution shift | +3 | +3 | +2 |
| Color Spaces atlas | 116–129 | 116–129 | 115–128 |
| Blend Modes atlas | 130–154 (last slot **Wed Sep 26, 2029**) | 130–154 (Wed Sep 26, 2029) | 129–153 (last slot **Wed Sep 19, 2029**) |
| Cards regenerated | every episode from Ep34 to the core close (79 episodes) + the section's own nine | same 79 + ICC at its new seat | same 79, minus ICC |
| Produced finals needing a Mac rebuild for their cards | Paint (34), RGBM, OpenEXR, BC6H, CICP, Display Fundamentals, Screens, Projectors, Light and Perception, Optics and Lenses — **10 produced episodes** (their content is untouched; only the number/hue on the card changes) | same 10 | same 10 |
| Staged-unlisted knock-on | RGBM / BC6H / CICP staged uploads already predate the current order and are already slated for re-staging; this renumber folds into that existing pass, no new cost | same | same |

**Records touch list (any variant):** sections.json (section entries + dated note), series-episode-map.md, Context.md (section table + history paragraph), release-calendar.md (position-keyed shift), the TOC record file (the live Facebook post is **not** touched by this pass — the publishing chat re-mirrors at its next pass), the mega-build ready list (§9), the Wikipedia mapping (new rows: intro, Substance Painter, Unity; the ACES and ICC rows updated to their new seats), the dashboard (auto-derived), Mac pushes of the record files byte-verified, and a GitHub push of the changed records — the same shape as the Dec 21–23 passes.

**What is NOT affected:** episodes 1–27 keep their numbers in every variant; the Alpha Compositing rework batch currently in flight is untouched; no folder renames (folders are numberless slugs — Substance Painter, Unity, and the intro are new folders: `substance-painter-color`, `unity-color`, and the intro's slug follows its chosen title, e.g. `working-color-space`).

---

## 9. Ready-list consequences

The six prepped episodes currently sit in ready List A with a combined build command that includes all six slugs. **None of the six should be Mac-built in its current form.** Under every variant: Resolve's beat 4, Unreal's beats 3–4, Blender's beats 1–2 and 4 (framing), ACES's beat 4, OCIO's beats 1, 3 and 4, and ICC's beat 4 (under A and B) are all superseded by re-records this proposal scopes. Building them now would spend a mega-build slot producing finals that the rework immediately replaces — the exact waste the prep-only route was created to avoid.

Recommended handling: annotate the ready list to pull the six slugs out of the build batch and mark the section "in rework — do not build," effective immediately (the batch command in the ready list names all six). The prep itself is **not** discarded: for every surviving beat, the narration, timings, panels, clips and subtitle infrastructure carry into the reworked episode unchanged. What the rework spends is: 3 new episode productions (intro, Substance, Unity), 8–9 partial re-records/re-renders across the six prepped episodes (counted per beat in §§3–6), card regeneration per §8, and the records pass. What it throws away outright is small and specific: the superseded beats' audio and clips, and — only under option C — the ICC episode entire.

---

## 10. Urgent flag — Ep27's closing line (outside this proposal's scope, but time-sensitive)

The Ep27 second rework, approved Dec 23, 2026 and currently being produced, re-records beat 4 with the sharpened closing line: *"…is where the series goes next: Color in Software — the color-managed tools of the trade, **beginning with OpenColorIO**."* Under the settled structure, the section no longer begins with OpenColorIO — it begins with the intro, and OCIO is its finale. If that line is recorded as approved, it will be wrong on arrival. The fix costs nothing if it lands before the re-record (the on-disk script still carries the older line): substitute the intro for the opener — e.g. "…beginning with the working color space" — once the intro's title is chosen. This needs the owner's word to the Ep27 production, not a decision in this proposal; it is flagged here because the rework brief that launched the Ep27 production does not know about it.

---

## 11. Spoken cross-reference fallout — full inventory

Verified by grep across all `episodes/*/script.md` (spoken forms), plus the section's internal handoffs read in full:

**Inside the section (all must be re-aimed by the rework):**
- OCIO beat 4 → "Aces — and Aces is next" (ACES now precedes it; §3).
- ACES beat 4 → "the last episode's plumbing" + "Next, the grading tool…" (§4).
- Resolve beat 4 → "the previous episode's system" (ACES) + "Next, the same ideas in the tool that costs nothing at all" (Blender; Unreal is next) (§6).
- Blender beat 1 → "the library from three episodes ago" (OCIO now follows); beat 2 → "the previous episode's tool" (Resolve; Substance now precedes); beat 4 → "Next, the same machinery at sixty frames per second" (written for Unreal; Unity is next) (§6).
- Unreal beat 3 → "the Aces episode" and "the config idea from Open Color I O" (both now forward references); beat 4 → "Three tools, three interfaces…" summary + the ICC handoff close (§6).
- ICC beat 4 → the section-farewell passage (orphaned under every variant; §5).

**Outside the section:**
- **Ep27 (Linear vs Gamma Blending) closing line** — names OpenColorIO as the section's opener; wrong under the settled structure; §10.
- **Display Calibration (Ep66) beat 1** — "The profile gets its own episode later in the series": false today; true as recorded only under option B-after; §5.
- **CMYK (Ep35)** — ICC profiles used as known machinery, no pointer: a teaching-order note under option B/C only.
- **HDR (Ep15)** — "production formats like Aces store the picture as sixteen-bit half-floats"; "Aces, the Academy's encoding system, was built for exactly this job": factual mentions of the real-world system, no episode pointer. **Safe under every variant.**
- **OpenEXR (Ep50)** — "Aces keeps its production images as half floats in E X R files — the Aces container": factual, no pointer. **Safe.**
- **SDR (Ep7)** — "When an image carries no color profile at all, the web simply assumes s R G B": passing mention. **Safe** (a teaching-order whisper under B/C, nothing more).
- Dolby Vision / H.264 / H.265 "profiles" are codec profiles — a different word sense, no ICC dependence.

---

## 12. Recommendation

Adopt the settled structure as tabled in §1, and decide ICC as **option B-after** — ICC immediately after Display Calibration in Screens. Reasoning, in order of weight:

1. **The owner's doubt about ICC is a fit doubt, and B-after answers it completely.** The section becomes exactly what he described: an idea, five tools' color science, the shared framework, the unifier. ICC's subject — a file that describes a device, carried with a finished image — was never a DCC's working-space story; it is the calibration story's second half, and Screens is where it is taught next to the act that produces it.
2. **B-after is the only option that makes a known-false recorded line true for free.** The Ep66 sentence has sat in the rulings pile since the color-first audit; this move closes it with no re-record, where option A leaves it false and B-before/C force a fix.
3. **Its cost against A is one extra episode of tail shift in one block only** (Projectors onward +3 in both; Paint–Screens is +2 under B, +3 under A) — and it avoids re-drafting ICC's seat *inside* a section whose thesis it does not share, at the price of the same beat-4 close re-draft either way.
4. **Nothing else is lost.** ACES and OCIO land in the order their own scripts describe; the three surviving tool episodes keep 55–80% of their finished production each; the only outright discard on the table is option C's, which is not recommended.

If the owner prefers ICC to stay in the section on the strength of its "somebody wrote down what the numbers mean" theme, option A (after the intro, reframed as metadata) is the workable form of that preference — costed above, one beat re-drafted, Ep66's line left for a later fix.

## Decisions the owner is being asked for

1. **ICC's home:** option A (in-section, after the intro, reframed as profiles-as-metadata) · **option B-after (recommended — Screens, immediately after Display Calibration)** · option B-before (costed, not recommended) · option C (drop; costed, not recommended).
2. **The intro's title:** "What is a Working Color Space?" (recommended) · "What is a Working Space?" · "Why Does Every Tool Need a Working Color Space?" — or his own wording.
3. **Blender beat 4's closing line** ("Next, the same machinery at sixty frames per second," now handing to Unity): keep as-is, or re-draft with the beat's re-aimed framing.
4. **Resolve beat 4's ACES passage:** lighten it into a pointer (so the ACES episode at slot 34 is not partially spent early), or leave its full detail standing as a preview.
5. **Confirmation of the §10 flag:** amend Ep27's closing line before its beat-4 re-record lands — substitute the intro for "beginning with OpenColorIO."

*Settled and not on this list: OCIO as the section finale; ACES in the section immediately before it; the tool order Resolve → Unreal → Substance Painter → Blender → Unity; the intro episode's existence and thesis.*
