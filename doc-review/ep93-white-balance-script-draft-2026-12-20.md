# Episode 57 — What is White Balance? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Written Dec 20,
2026 as the closing episode of the Photography and Cameras
section (decision record: optics-light-split-plan-2026-12-20.md).

Placement: Episode 57, closing Cameras
(52–57), after "What is Contrast?" (56). Exposure decided
how much light the camera keeps; the F number decided how it
is gathered; contrast named the ratio the light arrived
carrying; this episode decides what color the light is
allowed to have been — the most color-critical operation a
camera performs, and the section's natural close.

Continuity: the produced Optics and Lenses episode (44)
introduced white balance in one beat — light is not all the
same color, sunlight reads as white, household light runs
warm, and the goal is to interpret the signal so skin looks
natural, with mood as the creative exception. This episode
treats that gist as given and teaches everything underneath
it: the Kelvin scale and where it comes from, chromatic
adaptation (why the eye never notices the problem), the
channel-gain mechanism, automatic white balance and its
assumptions, mixed light, and where the decision lives in
film versus raw versus JPEG. Nothing in Episode 44's beat is
restated beyond recognition. Backward references only:
D sixty-five and the standard illuminants of the Fundamentals
and SDR episodes precede this one and are not re-taught; the
narration names daylight's neutrality without re-deriving it.

Spoken-text rules applied: plain speakable narration, series
tone. Temperatures are spoken as words ("three thousand two
hundred kelvin"); the unit is "kelvin," never "degrees
kelvin." Narration as drafted: 800 words, ≈5:23 at the
series' measured pace. Beat headers below are planning aids
for this draft only — they never reach the screen.

Factual base: the Wikipedia articles "Color balance" (white
balance as the global adjustment of the intensities of the
colors — typically the red, green and blue primaries — to
render neutral colors correctly; the camera's estimation of
the illuminant and the per-channel correction) and "Color
temperature" (the black-body origin of the scale; correlated
color temperature for sources that are not black bodies; the
table of common sources), with the gray-world assumption
from the color-constancy literature as carried in "Color
balance." The Camera chapter of the owner's manuscript
scoped this episode (White Balance, via the Color balance
article); the drafting follows the articles, not the
chapter's pasted text. Checked live Dec 20, 2026;
disagreements and withheld claims are in the Draft facts.

## Beat 1 — Light Has a Temperature, and the Scale Runs Backwards (clip: beat1.mp4)
"Heat a block of material that absorbs everything, and it glows: dull red, then orange, then yellow-white, white, blue-white. Physicists call it a black body; because its glow depends on temperature alone, its color can be named by that temperature, in kelvin — and that naming became photography's ruler for the color of light itself. A candle flame glows at under two thousand kelvin. A household bulb sits around two thousand seven hundred; a studio tungsten lamp at three thousand two hundred. Daylight at noon is near five thousand six hundred, an overcast sky nearer six thousand five hundred, and open shade higher yet. Notice the trap in the scale: the light we call warm — candlelight, lamplight — is the cold light on the ruler, and the light we call cool, the blue of shade, is the hottest. Warm and cool describe the room; kelvin describes the furnace that would match it. Lamps that are not hot metal — fluorescent tubes, L E Ds — get a correlated color temperature instead: the black-body temperature their color most resembles, with a green-to-magenta tint the number cannot say."

## Beat 2 — Your Eye Cheats, and the Sensor Refuses To (clip: beat2.mp4)
"So: if lamplight is that orange, why does a white page look white under it? Because your visual system cheats, continuously and well. It estimates the color of the light falling on the scene and discounts it — turns down the orange, rebalances the world — so that objects keep the colors you know them by. The trick is called chromatic adaptation, and it is why you never notice walking from daylight into a lamplit room, though the light on your retina has changed beyond recognition. A camera sensor has no such reflex. It counts photons through red, green and blue filters and reports what actually arrived, cast included. Photograph that white page under the household bulb with the camera set for daylight, and the file says the page is orange — because, at the sensor, it was. White balance is the camera's substitute for the adaptation your brain performs for free: an estimate of the light's color, and a correction that removes it, so that things neutral in the world come out neutral in the file. Everything else here is how the estimate is made, and the interesting ways it fails."

## Beat 3 — The Correction Is Three Volume Knobs (clip: beat3.mp4)
"The correction itself is almost disappointingly simple. Warm light drives the red channel hard and starves the blue; the fix is gains — green as the reference, blue multiplied up, red down — until a neutral surface returns equal values in all three. Three volume knobs, set once for the whole picture. The craft is in the estimating. A camera on automatic white balance must guess the light's color from the picture alone, and its founding bet is the gray world assumption: a whole scene's colors, averaged, should come out gray — so whatever tint the average has must be the light's, and can be divided away. The bet wins surprisingly often, and its failures are a catalogue of good photographs: fill the frame with green lawn, and the camera, certain the world cannot average green, drags the grass toward gray and pushes skin the opposite way. Or the failure no single setting can fix: mixed light. Stand a subject between a tungsten lamp and a window — two colors of light in one frame, and one pair of gains can neutralize either, never both. The professional's gray card, held up in the scene's own light, exists to end the guessing: measure the light, do not infer it."

