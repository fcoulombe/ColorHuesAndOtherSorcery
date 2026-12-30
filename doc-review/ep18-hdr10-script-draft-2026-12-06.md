# Episode 18 — What is HDR10 and HDR10+? — SCRIPT DRAFT (Dec 6, 2026)

DRAFT for the owner's approval. Not yet produced: no episode folder,
no narration recorded, no clips built. Written Dec 6, 2026 to the
owner's direction of the same day: the series was missing an episode
on HDR10 and HDR10+ — the two formats the HDR episode (Ep15) surveyed
in a single beat and the Dolby Vision episode leans on as its open
rival. The owner's spec fixes the three topics, in order: a quick
history of the two formats; the metadata, and how it gets integrated
into the calculation; then dynamic metadata.

Placement: Episode 18, between Episode 17 (What is HLOG?) and
Episode 19 (What is Dolby Vision?). 30-episode order, Dec 6, 2026 —
inserting this episode moved Dolby Vision to 19, the swapchain
episode to 20, and everything after it down one. The placement is
the design: PQ and HLG have had their episodes, the two open formats
built on PQ get theirs, and Dolby Vision closes the arc next — the
narration's only reference to it is the closing line's pointer.

Continuity: the HDR episode's beat 5 already introduced static vs
dynamic metadata in one beat ("Useful, but fixed"); this episode is
the deep dive, the same survey-then-depth pattern PQ, HLG and Dolby
Vision each followed. Nothing from the HLOG episode needs re-teaching
— HLG's answer to the same problem was "no metadata at all," and this
episode is the opposite answer. The Dolby Vision episode's beat 3
calls HDR10+ "open, royalty-free" and says it was "met briefly back
in the H D R episode" — both stay true, and its trims beat now has
this episode's tone-mapping mechanics underneath it instead of only
the HDR episode's single beat. No episode number is spoken anywhere
in the narration.

Spoken-text rules applied: plain speakable narration, series tone.
"H D R ten" and "H D R ten plus" are spelled for the voice;
standards are spoken as in the HDR episode ("S T twenty eighty-six",
"Max C L L", "Max F A L L") and "S T twenty ninety-four forty" for
ST 2094-40. The standard numbers and metadata field names are also
carried by on-screen chips, noted per beat below. Narration as
drafted: 721 words, ≈4:50 at the series' measured pace. Beat
headers below are planning aids for this draft only — they never
reach the screen; the on-screen subsection titles are proposed in
each beat's visual note.

## Beat 1 — A quick history: the open baseline (clip: beat1.mp4)
"The H D R episode left two names sharing a single beat: H D R ten and H D R ten plus. This episode gives them their own. Start with H D R ten. In twenty fifteen, the Consumer Technology Association announced it — not a new technology, but a profile: a fixed recipe assembled from parts this series has already met. The P Q curve, S T twenty eighty-four, from the P Q episode. Rec. twenty twenty color. Ten bits. And one new ingredient: metadata — a small block of numbers that travels with the picture and describes it. The recipe was open, and free for anyone to build to. It became the floor of the whole industry: the baseline format on every Ultra H D Blu-ray, and the one H D R format every H D R display is expected to play. Whatever else a screen supports, it supports this."

Visual: a short timeline assembles — twenty fourteen marked as the year a proprietary format reached the market first (no name spoken or shown; the next episode owns it), then twenty fifteen lights up. Under the year, the recipe builds piece by piece, each part animating in from the episode that taught it: the PQ curve draws itself, the Rec. 2020 triangle lands inside the chromaticity diagram, a ten-step bit ramp fills in, and finally a small metadata block docks onto the side of the picture frame. The four parts lock together into one badge. The view widens: the badge repeats across a row of screens and a disc case — the same badge on all of them. On-screen text: HDR10 (2015) = PQ + Rec. 2020 + 10-bit + static metadata; mandatory baseline on Ultra HD Blu-ray. Standard-name chips: ST 2084 at its spoken mention; CTA-861.3 shown (not spoken) beside the association's name. On-screen title: "The open baseline".

