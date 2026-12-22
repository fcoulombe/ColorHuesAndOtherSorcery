# Episode 77 — What is a Video Codec? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode folder, no
narration recorded, no clips built. Written Dec 20, 2026 as one of the
nine true codec episodes commissioned the same day (series grows to
108 episodes).

Placement: Episode 77 in the new 108-episode flat order, opening the
Video Codecs section (Episodes 77–82), immediately after Episode 76
(BC6H, the last of the Image Codecs section) and immediately before
Episode 78 (H.264). It assumes the still-image material of Episodes 70 (Image
Codec Fundamentals) and 62 (TGA / JPEG / PNG) and deliberately stays
codec-agnostic: the I / P / B machinery, motion compensation and the
group of pictures are presented as the shared design of the MPEG /
ITU-T video family, not as any one standard's property. Every
specific choice — block sizes, reference counts, entropy coders —
is left to Episode 78, which owns H.264's specifics.

Continuity: the episode builds on the transform-and-quantize picture
of Episodes 70–71 by adding the one axis those episodes did not
have: time. It may lean on the Y′CbCr episodes (11–13) only in
passing — the frames here are whatever pictures the earlier episodes
produced. It never names H.264's tools, H.265, VP9 or AV1, and it
does not touch color description (CICP) at all; the closing looks
forward to H.264 by topic only, with no mechanism previewed.