## Beat 4 — Where the Decision Lives: Film, Raw, and the Right to Change Your Mind (clip: beat4.mp4)
"Film had no knobs to turn after the fact, so the decision lived in the material. Color film came in two balances — daylight and tungsten — and choosing wrong meant living with the cast, or fighting it with a colored gel over the lens that did physically what the gains now do arithmetically. Digital capture moved the decision, and where it lands depends on the file. In a raw file, white balance is not applied to the data at all: it is written down as a note — this is what the light was estimated to be — and the gains are applied later, at conversion, by software that can re-decide freely. In a J P E G, the camera applies the gains before saving; the correction is baked into the pixels, and a badly balanced J P E G can be nudged, never truly re-decided. Which leaves the last word: neutrality is a target, not a law. Set the balance for the window light and let the lamplight go theatrical orange. Keep a sunset's fire instead of correcting it away. White balance is the camera admitting that color is an interpretation — and handing it to you. That closes the capture side of the series: light steered, counted, and finally interpreted."

---

Draft facts, for the record: Wikipedia base — "Color
temperature" (the color temperature of a light source is the
temperature of an ideal black-body radiator that radiates
light of comparable hue; as temperature rises the glow runs
red, orange, white, blue-white; sources that are not black
bodies take a correlated color temperature, the temperature
of the black body they most closely resemble, located
against the Planckian locus; the article's table of common
sources: candle flame ≈ 1,850 K, standard incandescent bulb
≈ 2,400 K, warm-white lamps ≈ 3,000 K, electronic flash
≈ 5,500 K, overcast daylight ≈ 6,500 K). "Color balance"
(white balance / color balance as the global adjustment of
the intensities of the colors, typically red, green and
blue, with the goal of rendering neutral colors — white,
gray — correctly; the camera estimates the illuminant's
color and applies per-channel correction; automatic white
balance algorithms rest on assumptions about the scene, the
gray world assumption being the canonical one — the average
of a scene's colors is neutral — with gains conventionally
computed against the green channel). Chromatic adaptation /
color constancy (the visual system discounts the illuminant
so object colors remain stable across lighting changes) is
the account in "Color balance" and "Chromatic adaptation";
beat 2's "estimates and discounts" is that account in plain
words. The film-era facts in beat 4 (daylight- and tungsten-
balanced emulsions; correction by filter/gel) and the raw
facts (white balance recorded as metadata in a raw file,
the gains applied at conversion and re-choosable; JPEG
applies them at capture) are the standard account in "Color
balance" § White balance in digital cameras and "Raw image
format." The gray card sentence is practice, consistent with
the gray-world framing (a measured neutral replaces the
assumed one).

Disagreements and loose ends, flagged rather than resolved:
(1) **Household-bulb kelvin.** Sources spread: Wikipedia's
table puts a standard incandescent bulb at ≈2,400 K and
warm-white lamps at ≈3,000 K; photographic sources commonly
quote 2,700 K for household bulbs and 3,200 K for studio
tungsten. The narration's "around two thousand seven
hundred" for the household bulb sits mid-range, and the
3,200 K studio figure is the industry-standard photoflood/
studio value; production should keep both as approximations
on screen ("≈2,700 K", "≈3,200 K") rather than constants.
(2) **Candle flame** appears at 1,850 K in Wikipedia's table
and ≈1,900 K in secondary sources; the narration's "under
two thousand kelvin" is deliberately outside the dispute.
(3) **Daylight's number.** Noon daylight is quoted from
5,500 K to 6,500 K depending on whether the reference is
direct sun (≈5,600 K in several sources, the narration's
figure) or the D sixty-five standard illuminant of the
earlier episodes (6,500 K nominal); the narration assigns
6,500 to the overcast sky, which both traditions support,
and keeps noon at "near five thousand six hundred" —
production should not "correct" this to D65, since the two
numbers name different lights. (4) **Withheld claims:**
mireds (the reciprocal-megakelvin scale on which equal
steps look equal — the photographer's working unit for
filters; cut for scope, and it is the first thing to restore
if the owner wants more technical depth here); the
green–magenta tint axis gets one clause in beat 1 ("a
green-to-magenta tint left over") without its name or its
correction filters; the Shirley card history of print
balancing (real and relevant to whose skin counted as
neutral — a serious topic that deserves its own treatment
rather than a clause, and is flagged here as the draft's
most deliberate omission); learned/computational AWB
(FFCC and successors) — the gray-world account is the
canonical teaching model, and the draft says "founding bet"
rather than claiming it is the only algorithm in modern
cameras.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 33 to Episode 46; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 46 to Episode 48; its placement line (which wrongly had it follow F-Number directly) is corrected — it now follows Contrast (47) and closes the six-episode Photography and Cameras section (43–48); in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 48 to Episode 57; in-text references updated by topic. No teaching content, facts or hedges changed.