## Beat 2 — The metadata, inside the calculation (clip: beat2.mp4)
"The new ingredient is the metadata, so take it apart. It comes in two parts. The first, standardised as S T twenty eighty-six, describes the mastering display — the screen the film was finished on: its red, green and blue primaries, its white point, and the brightest and darkest light it could show. The second part describes the film itself: Max C L L, the single brightest pixel anywhere in it, and Max F A L L, the brightest frame average in it. Now the key point: none of this touches the pixels. A P Q picture is absolute — every value is a real brightness, up to ten thousand nits. Your television almost certainly cannot reach the brightness the master used, so before it can show anything, it has to re-plan the picture for its own, smaller range. That re-planning is tone mapping, and the metadata is its input. Knowing where the mastering display topped out, and where the film itself actually tops out, the television draws its curve between those numbers and its own peak: faithful where it can be, rolling off smoothly where it cannot. Without the metadata, it would be guessing — clipping everything above its own peak, or squashing the whole picture down and making everything dim. The metadata changes no pixel. It steers the calculation every pixel passes through."

Visual: the metadata block from beat 1 opens up into its two labelled parts, the field names appearing as they are spoken: primaries, white point, maximum and minimum luminance on the mastering-display side; the film side scans a strip of frames and pins its two numbers — the brightest single pixel flashes, then the brightest frame's average glows. Then the calculation itself, animated: a PQ ramp decodes into a bar of absolute light running up to the mastering peak; beside it, a smaller bar marks the television's own peak. A tone curve draws itself between the two endpoints — straight and faithful through the lower range, bending into a smooth rolloff near the top — and a gradient of picture values flows through the curve and lands compressed on the smaller bar. The metadata values feeding the curve's endpoints stay lit while it draws. Then the metadata block is switched off and the curve is redrawn twice, badly: once as a hard clip at the television's peak (highlights flattening to white), once as a uniform squash (the whole gradient visibly dimming). The metadata switches back on; the planned curve returns. On-screen text: the pixels never change — the metadata sets the endpoints of the tone curve. Standard-name chips: ST 2086, MaxCLL, MaxFALL at their spoken mentions. On-screen title: "Metadata steers the curve".

## Beat 3 — Dynamic metadata (clip: beat3.mp4)
"But one description has to serve the whole film, and films are not uniform. Picture a film mastered at four thousand nits for the sake of one explosion, and otherwise lit by candlelight. The static curve is planned around the explosion. Scene after scene of candlelight is then squeezed into the bottom of a range it never uses — dimmer and flatter than it was mastered. The description is true. It is just true about the wrong scene. In twenty seventeen, Samsung, Panasonic and Twentieth Century Fox formed an alliance around the fix: H D R ten plus, its dynamic metadata standardised as S T twenty ninety-four forty — open and royalty-free, like H D R ten itself. The fix is to stop describing the film once, and start describing it scene by scene. At mastering, every scene is measured and given metadata of its own: its brightest pixel, its average brightness, how its light is spread between dark and bright, and parameters for the tone curve itself. The metadata now updates at every cut, and the display re-draws its curve for the scene it is actually showing. The candlelit scene is planned as a candlelit scene. The explosion is planned as an explosion."

Visual: a film strip runs across the screen — dark candlelit scenes, one brilliant explosion frame near the end. Above the whole strip, one fixed tone curve is drawn, its top endpoint pinned by the explosion; the candlelit scenes pass through it and come out visibly squeezed into the strip's bottom range, their gradients flattened. The alliance year, twenty seventeen, marks the change: the single metadata block dissolves and re-forms as a small block riding on every scene boundary. At each cut the block for the new scene drops in — its own peak, average and spread lighting up — and the tone curve above re-draws itself to fit that scene alone; the candlelit scenes now open out to their proper range, and when the explosion arrives, its curve re-draws again, taller. On-screen text: per-scene metadata = scene peak + average + distribution + tone-curve parameters, authored at mastering. Standard-name chip: ST 2094-40 at its spoken mention. On-screen title: "Scene by scene".

