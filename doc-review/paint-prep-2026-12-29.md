# Paint Section Preparation — Ep78–83 (Dec 29, 2026)

Prepared under the owner's Dec 29, 2026 standing instruction ("You
also have to keep going and building episodes"), following the
Screens and Projectors preparation programs of the same day.
Preparation only: no narration changed, nothing re-recorded, nothing
rebuilt, nothing uploaded. Companion register:
`paint-fact-check-2026-12-29.md` (144 claims — 141 correct ·
2 imprecise · 1 wrong; the wrong item is Ep82's "Episode 35" CMYK
pointer, itemized there for a ruling). Mac use this pass was
read-only (census and frame extraction) — the Screens/Projectors
trim/build program was running on the Mac concurrently.

## 1. State census — five built, one never built; the Mac is ahead of the VM

- **Ep78 How does paint work? is complete**: landscape + portrait
  masters in both orientations on the Mac (canonical) — 177.833 s,
  **7 subtitle streams in each final (single Portuguese track) —
  the 7-track state is BY DESIGN**, confirmed in the file. Plain
  cut 160.797 s. Cards are v2 and title-only: the Dec 28, 2026 v2
  verification table records the target measured hue 304.6° (Paint
  anchor 277.6°, position 1) against card measurements
  302.4°/302.4°/302.4°, and the settled card frame was re-verified
  from the Mac master this pass (title only, no number, magenta
  accent).
  - **Records contradiction:** the VM copy of the Ep78 final is a
    STALE pre-v2 join (md5 `0b22a0e7…` vs the Mac's `a79fcfe5…`;
    same 177.833 s / 7 tracks, but its card is the series-orange
    title card, not the v2 card). The Mac final governs; the
    staging package (§4) was assembled from the Mac file. The VM
    copy should be replaced from the Mac master when convenient.
- **Ep79 CMYK, Ep80 Ink vs Paint, Ep81 Yellow vs Green and Ep83
  Kubelka-Munk are built — on the Mac only.** The VM `out/` folders
  are empty for all four and the VM `subtitles/` folders are empty
  too (the sync excludes `subtitles/` by design; the Mac folders
  hold the complete 9-file sets: 8 tracks + studio EN). Mac finals
  verified in place Dec 29, 2026, both orientations, 8 subtitle
  streams each: CMYK 345.733 s · Ink vs Paint 343.167 s (portrait
  343.233) · Yellow vs Green 339.467 s (portrait 339.533) ·
  Kubelka-Munk 343.833 s. Plains: 328.711 / 326.138 / 322.438 /
  326.800 s (card delta ≈ 17.03 s throughout). Cards are v2 and
  title-only for all four: the Dec 28 v2 table records measured
  accents 83.7° / 217.4° / 357.6° / 271.7° against golden-angle
  targets (nominal 55.1° / 192.6° / 330.1° / 245.1° + the ~27°
  measurement offset), and Ep79's settled card frame was
  re-verified visually this pass (title only, green accent).
  Inputs on both machines otherwise match the Screens/Projectors
  pattern: 4 beat clips + 2 plate clips, 4/4 Rueful Umbrella takes,
  timings.json, panels/build scripts.
- **Ep82 What is RYB? has never been built — anywhere.** `out/` is
  empty on the Mac and on the VM, and uniquely in the three
  sections prepped today, its beat clips were never even rendered:
  `clips/` holds the two cinematic plates only (plate-palette,
  plate-workshop), a state its folder manifest records explicitly
  (Dec 21, 2026: "beat clips were never rendered for this episode…
  clip renders remain with the prep chain"). Every other input is
  present and verified on both machines: 4/4 recorded takes
  (including the Dec 21, 2026 whole-beat re-record of beat 4),
  timings.json (faster-whisper **small** model — not the base-model
  fallback the Projectors episodes carry), 9 subtitle files,
  7 translated scripts, panels/build scripts. Estimated final from
  the fitted takes: **~5:57 (357.1 s)** — 338.9 s of fitted
  narration + 17.03 s of cards + tail pads.
  - **Ep82's intro card is stale twice over** (verified from the
    card file): it prints "Episode 77" (the Dec 21 numbering;
    RYB is Ep82) — violating the Dec 26 title-only rule — and its
    accent is the series orange (~37°), not its v2 target
    (position 5: nominal 107.6°, expected measured ≈134.6°). RYB
    was not among the 79 episodes re-keyed in the Dec 28 v2 pass.
    The card must be regenerated (title-only, v2) before any
    build — deliberately NOT done in this pass: if the owner rules
    trim/split, positions and hues are settled first (a trim keeps
    position 5; a split would move it).
