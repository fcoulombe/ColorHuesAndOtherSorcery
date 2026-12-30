# What is ICtCp? — claims anchors (source.md)

Audited Dec 30, 2026, before recording, against primary sources
(ITU-R BT.2100, ITU-R BT.2124, Dolby's ICtCp white paper) and the
owner-supplied verified fact spine for this episode.

- **Definition / origin / date.** ICtCp (also written ICTCP or ITP) is
  a color representation for HDR and wide-gamut video, developed by
  Dolby Laboratories from the IPT color space of Ebner & Fairchild
  (1998, "Development and testing of a color space (IPT) with improved
  hue uniformity", Proc. 6th Color Imaging Conference), and specified
  in ITU-R BT.2100 (adopted 2016). Narration: "Dolby Laboratories
  rebuilt the split for HDR television… adopted into BT.2100 in
  2016." ✓
- **The three signals.** I = intensity; CT = the tritan (blue–yellow)
  chroma; CP = the protan (red–green) chroma — the names echo IPT's
  opponent axes (tritan/protan, from tritanopia/protanopia). ✓
  (BT.2100 Table 7; Dolby white paper v7.1.)
- **Pipeline (shown on screen with the real matrices, computed in
  make_clips.py).** Linear RGB with BT.2020 primaries →
  L = (1688R + 2146G + 262B)/4096, M = (683R + 2951G + 462B)/4096,
  S = (99R + 309G + 3688B)/4096 → PQ (SMPTE ST 2084) or HLG applied
  to each LMS channel → I = (2048L′ + 2048M′)/4096 = 0.5L′ + 0.5M′
  exactly; CT = (6610L′ − 13613M′ + 7003S′)/4096;
  CP = (17933L′ − 17390M′ − 543S′)/4096 (PQ variant). ✓ (BT.2100;
  Dolby white paper gives the identical integer matrices.)
- **4% crosstalk.** The RGB→LMS matrix is a refined
  Hunt-Pointer-Estevez-style transform whose off-diagonal terms add a
  deliberate ~4% crosstalk between channels; Dolby states the
  crosstalk was refined to improve lines of constant hue and JND
  uniformity. Narration hedges to "tuned to keep lines of constant
  hue straighter." ✓
- **Ranges / sampling.** The whole BT.2020 gamut fits I in [0, 1] and
  CT, CP in [−0.5, +0.5] — the layout codecs expect from YCbCr — and
  ICtCp is defined as a YCC format supporting 4:4:4 / 4:2:2 / 4:2:0
  chroma subsampling (CTA-861). ✓
- **Near-constant luminance.** BT.2100 Table 7 is literally titled
  "Constant Intensity ICTCP signal format", in contrast to Table 6's
  non-constant-luminance Y′C′BC′R, whose luma is a weighted sum of
  gamma-encoded (PQ/HLG-encoded) R′G′B′ and therefore leaks luminance
  into chroma and chroma errors into luminance — most visibly under
  chroma subsampling at HDR brightness / wide gamut (Dolby white
  paper comparison section). Narration says "near-constant" and
  "barely moves" — hedged, not absolute. The on-screen comparison in
  beat 3 is computed with these exact transforms (see make_clips.py):
  holding I fixed while sweeping CT/CP changes the decoded luminance
  far less than holding Y′ fixed while sweeping Cb/Cr. ✓
- **ΔEITP (ITU-R BT.2124).** ΔEITP = 720 × sqrt( ΔI² + (0.5·ΔCT)² +
  ΔCP² ) — i.e. scale CT by 0.5 (the "ITP" scaling), Euclidean
  distance, × 720; a value around 1 is about one just-noticeable
  difference. Narration matches, hedged with "about". ✓
- **Where it lives.** ICtCp appears mostly inside pipelines and
  quality measurement rather than as a consumer delivery format; it
  did NOT replace YCbCr in broadcast delivery (narration says exactly
  that). Dolby Vision Profile 5 uses IPTPQc2, a close relative of
  ICtCp — narration: "carries a relative of it". ✓
- **Cross-references.** Previous Ep125 Natural Color System (not
  named in narration); Next Ep127 IPT — the closing line "ICtCp is
  IPT rebuilt for HDR television — the next episode goes back to the
  original" is the handoff. No episode above 133 is referenced by
  number. The series' own CICP episode (Ep101, produced but parked /
  unpublished) is NOT cited or pointed to anywhere, per the owner's
  boundary; H.273 code points are not mentioned in narration.
- **Withheld:** no claim that ICtCp is a consumer format or a YCbCr
  replacement on air; no numeric compression-gain figure (Dolby's
  tests are content-dependent); HLG variant matrices differ from the
  PQ ones — the screen shows the PQ matrices and labels them as the
  PQ form; the 4% crosstalk figure is described as deliberate and
  hue-related, not as a per-coefficient value.
