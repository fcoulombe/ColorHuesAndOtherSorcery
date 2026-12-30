# Source anchors — What is Edge Detection? (Ep107)

Carried from the approved draft's fact record
(files/doc-review/ep107-edge-detection-script-draft-2026-12-20.md).
Wikipedia base: "Edge detection", "Image derivatives",
"Separable filter", "Irwin Sobel", "Canny edge detector".

SOBEL VERIFICATION (Dec 21, 2026, coordinator pre-check, before
production): the draft's Sobel claims were re-verified against
Wikipedia's "Edge detection", "Image derivatives", "Separable
filter", "Irwin Sobel" and "Canny edge detector" articles (the
standalone "Sobel operator" page would not resolve in the browser
tool; its content is mirrored in those articles). CONFIRMED, no
contradiction:
(1) two 3x3 grids; Gx subtracts the left column from the right
column with the middle row counted twice and the center column
zeroed, lights up on vertical edges; Gy is the transposed grid
for horizontal edges;
(2) each grid factors as [1 2 1] smoothing times [-1 0 1] central
difference — separable, cheap two-pass;
(3) purists divide by 8 to restore derivative units, most
software skips it;
(4) magnitude = sqrt(Gx^2+Gy^2), direction = direction of fastest
brightness climb, perpendicular to the edge;
(5) 1968 talk by Irwin Sobel and Gary Feldman at Stanford's
artificial intelligence laboratory (SAIL), never formally
published.

CONVENTION USED ON SCREEN: Wikipedia's "Edge detection" prints
the masks with +1 on the left under its axis convention; the
narration follows the common textbook form (subtract left from
right). The ON-SCREEN grids in make_clips.py match the
NARRATION: Gx = [[-1,0,+1],[-2,0,+2],[-1,0,+1]] (right column
positive), Gy = [[-1,-2,-1],[0,0,0],[+1,+2,+1]] (its transpose).

- Edge definition, threshold failure modes, non-maximum
  suppression / thinning, hysteresis (two-level threshold),
  Canny 1986 as reference detector, and Marr–Hildreth (Laplacian
  of Gaussian zero crossings, today mostly historical) are as in
  "Edge detection", per the draft's Draft facts.
- Withheld from narration (draft's choice, honored): the
  |Gx|+|Gy| magnitude shortcut, Roberts cross, Scharr operator,
  Prewitt's date, Canny's stronger "state-of-the-art" wording
  (narration softens to "reference implementation").
