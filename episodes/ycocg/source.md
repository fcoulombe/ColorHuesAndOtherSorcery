# What is YCoCg? — claims anchors (source.md)

Audited Dec 30, 2026, before recording, against the verified fact
spine for this episode. Primary sources: Malvar, Sullivan &
Srinivasan, "Reversible Color Transformations for Image
Compression" (Microsoft Research, 2003), and their lifting-based
review, Proc. SPIE 7073 (2008).

- **Origin / purpose.** YCoCg is a luma-chroma transform for image
  compression, from Henrique Malvar, Gary Sullivan and Sridhar
  Srinivasan at Microsoft Research (2003). Narration: "In 2003,
  Henrique Malvar, Gary Sullivan and Sridhar Srinivasan at Microsoft
  Research proposed a tidier split…" ✓
- **Matrix form (narration AND on screen, one consistent form).**
  Y = (R + 2G + B)/4; Co = R − B; Cg = (2G − R − B)/2. Narration
  spells exactly this: "red plus twice green plus blue, all divided
  by four"; "Co is simply red minus blue"; "twice green minus red
  minus blue, all divided by two". The ×2-scaled storage variant
  (¼/½/¼, ½/0/−½, −¼/½/−¼ rows) is NOT used anywhere in this episode,
  so narration and on-screen math cannot disagree. ✓
- **Axes.** Co is the orange direction (R − B); Cg is the green
  direction, G against the average of R and B: (2G − R − B)/2 =
  G − (R + B)/2. Narration: "the orange axis" / "green measured
  against the average of red and blue." ✓
- **Decorrelation.** In natural images R, G and B are strongly
  correlated (the same brightness three times); after the transform
  most energy sits in Y and the chroma planes are sparse/near-flat,
  hence cheap to code, and chroma can be subsampled because the eye
  is far less sensitive to chroma detail — the same bargain as
  YCbCr. Narration matches, with the subsample claim in beat 2 and
  the computed demonstration in beat 2's clip. ✓
- **Coding gain.** The paper reports over 0.5 dB coding gain over
  YCbCr at much lower computational complexity. Narration hedges to
  the authors: "In their tests, the authors measured over half a
  decibel of coding gain over YCbCr, at much lower computational
  cost." ✓
- **YCoCg-R lifting (exact integer steps, shown on screen).**
  Co = R − B; tmp = B + (Co >> 1); Cg = G − tmp; Y = tmp + (Cg >> 1).
  Every step is exactly invertible in integer arithmetic (the inverse
  undoes the shifts in reverse order), so the round trip is lossless
  with no rounding drift — which float YCbCr cannot promise. Price:
  one extra bit of range on the chroma channels. Narration matches
  step for step; the beat-3 clip computes the forward AND inverse
  steps on real pixel values and lands exactly back. ✓ (Note: for
  odd Co/Cg the >> on negative values is an arithmetic shift / floor
  in the clip's Python, matching the paper's integer formulation;
  the clip's chosen pixels are verified to round-trip exactly in
  code before rendering.)
- **Where it landed.** Versions of the transform are used in HD
  Photo (the basis of JPEG XR) and in H.264/MPEG-4 AVC-era tooling;
  in graphics it shows up in texture and frame-buffer compression
  (e.g. DXT/BC-style YCoCg encodings) because it is cheap in
  hardware. Narration: "Versions of the transform reached HD Photo —
  the format that became JPEG XR — and into tools of the H.264 era.
  Graphics took to it too: YCoCg encodings show up in texture
  compression and frame-buffer compression…" ✓ No claim that it
  replaced YCbCr (it did not — narration says so explicitly). ✓
- **Atlas close.** Ep120–133 is 14 episodes; this episode closes the
  Color Spaces and Models atlas. Narration: "this atlas of color
  spaces and models closes: fourteen ways of writing color down…"
  No episode above 134 is referenced, and Blend Modes / Ep134 are
  NOT named in narration (description chain only). YCbCr is referred
  to by name only ("the YCbCr of the video episodes"), never by
  episode number. ✓
- **Withheld:** the scaled-matrix storage variant (one consistent
  form only); any claim of a YCbCr replacement; DXT/BC product
  specifics beyond "encodings show up in texture compression";
  numeric subsampling error figures in narration (the clip's error
  readouts are computed live from the actual test image in
  make_clips.py, for both YCoCg and YCbCr).
