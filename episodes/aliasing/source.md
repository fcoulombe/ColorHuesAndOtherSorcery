# Source anchors — What is Aliasing? (Ep99)

Carried from the approved draft's fact record
(files/doc-review/ep99-aliasing-script-draft-2026-12-20.md).

Base: Wikipedia "Aliasing" (spatial and temporal aliasing,
the moiré and wagon-wheel examples, the identical-samples
account of why aliases occur), with "Nyquist frequency" and
the Nyquist–Shannon sampling theorem behind beat 4's
two-samples-per-wiggle rule. Checked Dec 20, 2026.

- The Nyquist frequency is half the sampling rate; sampling
  above twice the highest frequency present is the necessary
  and sufficient condition for the lowest alias to be the true
  signal. The narration keeps the rule at the level of the
  criterion and does not litigate the boundary case (a
  component exactly AT the Nyquist frequency).
- f_s/2 is the article's "folding frequency," the axis the
  spectrum folds around — beat 3's "the spectrum folds over
  on itself."
- Beat 4's audio sentence generalises the article's example
  (music sampled at 32,000 Hz aliases everything at or above
  16,000 Hz; an anti-aliasing filter removes components above
  Nyquist before sampling) to the familiar just-over-twice-
  the-highest-audible-pitch practice.
- Real signals have no upper bound on frequency content, so
  some aliasing always occurs — beat 4's "a hard edge carries
  detail at every scale, finer without limit."
- NOT followed: the base article's loose sentence calling
  temporal anti-aliasing "a special case of MSAA." The
  "Temporal anti-aliasing" article and Yang, Liu & Salvi 2020
  define the modern technique as temporally-amortized
  SUPERsampling. This episode says nothing that depends on
  the point; Ep103 follows the TAA article's definition.
- Crawling and shimmer (beat 2) are framed as spatial
  aliasing re-sampled frame to frame — the standard account;
  the narration's "motion animates the old one" is a
  plain-words bridge, not a third claim.
- "Twenty-four times a second" is the standard sound-film
  frame rate, used generically as in the article.
- Withheld per the draft: the radio-engineering origin of
  the term and the Tukey–Hamming 1949 memorandum; prealiasing
  vs postaliasing.