Spoken-text rules applied: plain speakable narration, series tone.
Letter acronyms are spaced for the TTS voice ("G O P"); MPEG is
written "em-peg" and JPEG "jay-peg", the way the series says them.
Numbers are written the way the narrator says them ("thirty times
a second"). The approximate P- and B-frame size ratios that circulate
in summaries (≈50% and ≈25% of an I frame) are deliberately NOT
spoken: no primary source anchors them (see Draft facts). Narration
as drafted: 769 words. Beat headers below are planning aids for
this draft only — they never reach the screen.

Primary sources the facts rest on: Wikipedia, "Video coding"
(the video coding format article), "Inter frame" and "Motion
compensation" — the factual base for the narration, per the owner's
direction of Dec 20, 2026 — traced for hard claims to the primary
standard text: ISO/IEC 13818-2:2000 (ITU-T Rec. H.262, MPEG-2
Video), whose introduction defines the three picture types, the
group of pictures and random access; and Wiegand, Sullivan,
Bjøntegaard and Luthra, "Overview of the H.264/AVC Video Coding
Standard", IEEE Transactions on Circuits and Systems for Video
Technology, July 2003 (the hybrid inter-prediction + transform
design, written by the standard's editors). Where Wikipedia and a
primary source disagree, the primary source governs and the
disagreement is flagged in Draft facts.

## Beat 1 — Not Just Moving Stills (clip: beat1.mp4)
"Start with the obvious way to make a video codec: take a still image codec — the kind that squeezes one picture at a time, like jay-peg — and run it thirty times a second. It works. It is also wasteful, because almost nothing in the picture has changed. The wall behind the speaker is the same wall. The desk, the window light, most faces: frame after frame, the same pixels arrive, and a still codec describes every one of them again, in full, every time. The redundancy in a still image lives inside the picture — smooth areas, repeated patterns. The redundancy in video mostly lives between pictures, in time. So a video codec is built around a different question. Not: what does this frame look like? But: what changed since the last one — and can the decoder, which already holds that last frame, rebuild this one from the answer? Send the change, not the picture. That single switch is most of what video compression is, and everything that follows is machinery for making the change as small, and as cheap to describe, as possible."

## Beat 2 — Three Kinds of Frame (clip: beat2.mp4)
"That machinery starts by sorting frames into three kinds. An I frame — I for intra, coded within itself — is a complete picture, compressed the way a still codec compresses one: it needs nothing from any other frame, so a decoder can start there, cold. It is also, by far, the largest kind. A P frame, predicted, stores no whole picture at all. It looks backward: it describes itself as a rearrangement of frames that came before it, plus corrections. And a B frame, bidirectional, looks both ways — backward and forward — borrowing from a frame before it and a frame after it, sometimes averaging the two guesses into a better one. Because it can pick whichever side matches better, a B frame is usually the smallest of the three. The pattern is a bargain repeated all through video: the frames that carry the least information are the ones leaning hardest on their neighbours. An I frame stands alone and pays full price. P and B frames pay only for what their references cannot already tell the decoder — and references, unlike pictures, are free to reuse."

## Beat 3 — Guess the Motion, Send the Difference (clip: beat3.mp4)
"How does a frame lean on another one? Block by block. The encoder cuts the picture into blocks and, for each block, searches a reference frame for the patch that matches it best — a face shifted six pixels left, a car two pixels down. That search is motion estimation. What it finds is summed up in a motion vector: an instruction that says: take that patch, move it here. Building the frame out of shifted old patches is motion compensation, and the result is a prediction — the encoder's reconstruction of the current frame using frames the decoder already has. Then comes the honest part. The prediction is subtracted from the real frame, and what is left — the residual — is what gets sent, squeezed with the same transform tools a still codec uses. Where the guess was good, the residual is nearly empty: flat, sparse, cheap. Where the scene defied prediction — new objects entering, lights flashing, fine detail churning — the residual grows, and the encoder can fall back on coding that block fresh, inside the frame. Motion is the guess. The residual is the correction. Video coding is the art of keeping the correction tiny."

## Beat 4 — Groups of Pictures and the Price of Prediction (clip: beat4.mp4)
"Frames are organised into a group of pictures — a G O P — a run that begins with an I frame and continues with P and B frames until the next I frame starts a new group. That structure sets where a player can begin. Press seek, and playback lands on an I frame, because that is the only kind that decodes on its own; everything after it is then decoded forward until the frame you asked for can be shown. Dependencies also bend time. A B frame needs a future frame decoded first, so frames travel through the stream in decoding order, not display order, and the player quietly reorders them before showing them — a wait that live and interactive video can ill afford. And dependency means damage travels too: lose or corrupt a frame, and every frame predicted from it inherits the error, until the next I frame cuts the chain and starts clean. Longer groups compress better, because I frames are expensive and far apart. Shorter groups seek faster, recover sooner, and delay less. Every video you have ever watched is that trade-off, made by someone, on purpose."

---

Draft facts, for the record: the frame-type definitions are those
of ISO/IEC 13818-2:2000 (ITU-T H.262), Introduction §4.1.1: "Intra
Coded Pictures (I-Pictures) are coded without reference to other
pictures. They provide access points to the coded sequence where
decoding can begin, but are coded with only moderate compression.
Predictive Coded Pictures (P-Pictures) are coded more efficiently
using motion compensated prediction from a past intra or predictive
coded picture… Bidirectionally-predictive Coded Pictures
(B-Pictures) provide the highest degree of compression but require
both past and future reference pictures for motion compensation."
The same text states the standard's organisation of the three
picture types into a group of pictures, and that "after a GOP, the
first picture shall be an I-picture" — the narration's random-access
and seek claims. Wikipedia's "Inter frame" article states the same
structure (I / P / B joining in a GOP; the I frame as the reliable,
periodically repeated reference a decoder synchronises to) and its
typical GOP illustration (IBBPBB…) is the source of the beat-4
decoding-order point: the fourth frame, a P, "is needed in order to
predict the second and the third (B-frames). So we need to transmit
the P-frame before the B-frames" — i.e. transmission/decoding order
differs from display order, B frames "may introduce decoding
dependency which inevitably increases decoding latency", and the
decoder needs memory "to rearrange the frames". Wikipedia's
"Motion compensation" article: motion compensation "describes a
picture in terms of the transformation of a reference picture to
the current picture. The reference picture may be previous in time
or even from the future"; "much of the information that represents
one frame will be the same as the information used in the next
frame"; in MPEG "images are predicted from previous frames (P
frames) or bidirectionally from previous and future frames (B
frames)… After predicting frames using motion compensation, the
coder finds the residual, which is then compressed and
transmitted"; and future frames "need to be encoded before the
predicted frames and thus, the encoding order does not necessarily
match the real frame order". Wikipedia's "Inter frame" article
supplies beat 3's mechanics verbatim in substance: the frame is
divided into blocks, the encoder searches a previously encoded
reference frame by block matching (motion estimation), a successful
match is encoded by a motion vector pointing to the matching block,
and "the differences between them… are known as the prediction
error" (the residual) which is transformed and sent; it also
records the fallback the narration states — if block matching
fails, "the encoder would make an exception and send a raw encoding
for that specific block" — and the error-propagation chain: "If the
matched block at the reference frame has also been encoded using
Inter frame prediction, the errors made for its encoding will be
propagated to the next block", which is why a periodic intra frame
is required. Wikipedia's "Video coding" article anchors beat 1:
Motion JPEG "is simply a sequence of individually JPEG-compressed
images", an intra-frame-only approach that is "quick and simple, at
the expense of the encoded video being much larger than a video
coding format supporting Inter frame coding"; and a format "must
support such compression across frames… by copying previously-coded
similar subimages… and adding small differences when necessary".
FLAGGED DISAGREEMENT / OMISSION: Wikipedia's "Inter frame" article
gives P frames as "≈50% when compared to I-frame size" and B frames
as "≈25%"; those ratios are unsourced there and appear in no
primary source checked (ISO/IEC 13818-2 gives only the qualitative
ordering — moderate / more efficient / highest degree of
compression). The narration therefore states only the qualitative
ordering (I largest, B usually smallest) and the ratios are not
used anywhere in the draft. The hybrid design itself — inter-picture
prediction to exploit temporal dependencies, transform coding of
the prediction residual to exploit spatial ones — is stated in
Wiegand et al. 2003 and in Schäfer, Wiegand and Schwarz, "The
emerging H.264/AVC standard", EBU Technical Review, January 2003.
No codec-specific number (block size, reference count, GOP length)
is spoken in this episode, by design; those belong to Episode 78
and later.

Positional correction (Dec 20, 2026, applying the cross-section
consistency pass): the placement note no longer says this
episode sits "in the Image and Video Codecs section… immediately
after Episode 64 (BC7)" — it OPENS the separate Video Codecs
section (Episodes 68–73), immediately after BC6H (Episode 67),
the last of the Image Codecs section; RGBM, OpenEXR and BC6H
intervene between BC7 and this episode. Nothing else was
changed.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 53 to Episode 66; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 66 to Episode 68; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 68 to Episode 77; in-text references updated by topic. No teaching content, facts or hedges changed.
