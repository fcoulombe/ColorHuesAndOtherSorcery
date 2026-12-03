# Series episode map — from the Google Doc's "Episode N" tags

Snapshot read Nov 25, 2026, ~18:28 EST, while the author was still editing
(count grew during the read). Source: Doc "Color Science for Computer Graphics".
Status key: BUILT = episode produced; TEXT = manuscript text exists in the Doc.

**Reordered Nov 28, 2026 (owner decision):** the old episodes 13–16 (SDR,
Y'CbCr, DCI-P3, HDR) moved up to positions 7–10; the old 7–12 shifted to
11–16. The list below is the NEW canonical order; each moved episode notes
its old number. Folder slugs are unchanged — the number is presentation,
not identity. The Google Doc's "Episode N" tags were renumbered to match
on the same day.

**Split Dec 1, 2026 (owner decision):** Episode 7's beats 5–6 (sRGB
texture sampling + sRGB framebuffer blending — the graphics-API
material) became a NEW Episode 8, "What is sRGB Hardware
Acceleration?" (folder ep18-srgb-hardware, the 18th production
folder), and the old Episodes 8–17 shifted to 9–18. The series is
now 18 episodes. Episodes 1–6 (published) are unmoved. The Google
Doc's tags were NOT renumbered for this split (the book is parked;
the new episode's material lives in the SDR tab's API section).

1. **Colors are complicated** (Intro tab) — BUILT (7-beat version Nov 25)
   Color · Real World Application · The Dress: Perception
2. **What is a Color Model? RGB and CMKY** [sic] (Color Fundamental) — BUILT as "What is a Color Model?"
   RGB Color Model · Color Depth · (Additive color, unheaded) · CMYK Color Model · Subtractive Color
3. **What is a Color Model? HSV** (Color Fundamental) — TEXT
   HSV / HSL · What is a Hue · What is Saturation? · What is Lightness?
4. **What is a Color Model? LMS, Pantones, LUV, XYZ** (Color Fundamental) — TEXT
   Pantone · CIE 1931 XYZ · LMS (LUV named in title, no subsection yet)
5. **What is a Color Space?** (Color Fundamental) — TEXT
   Color Gamut · Spectral Locus · Primary Colors · White Points · Transfer Function
6. **Dynamic Range, Transfer Function and Tone Mapping** (Color Fundamental) — TEXT
   Gamma Correction · Tone mapping (unheaded)
7. **What is SDR? (Standard Dynamic Range)** (SDR tab) — TEXT, moderately thin — **was 13**
   SDR (CRT-based, ~100 cd/m², Rec.709/sRGB, gamma EOTF) · sRGB · sRGB transfer function (gamma ~2.2 + linear toe)
8. **What is an sRGB texture?** (split from Ep 7, Dec 1, 2026; renamed Dec 2, 2026) — BUILT as ep18-srgb-hardware
   when to use sRGB textures and framebuffers (the linear-rendering rule, lit-sphere proof; beat added Dec 2, 2026) · sRGB texture sampling (views, linear filtering) · sRGB framebuffer/swapchain blending (linear blending, MSAA resolve, compute bypass)
9. **What is Y'CbCr / YUV?** (Y'CbCr tab) — TEXT, mixed quality — **was 14**
   Y'CbCr family + luma vs luminance · Conversion sRGB→Y'CbCr (author note only, no body) · Range Full vs TV (author note only, no body) · Chroma subsampling · Plane layout and bit depth
10. **What is DCI-P3?** (DCI-P3 tab) — TEXT, EXTREMELY thin (two sentences) — **was 15**
   DCI-P3 (2005, Digital Cinema Initiatives, DCDM) · Display P3 (Apple variant)
11. **What is HDR? (Hight Dynamic Range)** [sic] (HDR tab) — TEXT — **was 16**
    Wide Color Gamut · ACES · Transfer: PQ/HLG · HDR (Rec.2100) · HDR10 · HDR10+ · Dolby Vision · Hybrid Log (HLG format) · Metadata (static/dynamic, dual-layer)
12. **Light and Perception** (Color Fundamental) — TEXT — **was 7**
    The Human Visual System · Light · Color Temperature · Contrast
13. **What is ITU Recommendations BT Standards?** (Color Fundamental) — TEXT — **was 8**
    Rec.601 · Rec.709 · Rec.2020 · Rec.2100 · BT.1886/Gamma · H.273/CICP
14. **Optic and Lenses** (Camera tab) — TEXT — **was 9**
    Luminance · Candela · Exposure · F-Number · Exposure Range (link only) · White Balance
15. **Display Fundamentals** (Displays tab) — TEXT — **was 10**
    Contrast Ratio · TV/CRT tube · Projectors (chip + light source) · Screens (IPS/VA bare)
16. **Projectors Technology** (Displays tab) — TEXT — **was 11**
    By imaging chip: DLP · 3LCD/LCD · LCoS — By light source: UHP lamp · LED · Laser-phosphor · RGB laser · RGBW / white-vs-colour brightness note
17. **Screens Technology** (Displays tab) — TEXT — **was 12**
    LCD/LED-LCD · Mini-LED · QLED · OLED · MicroLED · Plasma (historic) · IPS/VA (bare headings, no text)
18. **How does paint work?** (Paint tab) — TEXT, source-quality problem
    No paint-specific research in the tab; the paint-relevant material is the subtractive cluster: Subtractive Color (dyes/pigments/painting, Kubelka–Munk) · CMYK · Cyan · Magenta · Yellow · Black. The rest of the tab duplicates the general survey from Episodes 1–17.

Open structural notes (author's call, not yet raised as tasks):
- Transfer Function sits in both Ep 5 (subheading) and Ep 6 (title) — overlap.
- Episodes 2–4 share the "What is a Color Model?" title stem — a 3-part arc.
- More Color Fundamental tab (Colorfulness/Chroma/Lightness/Brightness…) has no Episode tag yet.
- Episodes 16 and 17 (was 11 and 12) split out material that Episode 15's section (was 10) also covers (Projectors, Screens) — Ep 15 stays as mapped (fundamentals + overview); 16/17 go deep.
- Ep 10's tab (was 15) is two sentences; Ep 18's tab has no paint-specific research. Both will be built short, at the length the material supports, with source-quality notes in their manifests (owner's instruction, Nov 25, 2026: paraphrase, don't pad, don't invent).
- Ep 11's title typo "Hight" corrected to "High" on the title card, same treatment as Ep 2's "CMKY".