- **Reconciliation of the canonical-duration record** (the prep
  brief's standing query): the long figures in the canonical list —
  CMYK ~345.7 s, Ink vs Paint ~343.2 s, Yellow vs Green ~339.5 s,
  Kubelka-Munk ~343.8 s — belong to **Ep79, Ep80, Ep81 and Ep83
  themselves**, and they match the Mac finals probed this pass to
  the tenth of a second. They are not a wider family's figures and
  they are not estimates: four of this section's six episodes are
  built, and all four are over the length gate (§2). Ep78's own
  canonical figure is 177.83 s; Ep82 has no canonical figure
  because it has never been built.

## 2. Length gate (Context.md) — five of six episodes are OVER

Measured on the built finals; Ep82 estimated as in §1. Ep78
(177.833 s) is inside the gate. Nothing may be built or staged over
5:00 without the owner's per-episode override.

| Episode | Final | Over by |
|---|---|---|
| Ep79 What is CMYK? | 5:46 (345.733 s, built) | ~46 s |
| Ep80 Ink vs Paint | 5:43 (343.167 s, built) | ~43 s |
| Ep81 Yellow vs Green | 5:39 (339.467 s, built) | ~40 s |
| Ep82 What is RYB? | ~5:57 (357.1 s, est., unbuilt) | ~57 s |
| Ep83 Kubelka-Munk | 5:44 (343.833 s, built) | ~44 s |

All five are the Dec 20–21 ~790-word template episodes (774–797
narration words each, against Ep78's 372). Note the difference from
Screens/Projectors: four of these breaches are in FINISHED masters,
so for them the gate ruling is not "trim before building" but
"override and stage as-is, or trim and rebuild a finished episode."

### Trim/split sketches (proposals only — no action taken)

At each episode's measured narration rate, landing ≤5:00 means
cutting the words below. Trims preferred throughout: every episode
here is a single argument, and a split renumbers everything from
Measurement onward.

- **Ep79 CMYK — trim ~110 w** (774 w, 2.35 w/s): beat 3 (236 w,
  the longest) compresses — the opener already made the
  costly-and-muddy case, so the three pressroom charges tighten to
  their heads, and the UCR/GCR/UCA tour keeps gray component
  replacement whole and folds the other two into one sentence;
  beat 4's standards sentence trims. The mechanism beats (1–2)
  stay whole.
- **Ep80 Ink vs Paint — trim ~105 w** (797 w, 2.44 w/s): beat 4
  (222 w) compresses — the substrate-partnership passage restates
  beat 1's thesis, and the inkjet-coating and cellulose passages
  tighten to one example each; beat 3's latex passage (209 w)
  compresses to its mechanism (particles disperse → water leaves →
  particles fuse). Beats 1–2 stay whole.
- **Ep81 Yellow vs Green — trim ~100 w** (794 w, 2.46 w/s): beat 3
  (230 w) — the paired rhetorical questions ("Want to remove a
  little red and no blue? … Want the blue down and the red left
  standing?") collapse into one; beat 2's (217 w) closing
  choosing passage tightens. Beats 1 and 4 stay whole.
- **Ep82 RYB — trim ~135 w** (793 w, 2.34 w/s; deepest cut,
  longest episode): beat 4 (232 w) — the Bauhaus/classroom passage
  compresses to Itten and the job change; beat 2 (189 w) — the
  eighteenth-century evidence list tightens. **Decide together
  with the fact-check ruling on beat 4's "Episode 35" line
  (register, WRONG 1)** so that beat — already re-recorded once
  for that line — is recorded exactly once more.
- **Ep83 Kubelka-Munk — trim ~106 w** (792 w, 2.42 w/s): beat 4
  (254 w, the longest beat in the section) — the paper-mill
  passage compresses to its direction-reversal point and the
  limits passage tightens; beat 3's (206 w) white-base passage
  tightens. **Decide together with the ruling on beat 4's "six
  episodes ago" count (register, IMPRECISE 2)** so any re-record
  lands in one pass.

Any trim means whole-beat re-records (standing rule) — the owner's
call per episode: trim, split, or override.

## 3. Visual audit — Dec 28, 2026 standards, frame-sampled

Method: the five built episodes sampled from their Mac landscape
finals at every beat start (+0.4 s / +1.4 s, the gate zone) plus
mid-beat and end −1.5 s; Ep78 additionally sampled from its
portrait final; Ep82 sampled from its two plate clips and its card
(its beat constructions do not exist yet). Plates pass everywhere
they appear — in this section the plates genuinely carry their
subjects (the press and the halftone rosettes in Ep79, the pen and
the brush in Ep80, pigment piles and the palette in Ep81/Ep82, the
paint can and the color-matching lab in Ep83, and Ep78's
blue/yellow pour whose green bloom *is* beat 3's claim). All
constructions are flat 2D on a dark ground, coarse — no pseudo-3D
tilt anywhere. **The failures are text collisions, and they are the
Dec 27 known class with a section-specific signature**: in these
episodes the beat's drawn headline and the topic-header pill carry
the SAME text at the SAME top-center anchor, so for the pill's
~3 s window the headline sits doubled and ghosted behind it —
episodes built or prepped Dec 20–21, 2026, before the Dec 27
mechanism fix (HDR_CLEAR gating). Ep78's plains carry the same
class in its older form (separate pill and headline texts, one
anchor). Fixable by the same mechanism if the owner orders a fix
pass; audit only here.

- **Ep78 How does paint work? — FAIL (4)**: beat 1 — the
  "Subtractive Color" header pill sits on the clip's own
  "ADDITIVE / SUBTRACTIVE" text lines, hiding their middles for
  the pill's duration (the overlap the folder manifest itself
  documents); beat 2 — the "One Layer of Paint" pill strikes the
  headline "One pigment: absorbs some wavelengths, reflects the
  rest"; beat 4 — the "Kubelka-Munk" pill strikes the headline
  "The ideal model, alone: … mixture:"; beat 5 — the "CMYK" pill
  clips the tail of "Making black from CMY alone:". Beat 3's
  plate and beat 6's catalogue page pass. Portrait inherits all
  four through the segment (the portrait derives from the
  landscape segments) and adds none of its own; its burned
  captions sit clean in the lower band. Borderline: the portrait
  shows the topic header twice (portrait overlay + the segment's
  own header) — redundant, not colliding.
- **Ep79 What is CMYK? — FAIL (3)**: beat 3 end — the "Rich black"
  and "K — the key plate" chips share the top-center anchor and
  overlap, garbling both; beat 4 end — the "ICC profiles" chip
  sits on the "The screen's territory (RGB)" label; beat 4 end —
  the "Extended-gamut printing" chip crowds the press-territory
  label at the gamut diagram's head. Plates pass (press,
  halftone); the "Rosettes" chip over the halftone plate is
  legible (borderline pass).
- **Ep80 Ink vs Paint — FAIL (3)**: beat 2 start — header pill
  doubles the headline "Dissolved, or Suspended" (same-text
  ghosting); beat 2 end — the closing chip "Paint is pigment's
  home: it absorbs and scatters" covers the headline; beat 4
  start — the pill doubles "The Same Ink, Two Papers". Plates
  pass (pen, brush); beats 1 and 3 otherwise clean.
- **Ep81 Yellow vs Green — FAIL (2)**: beat 2 start — the pill
  doubles "One Knob per Channel"; beat 3 start — the pill doubles
  "Green Grabs Two Knobs at Once". Plates pass throughout; beat
  4's pigment chips over the palette plate are legible
  (borderline pass).
- **Ep82 What is RYB? — NOT AUDITABLE as an episode** (no beat
  clips exist). Its two plates pass: the palette plate carries
  the red/yellow/blue blobs the episode is about; the workshop
  plate shows the RYB wheel with pigment jars — both text-free
  and on-subject. Its card fails §1 (numbered, wrong hue). The
  beat constructions get the gating standard at build time.
- **Ep83 Kubelka-Munk — FAIL (3)**: beat 2 start — the pill
  doubles "Two Rivers of Light"; beat 3 start — the pill doubles
  "One Ratio Runs the Film"; beat 3 mid — the label "Absorptions
  add — scatterings add" is struck through by the tops of the two
  pigment swatch boxes it annotates. Plates pass (paint can,
  color-matching lab); the hiding-power diagram in beat 1 is
  clean.

Frame evidence: contact sheets and per-frame JPEGs retained from
this pass (four samples per beat for the five built episodes in
both orientations for Ep78, landscape for Ep79–83; plate and card
frames for Ep82).

## 4. Staging packages

Assembled under `publishing/staging/paint-section/` from the
verified Mac masters (landscape master byte-identical to the Mac
final in each case; subtitle files = the folder's plain set plus
studio files derived by the established +10.000 s shift — the
existing studio EN files were verified to be exactly that
derivation before the rest were generated):

- `ep78-paint/` — master md5 `a79fcfe59d32912f89313cbc630a3799`,
  7 plain + 7 studio subtitle files (single Portuguese track, by
  design), `thumbnail.png` (card frame at 6.5 s — title-only, v2
  hue), `description.txt` reconciled to the 172 order (chapters
  from the recorded segment starts; Previous Ep77 / Next Ep79
  point at the master playlist — neither neighbour is uploaded —
  and are reconciled by the publishing chat at staging, per prior
  sections' practice). **Inside the gate: staging-ready.**
- `ep79-cmyk/` — master md5 `fd1c37f77162786d8b02156f09527de4`,
  8 plain + 8 studio subtitle files, thumbnail, description
  (Previous Ep78 / Next Ep80 on the master-playlist placeholder).
- `ep80-ink-vs-paint/` — master md5
  `1770ef2a2d082a20ba1612f6bfa97720`, 8 + 8 subtitle files,
  thumbnail, description (Previous Ep79 / Next Ep81).
- `ep81-yellow-vs-green/` — master md5
  `a3199bd16a4129e1696adf160dccf790`, 8 + 8 subtitle files,
  thumbnail, description (Previous Ep80 / Next Ep82).
- `ep83-kubelka-munk/` — master md5
  `49a2b4e59bf22232c884b2fee70db655`, 8 + 8 subtitle files,
  thumbnail, description (Previous Ep82 / Next Ep84 — What is
  Measurement?).
- **Ep82 package cannot be assembled** — no master exists. It
  unblocks in order: (1) owner's length-gate ruling (§2),
  (2) card regeneration (title-only, v2, §1), (3) beat-clip
  renders + first build, (4) package.
- **Gate caveat on the four over-gate packages:** the packages are
  complete, but Ep79/80/81/83 are over 5:00 — under the Context.md
  gate they may not be staged without the owner's per-episode
  override (or a trim and rebuild first). Only Ep78 is
  staging-ready as it stands.
- Nothing was uploaded. Staging dispatch goes through the parent
  agent on the owner's word or the standing staging rule.

## 5. What the owner is owed (one pile, his order)

1. Length-gate rulings for Ep79–83: trim / split / override, per
   §2. For the four built episodes the override stages a finished
   master as it stands; a trim means re-recording and rebuilding
   finished episodes.
2. Fact-check rulings: 1 wrong + 2 imprecise (register) — Ep82's
   "Episode 35" (decide with its trim so beat 4 is re-recorded
   once), Ep83's "six episodes ago" (decide with its trim), Ep82
   beat 1's "the last two episodes" (rides any Ep82 re-record
   batch if he wants it).
3. Visual-fix call: the §3 collision lists are the Dec 27
   mechanism class; a gating fix pass is available when he wants
   it (the five built episodes — re-render + re-join, no narration
   change; Ep82 at build time, before first staging).
4. Card regeneration for Ep82 (title-only, v2) — sequenced after
   ruling 1, since a split would move its position and hue; a
   trim keeps position 5.
5. Records hygiene: replace the VM's stale pre-v2 Ep78 final with
   the Mac master (the §4 package already carries the correct
   file).
