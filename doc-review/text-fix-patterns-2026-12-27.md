# Text-Fix Patterns — canonical fixes for the Dec 27, 2026 text-overlap audit

Phase 1 of the owner-approved program "Fix the shared header/title mechanism,
then rebuild all 22 staged episodes" (François, Dec 27, 2026). Source of
defects: `text-overlap-audit-2026-12-27.md` (138 defects, 22 of 23 episodes;
only Ep41 Absorption clean). Pilot: Ep56 Exposure — all 13 register defects
fixed and frame-verified (see §8). Phase 2 workers apply the patterns below
**verbatim**; where a pattern says "per-episode", follow the procedure exactly
and record every change in your episode's manifest (§9).

Ground rules for every fix in this program:

- **Layout/timing of text elements only.** Narration, audio, subtitle-track
  text, `timings.json`, sentence anchors and durations do not change.
- Text wording does not change. Moving, re-timing, re-sizing (shrink-to-fit)
  and re-anchoring a text element are allowed; rewording is not.
- Rebuild on the Mac over SSH, `ffmpeg-full` **first** in PATH
  (`/opt/homebrew/opt/ffmpeg-full/bin:/opt/homebrew/bin:$PATH` — regular
  ffmpeg has no libass and the portrait burn fails). Push changed sources
  byte-verified (md5 both sides). **Delete stale beat clips before
  re-rendering** (`rm clips/beat*.mp4 frames_anim/beat*/…` as applicable):
  several `make_clips.py` renderers skip work whose outputs look current —
  the stale-clip trap.
- Verify with dense frames at **every** register timestamp for the episode,
  sampling the full sustained window including mid-transition frames at beat
  starts (local t = 0, 0.3, 1.5, 2.6, 2.75, 2.9, 3.2, 3.8 s). A single
  settled frame is not proof.

---

## M1 — Header pill over the beat's own headline (nearly every episode)

### Root cause (evidence)

`build_umbrella.py` in every episode checked generates a centred header pill
and overlays it at the start of **every** beat segment:

- `make_header()` (exposure `build_umbrella.py:290-312`): pill
  `y0 = 26`, height 104 (landscape), fill `(10, 10, 14, 195)` — i.e. the pill
  occupies **y 26–130**, centred horizontally, and is **semi-transparent**
  (alpha 195/255 ≈ 0.76), so clip text ghosts through it.
