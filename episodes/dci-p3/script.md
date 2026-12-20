# Episode 14 — What is DCI-P3?
> Numbering: renumbered Dec 20, 2026 (sections refactor) — this is Episode 14 of 40; files/build-tools/sections.json is the authoritative order. Header remarks below date from production and may cite the numbering of their time.


Source: the Doc's "DCI-P3" tab — two sentences only (see source.md).
Narration below is the spoken text (DCI-P3 written out for the TTS
voice; DISPLAY text in panels.py restores the spellings for captions).
Production voice: Rueful Umbrella (avocado_v2:vd2_somber_umbrella),
assembled at atempo 0.92.

Grounding: beats 2–3 paraphrase the two source sentences (plus the D65
white point for Display P3, from the Wikipedia article the tab links —
diagram data only).

POINTER BEAT (Dec 6, 2026, owner decision): a new beat, "Pointer's
gamut" — why is P3's triangle that size? Michael R. Pointer (1980)
measured the colors real surfaces reflect (diffuse reflection); that
measured set is the yardstick every color space gets graded against,
and the beat's own closing line ("So when this episode calls P three
the wide-gamut yardstick, it stands on a measurement") lands on the
ground it lays. Coverage figures are TFTCentral's
calculations from Pointer's data, CIE 1931 xy: Pointer's gamut =
47.9% of all xy chromaticities; coverage OF Pointer's gamut — sRGB /
Rec.709 69.4%, DCI-P3 86.9%, Rec.2020 99.9% (the u'v' figures are a
different diagram's numbers and are never mixed in). The drawn
boundary is Pointer's 32-point xy boundary (Pointer 1980 data, via
the colour library's CCS_POINTER_GAMUT_BOUNDARY). Owner exclusions,
kept out as displays-episode material: the "no 3-real-primary space
reaches 100% of Pointer" point and the optimal-space / Rec.2020-
primaries-from-Pointer story. The old beats 1–4 shifted down one
(takes / clips / frames shifted; the pre-rework backup followed its
take to beat5-pre-rework.bak.mp3). Beat 4 originally cross-referenced the same
manuscript (laser-phosphor projectors / QLED / Dolby Vision mastering);
REWORKED Dec 5, 2026 under the owner's no-front-running rule: those
topics belong to later, unshipped episodes (projectors Ep25, HDR /
Dolby Vision Ep15/Ep19, screens Ep26), so beat 4 now frames P3 only
against triangles the series has already covered — sRGB and Rec. 2020
(Ep10). The pre-rework script is script-pre-rework.bak.md; the old take
is audio-umbrella/beat4-pre-rework.bak.mp3.

OPENING RESTRUCTURE (Dec 6, 2026, owner decision, superseding the
same-day lead-in fix, which he called a mistake): the Pointer beat
originally opened the episode, asking why P3's triangle is that size
before the episode had introduced P3 at all. A spoken lead-in naming
the subject first was tried and rejected. The episode now opens with
the DCI-P3 beat (which introduces the colorspace) and the Pointer
beat chains in second, reverted to its original form — it opens on
the question, "Why is P three's triangle exactly that size?" The
lead-in take and renders are kept as beat1-leadin-rejected.bak /
beat1-leadin.bak.mp4; the Pointer beat's production take is
audio-umbrella/beat2.mp3 (the pre-lead-in take, formerly beat 1).

BEAT-5 CUT (Dec 6, 2026, owner decision): beat 5, "The wide-gamut
yardstick", is REMOVED — "Feels like repetition": with Pointer's
gamut (beat 2) now grading P3 against sRGB / Rec. 2020 inside the
episode, the closing beat recapped ground already covered. The
episode is now 4 beats and ends on beat 4's closing line, "It is
the same P three, and it is not the same picture." The cut beat's
text (all 7 languages), take and clips are preserved in-folder:
beat5-yardstick.bak.md, audio-umbrella/beat5-yardstick.bak.mp3,
beat5-yardstick.bak.mp4, beat5-yardstick-portrait.bak.mp4.

EXPANSION (Nov 26, 2026, owner request: "give more info about DCI-P3 vs
Display P3"): beat 2 expanded and a new beat 3 added, so the comparison
gets real substance. Added facts are the standard DCI-P3 / Display P3
reference values: Display P3 = the same P3 primaries with the D65 white
point and the sRGB transfer curve, introduced by Apple in 2015
(iMac/iPhone), specified in SMPTE EG 432-1; DCI-P3 white point
(0.314, 0.351), gamma 2.6, 48 cd/m² reference, content carried as 12-bit
X′Y′Z′ in a DCP. Per the owner's Ep8 ruling, no coordinate decimals are
recited in the narration — the numbers live on screen in the diagrams
and spec chips.

## Beat 1 — DCI-P3 (clip: beat1.mp4)
"D C I P three is a color gamut born in the cinema. It was introduced in two thousand five by Digital Cinema Initiatives, as part of the D C D M specification that defines how movies are packaged for theatrical distribution. On the chromaticity diagram, its triangle reaches well past s R G B."

## Beat 2 — Pointer's gamut (clip: beat2.mp4)
"Why is P three's triangle exactly that size? It was not picked at random. In nineteen eighty, Michael Pointer measured the colors that real surfaces reflect — paints, fabrics, skin, leaves — under diffuse light. That measured set, Pointer's gamut, fills forty-seven point nine percent of the C I E nineteen thirty-one x y diagram. And ever since, it is the yardstick every color space gets graded against: how much of Pointer's gamut can your triangle cover? s R G B covers sixty-nine point four percent. P three covers eighty-six point nine percent. Rec. twenty twenty covers ninety-nine point nine percent. So when this episode calls P three the wide-gamut yardstick, it stands on a measurement."

## Beat 3 — Display P3 (clip: beat3.mp4)
"Display P three takes those same primaries and repackages them as an ordinary R G B display space. The white point moves to D sixty-five, the standard white of everyday screens, and the transfer curve is the familiar s R G B curve. Apple introduced it in two thousand fifteen, on the iMac and the iPhone, and it is written down as S M P T E E G four three two dash one. When a phone or a monitor brags about P three today, this is the P three it means."

## Beat 4 — Same triangle, different white (clip: beat4.mp4)
"Plot both spaces, and the two triangles land exactly on top of each other — same primaries, same outline. The real differences hide in the fine print. First, the white point. D C I P three aims at a special theater white, noticeably greener than daylight, while Display P three uses plain D sixty-five. Second, the transfer. The cinema version is a pure gamma of two point six, mastered for a dark room at forty-eight candelas per square meter, and films travel inside a D C P as twelve-bit X Y Z. Display P three runs at screen brightness, on the s R G B curve. Confuse the two — grade in one, show it as the other — and the whites shift, and the midtones change contrast. It is the same P three, and it is not the same picture."

## Beat 5 — The wide-gamut yardstick — CUT Dec 6, 2026 (see the
BEAT-5 CUT note above; text preserved in beat5-yardstick.bak.md)
