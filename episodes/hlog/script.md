# Episode 17 — What is HLOG?
> Numbering: renumbered Dec 20, 2026 (sections refactor) — this is Episode 17 of 40; files/build-tools/sections.json is the authoritative order. Header remarks below date from production and may cite the numbering of their time.


Displayed as Episode 17. HDR-arc episode (owner direction, Dec 3, 2026:
"an episode to take apart pq, then log, then dolby vision" — this is the
"log" episode, HLG / Hybrid Log-Gamma), sitting after Episode 16 (What
is PQ?), and before HDR10/HDR10+ (18), Dolby Vision (19) and the RGBM and BC6H pair
(Episodes 22–23). 29-episode order, Dec 4, 2026. Script is the
owner-approved draft of Dec 3, 2026
(files/doc-review/ep18-hlog-script-draft-2026-12-03.md), used verbatim;
production approved by the owner Dec 4, 2026. Narration 609 words,
4 beats, assembled at atempo 0.92. "H L G", "P Q", "B B C", "N H K",
"S D R", "H D R" and "O O T F" are letter-spaced for the TTS voice;
panels.py carries the display version for captions (HLG / PQ / BBC /
NHK / SDR / HDR / OOTF / BT.2100 / BT.2020). The title spelling
"HLOG" is the owner's, set Dec 3, 2026, and belongs to the title and
on-screen text; the narration speaks the letters "H L G". The curve's
constants and the OOTF formula are carried by the on-screen text in
the clips only; they are never spoken. Spoken anchors: HLG is
scene-referred and relative where PQ is absolute; it carries no
metadata at all; its lower half is the SDR gamma curve and its upper
half is logarithmic, joined at a knee about halfway up the signal.

## Beat 1 — The other transfer function (clip: beat1.mp4)
"Last episode took apart P Q, one of the two transfer functions B T twenty-one hundred standardizes. This is the other one. H L G — Hybrid Log-Gamma — was developed jointly by the B B C and N H K, and it was shaped by a problem P Q never had to solve: live broadcast. A broadcaster sends one signal, once, to every screen in the country. There is no mastering session where the programme gets graded shot by shot. There may be no metadata worth trusting. And most of the audience is still watching on ordinary S D R sets. Whatever the H D R signal is, it has to survive all of that. H L G is what you get when those are the constraints. It is the broadcast answer to the same question P Q answers for mastered content. Like P Q, it pairs B T twenty twenty primaries with ten-bit depth — the package around the curve is much the same. Only the curve's philosophy differs."

## Beat 2 — The hybrid curve (clip: beat2.mp4)
"The name is the recipe. Hybrid: two curves in one. The lower half of the signal follows the familiar gamma curve — the same shape S D R has always used, the shape every ordinary display already speaks. Then, at a knee about halfway up the signal, the curve hands over to a logarithm. The bright half is log: each doubling of light takes the same step of signal, so a large highlight range compresses into the top half of the code space without crushing. Gamma where S D R lives. Log where the H D R headroom is. And because the dark half follows the same kind of gamma curve S D R cameras have always used, an S D R display that understands the Rec. twenty twenty container can still show a watchable picture: it reads the signal as an ordinary picture, with the highlights compressed by the log segment instead of clipped."

## Beat 3 — Scene-referred, no metadata (clip: beat3.mp4)
"H L G is scene-referred, and relative — like gamma, and unlike P Q. A code value in H L G is not a number of nits. It is a position in the scene's own range, produced against a nominal reference, and the display stretches it to whatever peak that display actually has. The display does the last step itself, through the opto-optical transfer function — the O O T F — whose system gamma grows with the display's peak brightness, so a brighter screen renders the same signal with more contrast. And there is no metadata. Not per-scene, not static — none. One production, every receiver, no negotiation. P Q formats lean on metadata to negotiate with the display. H L G cannot: a live signal has to stand entirely on its own, so the format carries nothing but the picture."

## Beat 4 — Two siblings, two problems (clip: beat4.mp4)
"So B T twenty-one hundred's two transfer functions are not rivals. They are answers to two different delivery problems. P Q is absolute and display-referred, built for mastered content — films and streaming — where a colourist fixes the scale and metadata can ride along to describe it. H L G is relative and scene-referred, built for live broadcast, where one signal has to be its own instructions and still land acceptably on every screen it meets. The trade is real, and worth stating plainly. The S D R viewer of an H L G broadcast sees a decent picture — not the picture a dedicated S D R grade would have given them. And the H D R viewer is trusting the display's choices more than P Q ever asks them to. Neither curve is the better one. Each is the right shape for the pipe it has to travel down."
