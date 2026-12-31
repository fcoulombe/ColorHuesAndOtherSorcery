# Source anchors — What is Darken? (Ep135)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026):

- **W3C Compositing and Blending Level 1, §10.1.5 (darken blend
  mode)** — the governing definition: "Selects the darker of the
  backdrop and source colors. The backdrop is replaced with the
  source where the source is darker; otherwise, it is left
  unchanged. B(Cb, Cs) = min(Cb, Cs)". Darken is a SEPARABLE mode
  (§10.1): the function is applied to each color component
  independently. → beats 1–2 entire: per-channel minimum, three
  independent verdicts.
- **Third-color arithmetic (beat 2, derived from the formula):**
  Cb = (0.85, 0.15, 0.15) (warm red), Cs = (0.15, 0.85, 0.85)
  (cyan): per-channel min = (0.15, 0.15, 0.15) — a dark gray present
  in neither input. The visuals will use exactly this pair so the
  narration and the demo agree pixel for pixel.
- **Neutral element (derived):** min(Cb, 1) = Cb for every channel,
  so white is the identity. Result bound (derived): min(Cb, Cs) ≤
  Cb and ≤ Cs per channel, so Darken can only darken or hold —
  never lighten.
- **Adobe Photoshop documentation, "Blending mode descriptions":**
  Darken is the namesake of the Darken group ("These modes create
  darker results by preserving shadows, midtones, or dark colors
  from either the base or blend color"); Adobe's description: looks
  at the color information in each channel and selects the base or
  blend color — whichever is darker — as the result color. → beat
  3's editor framing and the drop-the-white-background use (a white
  region of the top layer can never win a minimum, so dark marks on
  white composite without a mask — a direct consequence of the
  neutral element).
- **CSS availability:** `darken` is in the W3C mix-blend-mode
  grammar quoted in Ep134's source.md. → beat 3's "the web has it
  too".
- **Encoding invariance (beat 4, derived):** for any strictly
  increasing transfer function f, f(min(a, b)) = min(f(a), f(b)) —
  a minimum commutes with monotonic encodings, so the per-channel
  WINNER is identical in linear and encoded data (the winning value
  differs numerically). Stated in the script as order preservation,
  which is the same fact in words.
- **32-bit availability:** Darken IS on Adobe's current 32-bit mode
  list (see Ep134 source.md). Consistent with the derivation: min
  is defined at any range and needs no clamp. → beat 4's HDR lines.
- **Withheld:** any claim about Darken in Lab or other non-RGB
  working spaces (implementations differ; not needed for the
  template); the "Darken" brush-tool variants.
