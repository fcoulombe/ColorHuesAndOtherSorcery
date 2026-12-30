# Cross-reference audit — Appendix restructure (Dec 25, 2026)

Pass: owner rulings in the Color chat, Dec 24, 2026 — Software
appendix 23:52–23:54 EST; Light and Perception after Alpha 23:54
EST; Optics after Light 23:55 EST; Cameras after Optics 23:55 EST;
Screens after Cameras 23:55 EST; Projectors after Screens 23:55
EST. Five sections move up directly behind Alpha Compositing —
Light and Perception (Ep30–38), Optics and Lenses (Ep39–46),
Cameras (Ep47–55), Screens (Ep56–64), Projectors (Ep65–68) — and
Color in Software leaves the core to become a 14-episode appendix
at the very end (Ep148–161), closing with the existing produced
OpenColorIO episode. ACES and ICC Profiles are DISPLACED —
AWAITING OWNER RULING (not in the new structure). Series total
161 episodes, 19 sections; the CORE is Ep1–108 (Bilateral Filter,
Ep108, closes it). SETUP ONLY.

Scope scanned: every `episodes/*/script.md` (spoken narration =
the quoted beat text; production headers treated separately, §5),
and the staged packages under `publishing/staging/` plus the
publishing-checklist package copy for the parked staged uploads.
NO narration was changed by this audit.

Method note: unlike the Dec 24 +1 insert passes, this pass
PERMUTES whole sections, so distances between episodes in
different sections change in both directions, and two references
reverse direction outright (§1 Plasma, §2g/§2h). Distances INSIDE
a moved section are preserved exactly (internal order unchanged),
so most intra-section references survive; the damage concentrates
in (a) spoken citations of episodes in other sections, (b) section
exits and entrances, and (c) the two displaced episodes' chains.

## 0. HEADLINE items — two orphans and two section exits

### 0.1 ORPHANED — Display Calibration's ICC promise (owner ruling needed)

Display Calibration (now Ep64), beat 1: "The profile gets its own
episode later in the series." ICC Profiles is DISPLACED by this
pass — it has no slot anywhere in the 161-episode structure, so
the promise currently points at an episode that does not exist.
**ORPHANED pending the owner's ICC ruling.** If ICC lands anywhere
later than Ep64 the line heals; if ICC is dropped or lands earlier,
the line must be cut or reworded. Do not touch until he rules.

### 0.2 ORPHANED — OpenColorIO's closing handoff to ACES (NEW, created by this pass)

OpenColorIO (now Ep161, the series finale), beat 4 close,
verbatim: "That last part matters, because a config is a vehicle,
and its most important cargo deserves an episode of its own. Open
Color I O is the plumbing. What flows through it, on most film
productions today, is Aces — and Aces is next." Under the old
order ACES followed at Ep31. Now OCIO is the LAST episode of the
series and ACES is displaced with no slot: there is no next
episode. **ORPHANED pending the owner's ACES ruling** — and if
ACES is not restored after OCIO, the finale's last line needs a
replacement close regardless of where ACES lands.

### 0.3 Alpha's exit — Additive Blending (Ep29) hands off to nothing

What follows Alpha Compositing now is Light and Perception
(Ep30), not Color in Software. Additive Blending's script never
names a next section, so no direct handoff line is falsified —
but its beat-4 close leans backward and outward, and both leans
are now wrong or loose (details §2a): "what the linear
alternative looks like — is the last episode of this section"
(Linear vs Gamma Blending is Ep25; Additive itself is the last
episode) and "an atlas at the end takes the blend modes one at a
time" (the Blend Modes atlas at Ep123–147 is no longer at the
very end — the Color in Software appendix follows it). The one
episode that DID hand off to Color in Software by name is Linear
vs Gamma Blending itself (§2b).

### 0.4 Projectors' exit — LCoS (Ep68) hands off to Light and Perception

