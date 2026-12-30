# Episode 18 — What is HLOG? — SCRIPT DRAFT (Dec 3, 2026)

DRAFT for the owner's approval. Not yet produced: no episode folder, no
narration recorded, no clips built. Written Dec 3, 2026 to the owner's
correction of the same day: his "log" episode was never about camera
log curves — it is HLG, Hybrid Log-Gamma, the HDR broadcast format.
The camera-log draft written from the misreading (formerly numbered
Episode 18) is superseded by this draft and deleted.

Placement: Episode 18, in the HDR arc — after Episode 15 (What is
HDR?), Episode 16 (What is VK_EXT_swapchain_colorspace?) and Episode
17 (What is PQ?), and immediately before Episode 19 (What is Dolby
Vision?), with the RGBM and BC6H pair following as Episodes 20–21.
29-episode order, Dec 4, 2026.

Continuity: Episode 15 already introduced HLG at survey level —
developed jointly by the BBC and NHK, gamma in the shadows, a
logarithmic curve in the highlights, backward compatible with SDR,
BT.2020 primaries at ten bits. Episode 17 took PQ apart as the
absolute, display-referred sibling. This episode extends both
treatments without contradicting them: the deep-dive is WHY the curve
is hybrid, why it is scene-referred and relative where PQ is absolute,
why it carries no metadata at all, and what problem — live broadcast —
every one of those choices answers.

Spoken-text rules applied: plain speakable narration, series tone.
"H L G" spaced as in Episode 14; PQ referred to as "P Q". The title
spelling "HLOG" is the owner's, set Dec 3, 2026, and belongs to the
title and on-screen text; the narration speaks the letters. The
curve's constants and the OOTF formula are carried by on-screen text
in the visual notes, never read aloud. Narration as drafted: 609
words, ≈4:10 at the series' narration pace. Beat headers below are
planning aids for this draft only — they never reach the screen; the
on-screen subsection titles come from the manuscript.

## Beat 1 — The other transfer function (clip: beat1.mp4)
"Last episode took apart P Q, one of the two transfer functions B T twenty-one hundred standardizes. This is the other one. H L G — Hybrid Log-Gamma — was developed jointly by the B B C and N H K, and it was shaped by a problem P Q never had to solve: live broadcast. A broadcaster sends one signal, once, to every screen in the country. There is no mastering session where the programme gets graded shot by shot. There may be no metadata worth trusting. And most of the audience is still watching on ordinary S D R sets. Whatever the H D R signal is, it has to survive all of that. H L G is what you get when those are the constraints. It is the broadcast answer to the same question P Q answers for mastered content. Like P Q, it pairs B T twenty twenty primaries with ten-bit depth — the package around the curve is much the same. Only the curve's philosophy differs."

Visual: a broadcast tower at the centre sends one signal outward to a fan of screens — a large HDR television, an older SDR set, a stadium screen, a phone — and the same waveform arrives at all of them unchanged. As the constraints are named, they stamp onto the screen as on-screen text: "one signal", "live", "no grading pass", "SDR sets still watching". The Ep16 PQ ruler inset appears briefly at the side, greyed, marked "mastered content — the other problem". On-screen text: Hybrid Log-Gamma (HLG); BBC + NHK; ITU-R BT.2100. On-screen title: "The other transfer function".

## Beat 2 — The hybrid curve (clip: beat2.mp4)
"The name is the recipe. Hybrid: two curves in one. The lower half of the signal follows the familiar gamma curve — the same shape S D R has always used, the shape every ordinary display already speaks. Then, at a knee about halfway up the signal, the curve hands over to a logarithm. The bright half is log: each doubling of light takes the same step of signal, so a large highlight range compresses into the top half of the code space without crushing. Gamma where S D R lives. Log where the H D R headroom is. And because the dark half is literally the S D R curve, an S D R display does not need to understand any of this: it reads the signal as an ordinary picture, highlights and all, rolled off by the log segment instead of clipped."

