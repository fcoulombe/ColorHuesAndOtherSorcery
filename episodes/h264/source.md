# Source anchors — H.264 (Ep78)

Carried from the approved draft's fact record
(files/doc-review/ep78-h264-script-draft-2026-12-20.md).
Primary: ITU-T Recommendation H.264 (1st edition approved
2003-05; 2nd edition 2005-03 adding the High profiles); ITU-T
Joint Video Team page (JVT formed 2001, first version completed
May 2003); Sullivan, "The road to advanced video coding", ITU
News, 2006; Ohm and Sullivan, "MPEG-4 Advanced Video Coding",
MPEG N7314, July 2005; Wiegand et al., IEEE TCSVT, July 2003.
Wikipedia base: "Advanced Video Coding".

- One text, two covers: ITU-T H.264 = ISO/IEC 14496-10
  (MPEG-4 Part 10, AVC), jointly maintained, identical content.
- Goal and result: halve MPEG-2's bit rate at the same quality;
  reported savings of 50% or more (attributed in narration to
  the joint team's own reports — NOT a guarantee per sequence).
- Tools (conceptual in narration; sizes only here): variable
  block-size motion compensation (16×16 down to 4×4); spatial
  intra prediction from neighbouring blocks' boundary samples
  (vs MPEG-2's DC-only); multiple reference pictures (up to 16
  in some cases per Wikipedia; ~5 typical at maximum size per
  MPEG — narration says "several").
- Entropy: CAVLC (simpler) and CABAC (tighter, more decode
  cost). Profiles: Baseline (no CABAC, from the first version),
  Main (adds B frames and CABAC), High (added by an early
  extension — the Fidelity Range Extensions, 2nd edition
  2005-03; the broadcast / Blu-ray profile).
- PRODUCTION RULES from the draft's flags: Wikipedia's infobox
  "First published 17 August 2004" DISAGREES with the ITU-T
  primary sources (May 2003) — the primary sources govern; the
  2004 date is never used. The December 2024 survey figure
  (79% of developers) is NOT spoken; the ubiquity claim stays
  general and date-stamped December 2026. The closing CICP
  sentence is a topic handoff only — no mechanism stated.