## Beat 4 — The layer you can ignore (clip: beat4.mp4)
"And here is the part that let it spread: H D R ten plus is H D R ten, plus a layer. Underneath the dynamic metadata sits the same P Q picture, carrying the same static metadata as always. A display that only speaks H D R ten never sees the extra layer at all. It reads the static numbers and tone-maps the way it always did — the same stream plays, correctly, on the older screen. A display that speaks H D R ten plus reads the layer too, and re-plans at every scene. Nothing about the picture changed. What changed is how much of the plan travels with it: one description for the whole film, or a fresh one at every cut. One dynamic-metadata system remains — the one that came before all of this, and the one that is not open. That is the next episode."

Visual: one stream splits toward two televisions side by side. The stream is drawn as the picture with two envelopes riding on it: the static metadata block, and the thinner dynamic layer beneath it. At the first television, labelled H D R ten, the dynamic layer greys out and falls away unopened while the static block is read and a single fixed curve draws above the screen; the film plays. At the second, labelled H D R ten plus, both envelopes open, and the curve above that screen re-draws at every cut of the same film playing in sync. The two screens hold the same scene at the same moment — the same picture, two readings — then the view settles on the pair as the closing line lands. On-screen text: HDR10 displays ignore the dynamic layer and use the static fallback. No new chips. On-screen title: "An extra layer".

---

Draft facts, for the record: HDR10 (formally the HDR10 Media
Profile) was announced on August 27, 2015, by the Consumer
Electronics Association; its static-metadata carriage is defined in
CTA-861.3 ("HDR Static Metadata Extensions," published as CEA-861.3
at the time). The profile fixes the recipe the narration lists:
SMPTE ST 2084 (PQ) transfer function, BT.2020 primaries, 10-bit
depth, and static metadata. SMPTE standardised the Mastering
Display Color Volume metadata as ST 2086 in October 2014; it
carries the mastering display's primaries (chromaticities), white
point, and maximum and minimum luminance. MaxCLL (Maximum Content
Light Level — the brightest pixel in the content) and MaxFALL
(Maximum Frame-Average Light Level — the highest frame average) are
defined in CTA-861.3 and the Blu-ray specifications, not inside
ST 2086 itself; the narration keeps them as "the second part,"
matching the HDR episode's beat 5, which introduced the same split.
HDR10 is the mandatory baseline HDR format on Ultra HD Blu-ray and
is supported by effectively every HDR display, as the narration
says. Tone mapping: PQ code values decode to absolute luminance
(up to 10,000 nits); a display whose peak and gamut are smaller
than the master's must map the content's range onto its own, and
the static metadata supplies the source endpoints for that mapping
(the mastering display's volume and the content's actual peaks) —
the encoded pixels are never modified, which is the "integrated
into the calculation" mechanic beats 2 and 4 state. HDR10+ was
announced on April 20, 2017, by Samsung (with Amazon Video); on
August 28, 2017, Samsung, Panasonic and 20th Century Fox formed
HDR10+ Technologies LLC to run it as an open, royalty-free platform
(a nominal administrative fee applies to certification; there is no
per-unit royalty — consistent with the Dolby Vision episode's
"open, royalty-free" line). Its dynamic metadata is standardised as
SMPTE ST 2094-40. Per scene (the metadata can change as often as
every frame), it carries the scene's maximum and average luminance,
the distribution of its brightness values, and tone-curve
parameters (a knee point and curve anchors), authored at mastering;
the display generates its tone curve for each scene from those
values. Backward compatibility: the HDR10+ stream is an HDR10 base
(the same PQ picture and static metadata) plus the dynamic metadata
carried as user data alongside it; an HDR10-only display ignores
that data and tone-maps from the static metadata, as beat 4 says.
Two nuances flagged, neither changing the narration: (1) the
announcing body in August 2015 was still named the Consumer
Electronics Association — it became the Consumer Technology
Association shortly after; the narration uses the current name, as
the owner's brief did. (2) The owner's brief attributes HDR10+ to
the three-company alliance in 2017; precisely, Samsung announced
the technology in April 2017 and the alliance formed that August —
the narration's "in twenty seventeen, Samsung, Panasonic and
Twentieth Century Fox formed an alliance around the fix" is
accurate as spoken. No other fact in the draft failed verification.