LCoS beat 4 close, verbatim: "The projector story ends here.
Next, we leave the machines behind: the light itself, and how we
perceive it." That was the correct exit when Light and Perception
followed the display block. Light and Perception now sits at
Ep30–38, BEFORE Screens and Projectors; what actually follows
Projectors is Paint (Ep69). Falsified in adjacency and direction.

## 1. Spoken numbered citations ≥30 falsified by this pass — corrected table

27 mentions in 17 episodes. "Spoken" is the value in the recorded
narration; "Correct" is the referent's number under the final
order. All carried items from the OIT audit §1 and the
screen-door audit §1 are recomputed here (their base set is this
table plus §2's Alpha-internal items).

| Citing episode (new) | Spoken | Refers to | Correct |
|---|---|---|---|
| Diffraction (33), beat 4 | "Episode Ninety-Three, on the F number" | F-Number | **52** |
| Exposure (50), beat 2 | "Episode Ninety-Three will spend a whole visit on it" | F-Number | **52** |
| F-Number (52), beat 4 | "diffraction, Episode Seventy-Four's tax" | Diffraction | **33** |
| F-Number (52), beat 4 | "Episode Seventy-Two's four percent" | Reflection | **31** |
| F-Number (52), beat 4 | "Episode Seventy-Five's coatings fight down toward one" | Lens Coating | **44** |
| Interference (34), beat 3 | "Episode Seventy-Two left a problem on the table" | Reflection | **31** |
| Polarization (35), beat 2 | "Go back to Episode Seventy-Two's Fresnel bookkeeping" | Reflection | **31** |
| Aspheric Lens (45), beats 1–2 (×3) | "Episode 84" | Lens Aberration | **43** |
| Lens Aberration (43), beat 4 | "the answer Episode 82 was promised" | Optics and Lenses | **39** |
| Lens Coating (44), beat 4 | "Episode 84's negotiations against aberration" | Lens Aberration | **43** |
| Zoom Lens (46), beat 1 (×2) | "Episode 83" | Convex Lens | **40** |
| Zoom Lens (46), beat 4 | "Episode 85's coatings" | Lens Coating | **44** |
| Zoom Lens (46), beat 4 | "Episode 84's negotiation" | Lens Aberration | **43** |
| RYB (73), beat 4 | "Episode 35's system took the trade" | CMYK | **70** |
| QLED (60), beats 2+4 (×3) | "Episode Sixty-One" | LCD and Mini-LED | **59** |
| OLED (61), beat 1 | "Episode Sixty-One's L C D" | LCD and Mini-LED | **59** |
| OLED (61), beat 3 | "Episode Sixty-Two parked" | QLED | **60** |
| Plasma (62), beat 2 | "the D L P projector, back in episode Sixty-Eight" | DLP | **66 — and DIRECTION REVERSED: DLP now comes AFTER Plasma (four episodes later), so "back in" is wrong as well as the number** |
| MSAA (100), beat 4 | "Episode One Hundred Two" | Aliasing | **98** |
| Supersampling (99), beat 3 | "Episode One Hundred Two" | Aliasing | **98** |
| TAA (103), beat 1 | "Episode One Hundred Two" | Aliasing | **98** |
| Trilinear Filtering (96), beat 1 | "in Episode 95" | Bilinear Filtering | **94** |

Carried Alpha-internal citation (below 30, listed for
completeness): Alpha (Ep22), beat 4 — "Episode Twenty-Five is
devoted to the difference" → Premultiplied Alpha is **Ep26**
(unchanged by this pass; open since the screen-door audit §2a).

## 2. Positional / handoff items — owner-ruling pile, values recomputed

(a) **Additive Blending (29).** Beat 3: "in a real pipeline it
wears the form the last episode built" — Premultiplied Alpha is
Ep26, three episodes back, not the last episode. Beat 4: "What
that costs — and what the linear alternative looks like — is the
last episode of this section" — Linear vs Gamma Blending is
Ep25, and Additive itself is the section's last episode. Beat 4:
"an atlas at the end takes the blend modes one at a time" —
loosened (see §0.3).

(b) **Linear vs Gamma Blending (25).** Beat 4: "Six episodes ago,
alpha was just the number that blends" → Alpha is Ep22, **three**
episodes ago. Beat 4 close: "What runs this pipeline for a living
is where the series goes next: Color in Software — the
color-managed tools of the trade, beginning with the working
color space." Doubly falsified: the next episode is Premultiplied
Alpha (26), mid-section; and Color in Software is now the closing
appendix (Ep148–161), 123 episodes away. (Its first episode IS
the working color space — Ep148 — so the destination description
matches the appendix opener, not the next episode.)

(c) **Premultiplied Alpha (26).** Beat 2: "the last episode of
this section separates them" — Linear vs Gamma Blending is Ep25,
the immediately PRECEDING episode. Beat 4 close: "That is the
next episode" (additive effects) — the next episode is
Order-Independent Transparency (27). Both unchanged by this pass;
carried from the screen-door audit §3c/§2.

(d) **Porter-Duff (24).** Beat 4: "That assumption has a name, and
it is the next episode: premultiplied alpha" — Linear (25)
intervenes. Beat 4: plus "comes back two episodes from now as a
whole episode of its own" — Additive Blending is Ep29, five steps
away. Carried from the screen-door audit §3g/§3h, values
unchanged.

(e) **Order-Independent Transparency (27).** Beat 1: "Three
episodes ago, the painter's algorithm gave transparency its
rule" → Painter's Algorithm is Ep23, **four** episodes ago. Beat
4 close: "addition commutes — swap the layers and the sum is the
sum. That is the next episode." — the next episode is Screen-Door
Transparency (28), not Additive Blending (29). Carried, values
unchanged.

(f) **Absorption (37) — REPAIRED by this pass.** Beat 4, verbatim:
"You will meet this law again, in a paint can. The Paint section's
whole story is subtractive mixing, and subtraction is absorption:
lay one pigment over another, and the light that comes back is
what neither pigment absorbed…" The forward reference was written
(Dec 21, 2026, owner-approved correction) when Paint followed
Light, and the color-first order falsified it (Paint moved before
Light). Under the final order Paint (Ep69–74) follows Light and
Perception (Ep30–38) again — **the reference is TRUE again, no
action needed.** Its companion claim also holds: "the Kubelka-Munk
model that section ends on" — Kubelka-Munk closes Paint at Ep74.
And "the rainbow, next" — Rainbow is Ep38. ✓

(g) **Display Calibration (64).** Beat 1 ICC line → §0.1
(ORPHANED). Beat 4 close: "Next, the light itself: what it is,
and what the eye makes of it." — the next episode is Projectors
Technology (65), and Light and Perception now precedes Screens by
26 episodes; falsified in adjacency and direction (worse than the
carried version, where Projectors merely intervened). Beat 1
opener: "Twelve episodes of displays" — the twelve OTHER display
episodes still exist, but they no longer form the run-up the line
implies: 8 precede it inside Screens (Ep56–63) and 4 follow it in
Projectors (Ep65–68). Loosened; owner's call whether the count
still reads true. Beat 4's Delta E line still holds: "that number
is delta E — and it gets an episode of its own, when measurement
gets its turn" — Delta E is Ep77, Measurement still after
Screens. ✓

(h) **Display Fundamentals (56).** Beat 3: "the next episode goes
deep on projectors" — the next episode is Screens Technology
(57). Beat 4: "the next-but-one episode goes deep on screens" —
the next-but-one episode is CRT (58). Carried from both Dec 24
audits; the section-internal geometry is unchanged, numbers
recomputed.

(i) **OpenEXR (85)** closing line hands off to RGBM as the next
episode — RGBM is Ep84 and now PRECEDES it; the next episode is
BC6H (86). Carried (a corrected draft text exists; the splice is
the owner's call).

(j) **BC6H (86)** beat 4 "this pair of episodes" — the pair
partner RGBM sits at Ep84 with OpenEXR (85) between them, the
same geometry as before the pass. Carried.

(k) **F-Number (52)** beat 3: "Last episode promised this visit:
the aperture's price — and prize — is depth of field." The
promise is in Exposure, now Ep50 — two episodes back, with
Shutter Speed (51) between. Carried, numbers recomputed.

(l) **Contrast (54)** beat 1: British "neighbour" — spelling
item (American "color" rule), not positional. Carried.

(m) **MSAA (100)** closing line promises FXAA next —
Alpha-to-Coverage (101) intervenes; FXAA is Ep102. Carried,
numbers recomputed.

(n) **Zoom Lens (46)** beat 4 close: "The next section asks what
you do with it, and it opens with the light itself: Exposure."
The next section is Cameras, and it opens with Bayer Filter
(Ep47); Exposure is Ep50. Pre-existing looseness (true under no
recent map), surfaced by this sweep — the Optics → Cameras
adjacency itself is unchanged by this pass.

(o) **LCoS (68)** exit → §0.4.

(p) **Displaced episodes' internal chain (class note).** The old
software block's scripts cross-reference each other positionally —
ACES on OCIO ("the last episode's plumbing"), ACES on Resolve
("Next, the grading tool that runs all of this"), Resolve on ACES
("the previous episode's system"), Blender on OCIO ("the library
from three episodes ago"). While ACES and ICC Profiles are
displaced and the tool episodes serve as source material for the
appendix's SDR/HDR pairs, these references are moot; they
re-derive when the appendix is drafted. No action.

## 3. Light and Perception's own references to displays / projectors / cameras

- **Polarization (35)**, beat 4 close: "End where this section
  began — with displays, five episodes back." The COUNT is still
  exact (Light and Perception, Ep30, is five back, and the section
  opener's content is unchanged). The framing now points at the
  section's own opening episode while the display SECTIONS proper
  (Screens Ep56–64, Projectors Ep65–68) sit LATER in the series —
  a listener sent looking for "the displays material" now finds it
  after this section, not before. Loosened, not falsified; owner's
  call.
- Refraction's "every rung is a material a camera cares about",
  Diffraction's and Interference's camera/aperture passages, and
  Light and Perception's, Reflection's, Scattering's and Rainbow's
  display/screen mentions are generic (no earlier/later claim) —
  checked, not falsified.
- Reverse direction verified: Optics and Cameras references back
  to Light remain true (Convex Lens: refraction "got an episode of
  its own earlier in this series" — Refraction is Ep32 ✓; Lens
  Coating: "Reflection — an episode earlier in this series" —
  Ep31 ✓; "thin-film interference — and it got an episode of its
  own earlier in this series" — Interference is Ep34 ✓).

## 4. Staged description files and package copy (written, not spoken)

- The only local `description.txt` packages are the Alpha
  section's (`publishing/staging/alpha-section/`) — Alpha's
  numbers did not change in this pass; **unaffected**.
- RGBM / BC6H / CICP have no local description.txt; their numbers
  live in the staged YouTube uploads' descriptions and in
  `publishing/publishing-checklist.md`'s package copy (which still
  carries the color-first values RGBM 49 / OpenEXR 50 / BC6H 51 /
  CICP 57 — the Dec 24 passes already left it stale). Under the
  screen-door state the episodes stood at RGBM 51, OpenEXR 52,
  BC6H 53, CICP 59. **Under the final order: RGBM 84 (Previous =
  Ep83 BC7, Next = Ep85 OpenEXR), OpenEXR 85 (Previous = Ep84
  RGBM, Next = Ep86 BC6H), BC6H 86 (Previous = Ep85 OpenEXR, Next
  = Ep87 Video Codec Fundamentals), CICP 92 (Previous = Ep91 AV1,
  Next = Ep93 Point Sampling).** All re-point at the pending
  re-stage — parked, no action (publish gos parked since Dec 13,
  2026).

## 5. Production-header staleness class (not narration)

script.md production headers still carry pre-restructure numbers
and section ranges — e.g. Additive Blending's "Episode 26 of the
series (Alpha Compositing section, Episodes 22–27)", Absorption's
"Episode 42 of the series (Light and Perception section, Episodes
35–43; final order per the locked 108-episode map)", RGBM's /
BC6H's / CICP's "Displayed as Episode 22 / 23 / 33", Light and
Perception's "Episode 34", Optics and Lenses' "Episode 35",
Projectors' "Episode 37". These are production metadata, not
spoken text; logged as a class and not rewritten, as in the prior
audits.

## 6. Checked and NOT falsified (selection)

- Every intra-section adjacency in every moved section (internal
  order unchanged): Screens chain (CRT → LCD → QLED → OLED →
  Plasma → MicroLED, incl. MicroLED's "O L E D made two episodes
  ago" — OLED is Ep61 ✓ — and "Plasma, last episode" ✓);
  Projectors chain (DLP → 3LCD → LCoS "the last episode" ✓);
  Light chain (Scattering → Absorption → Rainbow "next" ✓);
  Cameras chain (Shutter Speed → F-Number "the shutter's ladder
  from the last episode" ✓; Contrast → White Balance "the next
  episode's question" ✓); Paint chain (CMYK → Ink vs Paint "the
  last episode's whole system" ✓; Kubelka-Munk's "paint began, six
  episodes ago" — same relative geometry as the maps where it was
  verified ✓); Measurement (Delta E → Metamerism "the next
  episode" ✓); Filtering chain (Bilinear → Mipmapping "gets the
  next episode" ✓; Anisotropic's "the trilinear sample of the last
  episode" ✓); Anti-Aliasing chain (Aliasing → Supersampling "next
  episode" ✓; Supersampling → MSAA ✓); Convolution chain
  (Gaussian's "last episode's box blur" ✓; Sharpening's "last
  episode's Gaussian" ✓ and "the next episode's whole subject" =
  Edge Detection ✓; Convolution Kernel's "the edge detectors,
  three episodes from now" = Ep107 ✓; Bilateral Filter's "the
  plain Gaussian blur from three episodes ago" = Ep105 ✓).
- Distance claims inside Optics: Convex Lens's "two episodes from
  now" = Focal Length (42) ✓; Concave Lens's "told two episodes
  from now" = Lens Aberration (43) ✓.
- All spoken citations below Ep30 (Point Sampling's Episodes 8 and
  13, Bilinear's Episode 8, HDR's Episode Ten, Alpha's Episode
  Twenty-Four) — untouched by the pass. ✓
- Exposure's "The H D R episodes earlier in this series begin
  exactly there" ✓ (HDR still precedes Cameras).

## Summary

- **2 orphans needing owner rulings:** Display Calibration's ICC
  promise (§0.1) and OpenColorIO's "Aces is next" finale close
  (§0.2) — both created by the ACES/ICC displacement.
- **2 section exits falsified:** Alpha's (via Additive's backward
  leans, §0.3) and Projectors' (LCoS → Light, §0.4).
- **27 spoken numbered citations ≥30 falsified** (17 episodes,
  §1), plus the carried Alpha-internal "Twenty-Five" → Twenty-Six.
- **1 item REPAIRED:** Absorption's Paint forward reference is
  true again (§2f).
- Positional pile carried forward with recomputed values (§2);
  staged RGBM/BC6H/CICP numbers recomputed (§4) — parked.
- NO narration was changed by this audit or this pass.

---
**Owner ruling — Dec 26, 2026 (CLOSED-BY-VETO):** the §1 row
"Polarization (35), beat 2 — 'Go back to Episode Seventy-Two's
Fresnel bookkeeping'" is closed by owner veto. The Dec 26, 2026
trim production corrected the citation to Episode Thirty-One;
the owner vetoed the correction the same evening (19:04 EST),
and the original "Episode Seventy-Two" wording was restored
verbatim and beat 2 re-recorded whole. This is a known,
owner-accepted inaccuracy — do NOT re-raise it as an open
defect in future audits.
