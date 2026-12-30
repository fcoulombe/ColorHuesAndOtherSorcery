# Source anchors — What is Porter-Duff? (Ep60)

Carried from the approved draft's fact record
(files/doc-review/ep60-porter-duff-script-draft-2026-12-20.md).
There is NO standalone Wikipedia article for this episode
(Dec 20, 2026 Wikipedia mapping, gap 3). The base text is
"Alpha compositing", § Description (fetched Dec 20, 2026);
the GOVERNING PRIMARY is Porter & Duff 1984.

- Porter, Thomas; Duff, Tom (July 1984). "Compositing
  digital images", SIGGRAPH '84, pp. 253–259,
  doi:10.1145/800031.808606 — the four-region geometric
  construction (two pixels' coverages overlaid: only-front,
  only-back, both, neither; every operator is a decision
  about those regions), the operator definitions, and plus.
- Over: αo = αa + αb(1−αa); color accumulated as
  Ca·αa + Cb·αb(1−αa) and divided by αo. "The over operator
  is, in effect, the normal painting operation." Over
  chains: combine the top pair, then go over the next.
- In, out, atop, xor (and the reverse operators rover, rin,
  rout, ratop) are defined "from a consideration of choices
  in blending the colors of two pixels when their coverage
  is, conceptually, overlaid". Out's full name is "held out
  by", from holdout matting. In and out are the alpha
  equivalent of clipping; they use only the second image's
  alpha and ignore its color. Plus defines additive
  blending.
- Wallace 1981 (doi:10.1145/800224.806813) derived the same
  over from a physical model — recorded in Ep58's facts,
  not re-argued here.
- PRODUCTION RULES from the draft's flags: the operator
  COUNT is withheld — the article names ten, the paper's
  full table is often quoted as twelve (counting source,
  destination, clear); never print or say a total. "Xor" is
  spoken expanded ("an exclusive-or, run on coverage") on
  first use. Plus adds coverage to coverage (αa + αb;
  clamping in 8-bit practice is bookkeeping and stays out
  of the narration and off the diagrams' claims).