Visual: the HLG curve draws itself on signal axes in two strokes — the gamma segment rising through the lower half, a knee marker lighting at half signal, then the logarithmic segment continuing above it, visibly flattening as it climbs so equal signal steps keep doubling the light. The two halves tint differently as they are named. Below, an SDR display outline reads only the lower curve and shows a normal picture of the same scene; a highlight that would clip under pure gamma instead rolls off along the log segment. The piecewise definition (square-root segment below the knee, logarithmic segment above) sits as on-screen text at the side — shown, never spoken. On-screen title: "The hybrid curve".

## Beat 3 — Scene-referred, and no metadata (clip: beat3.mp4)
"H L G is scene-referred, and relative — like gamma, and unlike P Q. A code value in H L G is not a number of nits. It is a position in the scene's own range, produced against a nominal reference, and the display stretches it to whatever peak that display actually has. The display does the last step itself, through the opto-optical transfer function — the O O T F — whose system gamma grows with the display's peak brightness, so a brighter screen renders the same signal with more contrast. And there is no metadata. Not per-scene, not static — none. One production, every receiver, no negotiation. P Q formats lean on metadata to negotiate with the display. H L G cannot: a live signal has to stand entirely on its own, so the format carries nothing but the picture."

Visual: one HLG signal feeds two displays side by side, a modest 500-nit panel and a 2,000-nit panel; the signal's bar stretches to a different height inside each while the picture on both reads as the same scene. Inside each display a block labelled OOTF lights up, its system-gamma dial sitting higher on the brighter panel. Beside the signal path, a metadata envelope slot — shown attached and filling up on a ghosted PQ path — is empty on the HLG path, stamped "no metadata". On-screen text: scene-referred; OOTF — system gamma scales with display peak. On-screen title: "Scene-referred, no metadata".

## Beat 4 — Two siblings, two problems (clip: beat4.mp4)
"So B T twenty-one hundred's two transfer functions are not rivals. They are answers to two different delivery problems. P Q is absolute and display-referred, built for mastered content — films and streaming — where a colorist fixes the scale and metadata can ride along to describe it. H L G is relative and scene-referred, built for live broadcast, where one signal has to be its own instructions and still land acceptably on every screen it meets. The trade is real, and worth stating plainly. The S D R viewer of an H L G broadcast sees a decent picture — not the picture a dedicated S D R grade would have given them. And the H D R viewer is trusting the display's choices more than P Q ever asks them to. Neither curve is the better one. Each is the right shape for the pipe it has to travel down."

Visual: a split screen. Left: the PQ pipeline — a grading suite, a fixed absolute ruler, a metadata envelope clipped to the finished film, one display tone mapping it down. Right: the HLG pipeline — a live camera, one feed leaving a tower, the same scene landing on an HDR screen in HDR and on an SDR screen as an ordinary watchable picture, both from the single signal. The two transfer-function curves from Episodes 15 and 16 sit under their pipelines, the absolute ruler under PQ, the hybrid curve under HLG. On-screen text: PQ — absolute, mastered; HLG — relative, broadcast. On-screen title: "Two siblings, two problems".

---

Draft facts, for the record: HLG (Hybrid Log-Gamma) was developed by
the BBC and NHK and is standardized alongside PQ in ITU-R BT.2100
(it also exists as ARIB STD-B67). The transfer function is piecewise:
a square-root (gamma-family) segment for signal values up to 0.5 and
a natural-logarithm segment above, joined at the knee — the source of
"hybrid". It is scene-referred and relative: signal is produced
against a nominal 1,000-nit reference peak and carries no luminance
of its own; the display applies the OOTF, whose system gamma is
γ = 1.2 + 0.42 × log10(Lw / 1000), growing with the display's peak
luminance Lw. BT.2100 defines no metadata for HLG — neither static
nor dynamic. Backward compatibility follows from the lower segment
matching the SDR gamma-family curve: an SDR display shows an
acceptable ordinary picture, which is a compromise rendering, not a
dedicated SDR grade. In Vulkan the HLG signal is what Episode 16's
VK_COLOR_SPACE_HDR10_HLG_EXT swapchain color space labels. Episode 15's survey wording (BBC + NHK; gamma shadows, log highlights; SDR
backward compatible; BT.2020 primaries, ten-bit) is preserved and
extended, not repeated verbatim. None of the constants are in the
spoken text; they are on-screen material.
