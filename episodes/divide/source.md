# Source anchors — What is Divide? (Ep149)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026):

- **Formula:** per channel, B(Cb, Cs) = min(1, Cb / Cs), with the
  zero divisor pinned (next bullet). Divide is a Photoshop-lineage
  mode: it is NOT in the W3C Compositing and Blending Level 1
  grammar and NOT in the PDF blend-mode set (both lists quoted in
  Ep134's source.md). Anchor levels, stated honestly: Adobe's
  Photoshop documentation documents the behaviour (the base color
  is divided by the blend color, channel by channel); the
  closed-form formula and the zero pin are the usual formulation
  of the standard blend-mode references — implementation
  consensus, not an Adobe-published equation. → beats 1 and 3.
- **The Cs = 0 pin (stated explicitly, implemented exactly):**
  division by zero has no quotient, so the usual formulation pins
  it: Cs = 0 returns white (1), whatever the backdrop. The mode
  function in make_clips.py implements exactly this pin (a safe
  divisor under the division, the pin applied over it), so the
  demos contain no NaNs and no infinities. Beat 1's narration
  states the pin as what it is — a decree, not a derivation.
- **Neutral element (derived):** Cs = 1 → Cb / 1 = Cb. White is
  neutral. → beat 2.
- **Worked example (beat 2, derived):** 0.20 / 0.50 = 0.40 — dim
  going in, brighter coming out; 0.30 / 0.5 = 0.60 (a divisor of
  one half doubles); 0.30 / 0.25 = 1.20, pinned to 1 (a divisor of
  one quarter quadruples, past the pin).
- **Lightens only (derived):** for 0 < Cs ≤ 1, Cb / Cs ≥ Cb, and
  the Cs = 0 pin returns 1 ≥ Cb, so Divide never returns a value
  below the backdrop in any channel: it lightens, it never
  darkens. The same algebra is the temperament claim: as Cs
  falls, the quotient grows like 1 / Cs, so most of the divisor's
  range lands past the white pin — the mode spends most of its
  range clipped. → beat 2.
- **The divisor contrast (derived):** Color Dodge (Ep140) divides
  by the source's COMPLEMENT: B = min(1, Cb / (1 − Cs)), with the
  W3C pin order audited in Ep140's source.md. Divide divides by
  the source ITSELF. Same division family, different divisor —
  and the tempers differ accordingly: Dodge's divisor is near 1
  (gentle) when the source is dark, Divide's is near 0
  (explosive) exactly there. → beat 1.
- **Separable (derived from the formula's shape):** the formula
  reads one channel of each layer at a time, so a colored top
  layer scales the channels by different factors and hues shift
  as they brighten. → beat 3.
- **Flat-field correction (BEHAVIOUR level):** dividing a
  photograph by a blurred copy of itself, or by a blank frame
  recorded under the same illumination, is the standard
  flat-field correction: illumination enters a recorded image
  multiplicatively (scene × illumination field), so dividing the
  field back out cancels vignetting and uneven lighting while
  leaving the scene's own detail. Stated at behaviour level —
  the episode names the practice and its multiplicative reason,
  no specific product's implementation. → beat 3.
- **Editor exposure:** Photoshop native; GIMP, Krita and the
  other editors that mirror Photoshop's shelf carry a Divide
  mode; absent from CSS mix-blend-mode and from the PDF blend
  modes. → beat 3.
- **32-bit availability:** Adobe's current blending-mode
  documentation lists the modes available for 32-bit images as:
  Normal, Dissolve, Darken, Multiply, Lighten, Linear Dodge (Add),
  Difference, Hue, Saturation, Color, Luminosity. Divide is NOT
  on that list — beat 4 states the absence, nothing more.
- **HDR behaviour (DERIVATION level — labelled as such):** a
  ratio of two linear values is itself meaningful at any scale —
  (k·Cb) / (k·Cs) = Cb / Cs — so Divide is the one weld-free mode
  in this family whose output is a pure ratio rather than a
  brightness, and division stays well defined on linear data,
  which is why flat-fielding is done in linear pipelines, before
  encoding. This is a derivation from the formula, NOT a claim
  about how Photoshop behaves in float — no such claim is made
  anywhere in the episode.
- **Withheld:** any claim about Photoshop's behaviour in
  floating-point beyond the documented formula and pin above;
  any claim about Divide in video editors (availability varies
  by version); the 0 / 0 corner as anything but the pin (the pin
  resolves it to white by decree, and the episode says so).
