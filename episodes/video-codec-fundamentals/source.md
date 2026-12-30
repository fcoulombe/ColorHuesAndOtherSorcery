# Source anchors — Video Codec Fundamentals (Ep77)

Carried from the approved draft's fact record
(files/doc-review/ep77-video-codec-fundamentals-script-draft-2026-12-20.md).
Primary: ISO/IEC 13818-2:2000 (ITU-T Rec. H.262, MPEG-2 Video)
Introduction §4.1.1 (I/P/B picture definitions, GOP, random
access); Wiegand, Sullivan, Bjøntegaard and Luthra, "Overview of
the H.264/AVC Video Coding Standard", IEEE TCSVT, July 2003
(hybrid inter-prediction + transform design). Wikipedia base:
"Video coding", "Inter frame", "Motion compensation".

- I frames are coded without reference to other pictures, provide
  access points, moderate compression; P pictures use motion
  compensated prediction from a past I or P picture; B pictures
  give the highest compression and need past and future references.
- GOP: a run beginning with an I picture; seek/random access lands
  on I frames; decoding order differs from display order because
  B frames need a future frame decoded first (decoder reorders;
  latency cost for live/interactive video).
- Motion estimation = block matching search in a reference frame;
  a match is coded as a motion vector; the prediction error
  (residual) is transformed and sent; on match failure the encoder
  sends a raw (intra) encoding for that block. Errors propagate
  through prediction chains until the next intra frame.
- PRODUCTION RULES from the draft's flags: the P ≈50% / B ≈25%
  of I-frame size ratios in Wikipedia's "Inter frame" article are
  UNSOURCED and appear in no primary source — they are NOT spoken
  and NOT printed on screen; only the qualitative ordering
  (I largest, B usually smallest) is used. No codec-specific
  number (block size, reference count, GOP length) is spoken or
  printed — those belong to Ep78 and later.
- FLAG (placement prose in the draft, not narration): the draft's
  continuity note cites "Episodes 70 and 62 (TGA / JPEG / PNG)" —
  in the final map TGA/JPEG/PNG is Episode 71; and the draft's
  positional-correction note still describes the superseded
  68–73 placement. The narration itself carries no episode
  numbers and needed no change.