- `SEG_HDR_FILTER` (`build_umbrella.py:318-319`, the identical string in
  every episode's `build_umbrella.py` — 105 occurrences across the tree):

  ```
  [2:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,fade=t=out:st=2.6:d=0.3:alpha=1[hdr];[0:v][hdr]overlay=0:0[v]
  ```

  The pill is visible from local t = 0 to **2.9 s** of every beat.
- The clips draw their beat headline in the same zone from t = 0, e.g.
  exposure `make_clips.py` beat 1 (pre-fix): `text_a(im, (110, 84),
  "Exposure — brightness × time", f_big, FG, ease(t / 0.8))` — headline ink
  y ≈ 84–120, directly under the pill. Audit frame
  `hidden_files/text-overlap-audit-2026-12-27/exposure/defect-0011.png`
  shows the headline ghosting through the pill, cut by its orange rule.

Because the pill is centred and translucent, neither "make the headline
narrower" nor "move it left" is a general fix: any top-zone text present
during 0–2.9 s collides, and text **wider than the pill or offset from
centre sticks out from behind it** — still a defect.

### Canonical fix — gate the clip, not the pill (chosen on the pilot)

Alternatives considered: (i) gate in-clip top-zone lines until the pill is
gone; (ii) make the pill opaque in `make_header()`; (iii) both.
**Chosen: (i) alone.** Rationale, proven on the Exposure pilot (§8):

- Gating removes *all* top-zone text from the window regardless of its
  width or horizontal offset — the failure mode opacity cannot fix
  (fragments protruding past the pill's edges).
- The pill's translucency is the series-wide visual identity (identical
  `make_header` in every episode); changing it in one build script would
  fork the look. Gating is per-episode `make_clips.py` work, which Phase 2
  is already doing for M2–M6.
- Dense frames at every pilot beat start — including the fade-out window
  2.6–2.9 s — are clean with gating alone (§8).

### The idiom (paste into `make_clips.py` near the other helpers)

```python
# The build overlays the beat's header pill over the clip's first
# ~2.9 s (build_umbrella SEG_HDR_FILTER: fade in 0-0.3 s, fade out
# st=2.6 d=0.3; pill y 26..130, centred). Any in-scene text in the
# top zone must stay at alpha 0 until the pill is gone, however wide
# or off-centre it is: gate it with hdr_gate().
HDR_CLEAR = 3.0  # first local second at which top-zone text may appear


def hdr_gate(t, fade=0.8):
    """0 until the header pill has fully faded out (2.9 s), then an
    eased fade-in. Multiply into the alpha of every beat-start
    headline / top-zone element."""
    return ease((t - HDR_CLEAR) / fade)
```

(`ease` is the existing smoothstep helper in every `make_clips.py`.)

### Per-episode procedure

1. In each beat function, find every text element drawn in the **top zone**
   (ink intersecting y 26–130, any x) that can be visible at local
   t < 3.8 s. The usual suspects: the beat-start headline
   (`text_a(im, (110, 84), …, ease(t / 0.8))`), and any chip whose word
   anchor falls before 3.0 s.
2. Beat-start headline: replace its alpha `ease(t / 0.8)` with `hdr_gate(t)`.
3. A chip/element with an early anchor `w`: multiply its fade by the gate —
   `ease((t - w) / 0.6) * hdr_gate(t, 0.6)`. (Exposure beat 2's "Stop" chip:
   word anchor 2.283 s, inside the window; gated fade completes at 3.6 s.
   A ≤1.3 s delay on one chip is the accepted price; do **not** move the
   anchor in `timings.json`.)
4. Headlines that first appear **mid-beat** (scene changes at sentence
   anchors ≫ 3 s) do not need the gate — the pill only exists at beat
   starts. Leave their fades alone.
5. Graphics (top gradient bands, plates) are not text: leave them. The
   top band actually helps pill legibility.
6. Settled-state collisions (element still overlapping the headline after
   3.8 s) are **not** M1 — they are M3/M4; fix them there.

### Verify

Frames at local t = 0, 0.3, 1.5, 2.6, 2.75, 2.9, 3.2, 3.8 s of **every**
beat: during 0–2.9 s the only text in y 26–130 is the pill's own; at 3.8 s
the headline is fully in and fully legible.

---

## M2 — Bottom band / caption lines superimposing on succession

### Root cause (evidence)

The landscape "band lines" (the clips' own bottom captions, `_band_fit` at
y = 610 in exposure `make_clips.py:114`) were drawn with independent
fade-ins and **no end-gate**: each block was `if t >= A[n]: draw line n`, so
once line n+1 started, line n kept drawing underneath it at the same
baseline for the rest of the scene. Exposure beat 1 (pre-fix):

```python
if t >= A[1]:
    _paste_band(im, ease((t - A[1]) / 0.6))
    _band_fit(im, 610, "How a photographer buys that amount of light …", …)
if t >= A[2]:
    _paste_band(im, ease((t - A[2]) / 0.6))
    _band_fit(im, 610, "Start with the shape of the bargain", …)
```

Both lines render at y = 610 from A[2] on (audit @43.3 s, @244 s, @338 s;
worst case in the register: Ep37 Interference, cues stacking ~164–187 s).
The same shape recurs in beat 3's dusk scene and beat 4's placement scene
of the pilot. Note `_paste_band` was also composited twice per frame while
both lines were up (band darkens) — the gate fixes that too.

### Canonical fix — the end-gate idiom (the Fresnel fix, Dec 27, 2026)

Fresnel fixed the same defect today with an explicit window
(`if A[2] <= t < A[5]: _band_fit(…)` in `fresnel-effect/make_clips.py`).
Apply it to **every** band line that has a successor in its scene:

```python
# band lines are end-gated: a line owns the y=610 baseline only
# until the next line's anchor
if A[1] <= t < A[2]:
    _paste_band(im, ease((t - A[1]) / 0.6))
    _band_fit(im, 610, "…line 1…", ease((t - A[1]) / 0.6))
if t >= A[2]:
    _paste_band(im, ease((t - A[2]) / 0.6))
    _band_fit(im, 610, "…line 2…", ease((t - A[2]) / 0.6))
```

Rules:

- The **last** line of a scene keeps `if t >= A[n]:` (nothing succeeds it;
  the scene/beat boundary ends it).
- A line whose scene is already bounded by an outer branch (e.g.
  `if t < A[6]:` scene functions) still needs the gate against its
  in-scene successor.
- Call `_paste_band` (or the episode's equivalent backdrop) **inside** the
  gated block, once per frame.
- Where an episode draws band lines through a helper that takes
  `(t, t0, text)` (e.g. polarization's `band_draw`), enforce the same
  rule at the call site: at most one band call may be live per frame —
  gate the earlier call with `t < A[next]`.

### Verify

Frames at each successor anchor −0.3 s, at the anchor, +0.3 s, +0.7 s
(mid-fade of the incoming line): exactly one line's ink on the baseline at
every frame; no ghost of the outgoing line.

---

## M3 — Corner chips placed on the headline line, swallowing its words

### Root cause (evidence)

Chips are conventionally placed top-right at y 96–184
(exposure `_chip(im, dr, (830, 96, 1200, 184), …)`), exactly on the
headline's baseline (headline at (110, 84), font 32). Whether they collide
is pure arithmetic nobody checked: headline ink span vs chip box.
Pilot instances:

- Beat 3: headline "Exposure value — one name for the family" is 764 px
  wide → ink x 110–874; EV chip x0 = 830 → chip covers "…fam[ily]"
  (audit @180 s), and the A[2] annotation line (centred, 792 px wide,
  y = 130) runs into the same chip (audit @190 s, illegible).
- Beat 4: headline "ISO — the control that does not touch the light" is
  847 px wide → ink x 110–957; ISO chip x0 = 880 → covers "…li[ght]"
  (audit @270 s).
- Beat 2: the "Stop" chip (880, 96, 1200, 184) covers the top rung's
  "+1 stop" annotation, centred at (912, 182) — on the chip's bottom edge
  (audit @96 s).

### Canonical fix — measure, then move the chip (or the element), never the words

For every chip in the top zone, compute before touching anything:

```python
from PIL import ImageFont, ImageDraw, Image
d = ImageDraw.Draw(Image.new("RGB", (8, 8)))
ink_end = headline_x + d.textlength(headline, font=ImageFont.truetype(FB, 32))
# require: chip_x0 - ink_end >= 10  (px of clear air), or no y-overlap
```

Then apply the **first** of these that yields a clean layout:

1. **Move the chip down** into verified-empty space beside/below the
   diagram (pilot beat 3: EV chip (830, 96, 1200, 184) →
   **(830, 200, 1200, 288)**, right of the EV ladder, whose bars end at
   x = 760; headline, sub-line (y 144) and ladder all clear).
2. **Move the chip right / headline left** when the vertical space is
   occupied (pilot beat 4: headline x 110 → **92** (ink ends 939), ISO
   chip (880, 96, 1200, 184) → **(950, 96, 1240, 184)**; 11 px clear,
   chip sub still fits — see M6 check below).
3. **Move the covered element** when the chip's slot is the series
   convention and the element is a small annotation (pilot beat 2: the
   top rung's "+1 stop" moves from centred above the bar (912, 182) to
   left of the bar, `text_a(im, (x - 14, 500 - hgt + 52), "+1 stop",
   f_sm, MUT, 1.0, anchor="rm")`).

Chip boxes keep their conventional height (88 px with a sub-line) and the
title/sub layout inside `_chip` does not change.

### Verify

Settled frames at every chip's scene: headline fully readable end to end;
no annotation ink under any chip box; ≥10 px clear between headline ink
and chip edge where they share a y-band.

---

## M4 — Headline/sub-line pairs (and paired labels) stacked with overlapping glyph bands

### Root cause (evidence)

Sub-lines were placed by eye a few px under headlines: exposure beat 3's
sub-line centred at y = 130 under a headline whose ink occupies y 84–116
(font 32 at top y = 84) — a ~1 px air gap, interleaved in practice once
the EV chip is factored in. The register's worst instances are the Optics
episodes (Ep45–47, Ep50–52), where sub-lines sit *inside* the headline's
descender band for whole scenes. The same arithmetic failure hits paired
side-by-side labels: exposure beat 4's placement labels "Set low — shadows
crush to black" (496 px from x = 190) and "Set high — highlights blow to
white" (522 px, right-anchored at 1090 → starts at 568) overlap by
118 px on one baseline (audit @320 s).

### Canonical fix — minimum gaps (hard rules)

- **Headline → sub-line:** sub-line centre y must satisfy

  ```
  sub_cy - (headline_top + headline_size) >= sub_size / 2 + 10
  ```

  For the series' standard geometry (headline top 84, size 32; sub-line
  size 26, anchor `"mm"`): **sub_cy >= 144**. (Pilot beat 3: 130 → 144;
  the ladder's top rung at y 166 still clears the sub-line's bottom
  (~157) by 9 px — always check the element *below* the sub-line too.)
- **Paired labels on one baseline:** allowed only if their ink spans are
  disjoint with **≥40 px** to spare, measured with `textlength` at the
  actual font/size — never eyeballed. Otherwise **stagger vertically by
  ≥46 px** (pilot beat 4: "Set high…" y 470 → **516**, "Set low…" stays
  at 470; both stay clear of the y 610 band line) or stack both on the
  same side.
- Axis/diagram label pairs (e.g. Ep45/Ep46's colliding axis labels) follow
  the same rule: measure both spans, offset one label by ≥46 px
  vertically or ≥40 px horizontally of clear air.

### Verify

Settled frames: full air gap visible between glyph bands everywhere;
paired labels readable without interleaving at any point of their
co-appearance (check the whole window, including animation extremes —
e.g. sliding diagrams at their widest excursion).

---

## M5 — Bottom in-scene captions / chip rows colliding with the band line zone

### Root cause (evidence)

The band line owns the baseline y = 610 (ink ≈ y 597–623; backdrop band
ramps from y 515). In-scene captions were also placed at y = 610:
exposure beat 4's red noise caption "The price is noise — grain in film,
speckle in digital" was drawn centred at (640, 610) while the white A[3]
band line was live at the same y — same-baseline superimposition for the
whole overlap window (audit @290 s, illegible). Register-wide, chip rows
and captions sitting in y ≈ 585–640 collide with burned/band text the
same way (Ep48 @76 s, Ep52 @72 s, Ep57 @160 s…).

### Canonical fix — the bottom-zone clearance rule

- **One owner per baseline.** While a band line is live in a scene, no
  other text element may place ink in **y 585–640**.
- Move the in-scene caption to a caption position tied to its referent
  instead (pilot beat 4: red line (640, 610) → **(640, 392)**, directly
  above the noise panel it captions — panel top 420, chips row ends
  y 328, both clear).
- If a chip row must live low in the frame, it must be **end-gated
  against the band line's window** (M2 idiom) or moved above y 585.
- Text below the band (e.g. exposure beat 3's gold line at y 660) is
  acceptable **only** when no band line is ever live in that scene —
  check the whole scene, not the sampled frame.

### Verify

Frames across every window where a band line and a low caption/chip row
co-exist in the scene: exactly one text element in y 585–640 at all times.

---

## M6 — Chip title/sub-line wider than its chip box (the near-miss population)

### Root cause (evidence)

Exposure's `_chip` (pre-fix `make_clips.py:333`) drew title at fixed
FB 30 and sub at fixed FR 19 with no measurement. The ISO value chips
(210 px wide) carry the sub "+1 stop of sensitivity" (228 px at FR 19) —
ink spilling past both box edges in every frame of the scene. The
register tallies 17 such near-misses series-wide, occasionally running
off the frame edge (Ep61 @22 s).

### Canonical fix — shrink-to-fit in `_chip` (mirror of Reflection / Polarization)

Reflection's rework added a font-fit helper to its `_chip`
(`reflection/make_clips.py:246-261`) and polarization's `band_draw`
shrinks to fit (`polarization/make_clips.py:124-145`). Mirror it exactly:

```python
def _fit_font(path, size, text, max_w):
    """Shrink-to-fit: step the font down until the text fits max_w."""
    while size > 10 and tw(F(path, size), text) > max_w:
        size -= 1
    return F(path, size)


def _chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0] + box[2]) / 2
    # shrink-to-fit: title/sub never wider than the box
    max_w = (box[2] - box[0]) - 24
    if sub:
        text_a(im, (cx, box[1] + 34), title,
               _fit_font(FB, 30, title, max_w), title_col, alpha, anchor="mm")
        text_a(im, (cx, box[1] + 68), sub,
               _fit_font(FR, 19, sub, max_w), MUT, alpha, anchor="mm")
    else:
        cy = (box[1] + box[3]) / 2
        text_a(im, (cx, cy), title, _fit_font(FB, 32, title, max_w),
               title_col, alpha, anchor="mm")
```

Adapt the constants to the episode's own `_chip` (title/sub sizes and
offsets vary); the invariant is `max_w = box_width - 24` and both lines
measured. `_band_fit` already shrinks (max_w 1170) — leave it. Any other
fixed-size text drawn inside a fixed box (cards, panels) gets the same
treatment at its draw site.

### Verify

Settled frames at every chip: title and sub ink inside the box with
visible padding on both sides; nothing clipped at the frame edge.

---

## Why Absorption (Ep41) is clean — the design reference

Absorption has the **same** `build_umbrella.py` header filter (identical
`SEG_HDR_FILTER`, pill alpha 195) and zero defects in 196 frames. Its
`make_clips.py` simply never gives the mechanisms anything to hit:

1. **No in-scene headline at all.** Its scene functions draw no text in
   y 26–130 — scenes are plates/graphics; the pill window is empty by
   construction (the strongest form of M1: nothing to gate).
2. **Bottom elements are window-gated and mutually exclusive.** Captions
   go through `band(im, y, s, alpha)` at y 664/668 and chips through
   `chip(im, x, y, s, alpha)` at y 628, each driven by a `win(u, a, b)`
   window (fade in/out inside a sentence-fraction window), so two bottom
   elements are never live together (M2/M5 satisfied structurally).
3. **Chips are auto-sized to their text**: `chip()` measures
   `w = tw(f, s)` and draws the box `w + 36` wide — overflow is
   impossible by construction (M6 satisfied structurally).

Phase 2 episodes can't all be restructured to Absorption's shape, but
when a scene is being touched anyway, prefer its idioms (window-gated
single-owner bottom zone; auto-sized chips) over one-off coordinates.

---

## Portrait note (out of audit scope — do not chase in Phase 2)

Landscape builds do not burn `panels.py` `.ass`; the portrait build does
(`build_umbrella.py` portrait pass, `subtitles='{ass}'` with the bundled
Inter fontsdir). Two observations for the record:

- The portrait `.ass` cues are end-gated by construction
  (`panels.chunk_bounds`: each cue's end is the next cue's start), so M2
  cannot occur in the portrait caption track.
- The portrait header is **persistent** (fade-in only, no fade-out —
  `build_umbrella.py:440`, owner ruling Nov 28, 2026) and sits over the
  blurred-pad landscape frame, so any landscape top-zone text is under
  the portrait pill for the *whole beat* in portrait. The portrait
  masters were not audited; if François ever commissions a portrait
  audit, M1's gate becomes "no top-zone text at all" there (Absorption's
  shape), not a 3 s gate.

---

## §8 Pilot verification — Ep56 Exposure (all 13 register defects)

Changed file: `episodes/exposure/make_clips.py` **only** (see §9).
Backup (finals + sources, md5 manifest):
`files/hidden_files/text-fix-2026-12-27/exposure/backup/` +
`md5-manifest-backup.txt`. Proof frames:
`files/hidden_files/text-fix-2026-12-27/exposure/proof/`.

Build: Mac over SSH, `build.py` chain (make_clips → build_umbrella →
make_subtitles → join_umbrella), stale beat clips removed first,
`ffmpeg-full` first in PATH. Result: `SUMMARY OK` equivalent — chain
completed (`EXPOSURE EPISODE BUILD DONE`, JOIN DONE), landscape
with-intro-outro duration **347.97 s** (target 347.97 ± 0.1), **8 subtitle
streams** in the joined master, regenerated SRTs byte-identical to the
backup (md5-checked — subtitle text unchanged).

Defect-by-defect (global timestamps on the with-intro-outro master;
beat starts: b1 10.0, b2 89.7, b3 168.9, b4 251.6):

| # | Audit | Fix | Proof |
|---|---|---|---|
| 1 | @43.3 band succession b1 A[1]/A[2] | M2 end-gate `A[1] <= t < A[2]` | frames at 40.4 / 40.75 (anchor) / 41.1 / 42.0 / 43.3: one line at a time, no ghost at the transition |
| 2 | @244 band succession b3 dusk A[6]/A[7] | M2 end-gate `A[6] <= t < A[7]` | frames at 238.3 / 238.6 (anchor) / 238.9 / 240 / 244 |
| 3 | @338 band succession b4 A[9]/A[10] | M2 end-gate `A[9] <= t < A[10]` | frames at 335.4 / 335.8 (anchor) / 336.2 / 338 / 340 |
| 4 | @11.0 header window b1 | M1 `hdr_gate` on beat-1 headline | beat-start series 10.0–13.8 (see below) |
| 5 | @90.7 header window b2 | M1 gate on beat-2 headline + Stop chip | beat-start series 89.7–93.5 |
| 6 | @170 header window b3 | M1 gate on beat-3 headline | beat-start series 168.9–172.7 |
| 7 | @252.3 header window b4 | M1 gate on beat-4 headline | beat-start series 251.6–255.4 |
| 8 | @96 Stop chip × "+1 stop" | M3 annotation moved left of top bar | frame at 96.0 + settled 99.0 |
| 9 | @180 EV chip covers headline tail | M3 chip → (830, 200, 1200, 288) | frames at 180.0 / 183.0 |
| 10 | @190 annotation into EV chip | M3 chip move + M4 sub-line 130 → 144 | frames at 190.0 / 200.0 |
| 11 | @270 ISO chip covers headline tail | M3 headline x 92, chip → (950, 96, 1240, 184) | frames at 270.0 / 280.0 |
| 12 | @290 red line on white band line | M5 red line → (640, 392) | frames at 290.0 / 295.0 |
| 13 | @320 paired labels overlap | M4 "Set high…" y 470 → 516 | frames at 320.0 / 330.0 |

Beat-start series for M1 (each beat: local 0, 0.3, 1.5, 2.6, 2.75, 2.9,
3.2, 3.8 s): pill alone in the top zone until 2.9 s; headline fully in at
3.8 s; no ghosting, no fragments at the pill's edges, including during
the 2.6–2.9 s fade-out. **M1 canonical choice: gating (i), pill
unchanged.**

Bonus fix via M6: the ISO value chips' sub "+1 stop of sensitivity"
(228 px in 210 px boxes) now shrinks to fit inside its box.

Staging package refreshed: `publishing/staging/cameras-section/
ep56-exposure/exposure-episode-landscape-with-intro-outro.mp4` replaced
with the new master and ffprobe-verified (duration 347.97 s, 8 subtitle
streams); packaged subtitle files unchanged (byte-identical).

---

## §9 Shared-fix manifest — pilot (Phase 2 workers append per episode)

**`episodes/exposure/make_clips.py`** (the only file changed):

- Helpers added after `_band_fit`: `HDR_CLEAR = 3.0`, `hdr_gate(t, fade)`
  (M1), `_fit_font(path, size, text, max_w)` (M6).
- `_chip`: title/sub via `_fit_font` with `max_w = box_width - 24` (M6).
- Beat 1: headline alpha → `hdr_gate(t)` (M1); A[1] band block →
  `A[1] <= t < A[2]` end-gate (M2).
- Beat 2: headline alpha → `hdr_gate(t)` (M1); Stop chip alpha ×
  `hdr_gate(t, 0.6)` (M1); i=4 "+1 stop" annotation → left-of-bar
  `anchor="rm"` at `(x - 14, 500 - hgt + 52)` (M3).
- Beat 3: headline alpha → `hdr_gate(t)` (M1); EV chip box
  (830, 96, 1200, 184) → (830, 200, 1200, 288) (M3); A[2] sub-line
  y 130 → 144 (M4); dusk A[6] band block → `A[6] <= t < A[7]` end-gate (M2).
- Beat 4: headline → x 92 + `hdr_gate(t)` (M1+M3); ISO chip box
  (880, 96, 1200, 184) → (950, 96, 1240, 184) (M3); noise caption
  (640, 610) → (640, 392) (M5); "Set high…" label y 470 → 516 (M4);
  A[9] band block → `A[9] <= t < A[10]` end-gate (M2).

No changes to `build_umbrella.py`, `panels.py`, `make_subtitles.py`,
`timings.json`, script or subtitle text in the pilot. Phase 2 expectation:
**most episodes need `make_clips.py` only**; a `build_umbrella.py` change
is a red flag — stop and check with the coordinator (the pill and its
filter stay exactly as they are; M1 is fixed in the clips).
