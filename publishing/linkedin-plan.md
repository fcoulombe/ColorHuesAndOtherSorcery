# LinkedIn plan — Color, Hues, And Other Sorcery

Prepared Nov 30, 2026 (publishing chat). Status: LAUNCH POST POSTED
Nov 30, 2026 — LIVE on the owner’s personal profile:
https://www.linkedin.com/feed/update/urn:li:activity:7533210820072366081/
Native Ep1 landscape video with the approved launch text, plus both
owner adds applied: the show cover art (files/cover-original.png) set as
the video’s custom thumbnail, and the "YouTube channel:
https://www.youtube.com/channel/UCFpOE1dInU0ZuboeaW1r-zQ" line added after the
Facebook Page line. Audience Anyone/Global, no hashtags.
Catch-up pace settled: 2 episode posts/week to Ep6, then weekly in sync.
Episode 2 post: originally POSTED Nov 30, 2026 (landscape, moved up
from the proposed Dec 1 slot at the owner’s direction) — that post was
DELETED Dec 2, 2026 at the owner’s direction (it had gone up
back-to-back with the Ep1 launch post and drawn very little traffic);
the old URL
https://www.linkedin.com/feed/update/urn:li:activity:7533216642244456448/
is DEAD. Ep2 was REPOSTED Dec 2, 2026 in PORTRAIT — LIVE:
https://www.linkedin.com/feed/update/urn:li:activity:7534052176181223424/
(native portrait video, latest Nov 30 white-text build verified from
the Mac first, portrait intro-card as the custom thumbnail, same draft
text). Remaining catch-up stands: Ep4 Tue Dec 8,
Ep5 Thu Dec 10, Ep6 Tue Dec 15, 2026 (~9 AM Toronto).
Ep3 UPDATE Dec 2, 2026: NOT posted. A draft saved earlier on Dec 2
(portrait cut, for an iOS rendering preview) was DISCARDED Dec 2 in
the process of reposting Ep2 (LinkedIn keeps one draft per browser;
the owner was informed beforehand). Ep3 remains unposted; its draft
text, video and thumbnail are all preserved on our side if a new
draft is wanted.

FORMAT DECISION Dec 2, 2026 (owner, after seeing the Ep2 portrait
repost live): portrait is "way better for LinkedIn" — LinkedIn episode
posts go PORTRAIT from now on, superseding the earlier landscape
default (the Ep1 launch post and the original Ep2 post were
landscape). The remaining catch-up posts (Ep3 next, then Ep4–Ep6) and
future episode posts use each episode's portrait cut with its
portrait intro-card thumbnail.

Format per post: native video upload (the episode's portrait cut),
short professional hook, YouTube + Facebook Reel links in the post body.

LINKEDIN SAFE-ZONE STANDARD (Dec 10, 2026, owner defect report on the
live Ep3 post): LinkedIn's mobile full-screen video feed COVER-FITS a
9:16 video to the phone screen, which is taller than 9:16 — a 19.5:9
phone shows the centre 82% of the width, a 20:9 phone the centre 80% —
cropping the sides, and overlays a header (top ~11% of height), a
right reaction rail and the author/post text (bottom ~13%). Our
portrait diagrams span the full 720 width (Ep3 ink runs x=32→705,
some frames edge to edge), so the crop cut diagram text mid-word.
In-feed inline play is NOT cropped; the loss is in the full-screen
feed. LinkedIn copies therefore get a padded master — any cover-crop
then eats only padding, and the content also clears the header and
bottom-text overlays. Frame-verified on Ep3 (simulated 20:9 crop:
current master loses "Peo—" / "—achine coordinates"; padded master
keeps every label). The series masters are unchanged; the pad is a
post-prep derivation (ffmpeg scale+pad, audio copied), and the same
copy serves Facebook Reels (same crop geometry — see Context.md,
"Platform safe zones").

RECIPE — PER-EPISODE FIT (owner decision Dec 12, 2026, superseding
the fixed 78% below): the owner found the fixed 78% pad's text "kinda
hard to read" and approved tailoring the pad per episode —
readability first. For each episode: (1) measure the widest diagram/
text ink across the portrait body (photographic full-bleed frames
excluded); (2) use the LARGEST scale that keeps that ink inside the
80% window (x 72–648 on a 720 canvas) with a few px of margin, with
78% as the floor for edge-to-edge episodes; (3) render on a
1080×1920 canvas (geometry ×1.5, top offset 180 px) with lanczos
scaling and a mild unsharp pass, CRF 16, so the platform transcode
gets a high-res master. Worked example — Ep3: widest ink x 23–703 →
83% fit (content 896×1592 at offset 88,180 on the 1080 canvas);
measured +38% small-print sharpness at phone-display size vs the
fixed 78% pad. Fixed-78% reference (still the floor): content
562×999 at offset 79,120 on 720×1280 —
ffmpeg: -vf "scale=562:999,pad=720:1280:79:120:black".

## Launch post (draft, owner to edit/approve)

I've spent my career as a graphics engineer — games, film, VFX, aerospace,
VR and AR. A few years ago I jammed my foot in the color science rabbit
hole, and it turned into a passion.

So I built the thing I wished existed: Color, Hues, And Other Sorcery — a
17-episode mini-series explaining the science of color for computer
graphics, one idea per ~3-minute episode. Color models, color spaces,
dynamic range, HDR, displays, all the way to how paint works.

Six episodes are out now, a new one every week.

How it was built: it's a one-person, AI-assisted production. I wrote the
manuscript. Every diagram is generated programmatically and animated — no
stock footage. The music is synthesized in code. The narration is
AI-voiced, and the episodes are now dubbed in French, Spanish, Italian,
Portuguese and Chinese. I review everything frame by frame, and when
something's wrong, it gets fixed at the source and rebuilt.

Full disclosure: these were made using LLMs, and there's a chance some
slop leaked in beyond my own range of knowledge. Corrections are
genuinely welcome — that's half the point.

Start with Episode 1, "Colors are complicated" 👇
[native video: Ep1 landscape]
Playlist: https://www.youtube.com/playlist?list=PLWO5bX6m1JgA
Facebook Page: https://www.facebook.com/ColorHuesAndOtherSorcery
YouTube channel: https://www.youtube.com/channel/UCFpOE1dInU0ZuboeaW1r-zQ

## Episode posts (drafts — one per episode, in launch order)

### Ep1 — Colors are complicated
"The Dress" broke the internet because it exposed something most of us in
graphics quietly ignore: color is not a property of an object. It's a
percept, built by your visual system — and it changes with context,
lighting, and the person looking.

Episode 1 of my series is the foundation everything else stands on.
YouTube: https://youtu.be/g0G6TMS8vZI (replaced Dec 28, 2026 in the hue-v2 wave; KcWKO7TU578 deleted — never link it)
Facebook: https://www.facebook.com/reel/2172412500338808
YouTube channel: https://www.youtube.com/channel/UCFpOE1dInU0ZuboeaW1r-zQ

### Ep2 — What is a Color Model?
STATUS Dec 2, 2026: REPOSTED in PORTRAIT Dec 2, 2026 — LIVE:
https://www.linkedin.com/feed/update/urn:li:activity:7534052176181223424/
The original Nov 30, 2026 landscape post was DELETED Dec 2, 2026 at
the owner’s direction; its URL
https://www.linkedin.com/feed/update/urn:li:activity:7533216642244456448/
is dead — do not use it.
RGB and CMYK aren't colors. They're coordinate systems — ways of naming
colors with numbers. Mixing light (additive) and mixing ink
(subtractive) follow opposite rules, and confusing the two is behind a
lot of "why does the print look wrong?" bugs.

Episode 2: https://youtu.be/Ffs5BuIzMOE
Facebook: https://www.facebook.com/reel/2539335256553330
YouTube channel: https://www.youtube.com/channel/UCFpOE1dInU0ZuboeaW1r-zQ

### Ep3 — What is a Color Model? HSV
STATUS: POSTED Dec 10, 2026 (owner's go that morning) —
https://www.linkedin.com/feed/update/urn:li:ugcPost:7536801236574949378/
Native PORTRAIT video (the Dec 7, 2026 capitalization-rebuild final
from the Mac, 197.33 s) with the portrait intro-card thumbnail;
text verbatim as below; duplicate check passed first (only the Ep1
launch post and the Ep2 portrait post existed). History: the draft
saved Dec 2, 2026 was DISCARDED Dec 2 in the process of reposting
Ep2 (LinkedIn keeps one draft per browser; the owner was informed
beforehand); the post stayed unposted until the owner's Dec 10 go.
HSV feels intuitive — hue, saturation, value — which is exactly why it's
dangerous. It's a reshaped RGB cube, not a perceptual space: equal steps
in "value" are wildly unequal to the eye. Great picker UI, terrible
color math.

Episode 3: https://youtu.be/R_aNk9CbP-8
Facebook: https://www.facebook.com/reel/2173790600012348
YouTube channel: https://www.youtube.com/channel/UCFpOE1dInU0ZuboeaW1r-zQ

### Ep4 — What is a Color Model? LMS, Pantones, LUV, XYZ
STATUS: POSTED Dec 13, 2026 (owner's go that evening) —
https://www.linkedin.com/posts/francoiscoulombe_your-eyes-dont-see-rgb-three-cone-types-ugcPost-7538068555259486208-_H1r
Native PORTRAIT video — the FITTED padded copy (80% fit on a 1080×1920
canvas, per the Dec 12, 2026 per-episode recipe; the owner vetted the
file first) with the portrait intro-card thumbnail; text verbatim as
below; playback and profile Activity placement verified after posting.
(LinkedIn renders the three links as lnkd.in short links — standard.)
Your eyes don't see RGB — three cone types (LMS) do the seeing, and CIE
XYZ was built to match them. That's also why Pantone exists: when color
has to be communicated exactly, "looks blue to me" doesn't scale, and a
numbered ink standard does.

Episode 4: https://youtu.be/6oxHUzrKbdg
Facebook: https://www.facebook.com/reel/4565483517095917
YouTube channel: https://www.youtube.com/channel/UCFpOE1dInU0ZuboeaW1r-zQ

### Ep5 — What is a Color Space?
A color model becomes a color space when you pin it down: primaries, a
white point, a transfer function. Everything outside your gamut
triangle simply doesn't exist for your pipeline — the spectral locus is
the full set of colors humans can see, and every display is a small
claim inside it.

Episode 5: https://youtu.be/r8xCzuLqNQs
Facebook: https://www.facebook.com/reel/1647516082981184
YouTube channel: https://www.youtube.com/channel/UCFpOE1dInU0ZuboeaW1r-zQ

### Ep6 — What is Dynamic Range?
POSTED Dec 23, 2026: https://www.linkedin.com/feed/update/urn:li:ugcPost:7541553555053199360/
(native fitted portrait copy, 84% fit, portrait intro-card thumbnail, text
verbatim below; first attempt that morning stalled at 0% upload and was
cancelled clean with no post — this is the only Ep6 post. The LinkedIn
catch-up is now complete through Ep6; episode posts run in sync with
weekly releases from here.)

Cameras can capture the full range of real-world light, and files can
keep it — but an SDR screen can't show it all. Tone mapping is the compression
that bridges that gap, and gamma is not "brightness": it's the encoding
that makes the compression survivable.

Episode 6: https://youtu.be/4c-PfuIss3o
Facebook: https://www.facebook.com/reel/2564070840728503
YouTube channel: https://www.youtube.com/channel/UCFpOE1dInU0ZuboeaW1r-zQ

### Ep7 — What is SDR?
STATUS: POSTED Dec 27, 2026 (owner's go that evening) —
https://www.linkedin.com/posts/francoiscoulombe_sdr-isnt-a-design-anyone-chose-its-the-ugcPost-7543111135571488768-fbd-/
Native FITTED portrait copy (widest sharp ink 96.39% → 83% on a
1080×1920 canvas; `~/workspace/linkedin-ep7/ep7-portrait-fitted.mp4`,
215.9 s) with the portrait intro-card thumbnail; text verbatim as
below; duplicate check passed first (Recent Activity showed Ep1–Ep6
only) and the post verified EXACTLY ONCE, public, after posting.
(Draft written Dec 27, 2026 — no Ep7 draft existed in this plan; text in
the Ep1–Ep6 format, drawn from the episode's own content.)
SDR isn't a design anyone chose — it's the world the CRT left behind:
roughly a thousand-to-one range, the Rec.709 gamut, and the sRGB curve,
whose short straight segment near black keeps the darkest steps from
collapsing into noise. Everything HDR does only makes sense against
this baseline.

Episode 7: https://youtu.be/Vji9DSTaQbc
Facebook: https://www.facebook.com/reel/4770764346486503
YouTube channel: https://www.youtube.com/channel/UCFpOE1dInU0ZuboeaW1r-zQ

## "How I built this" post — announcing the public repo (DRAFT)

Status Dec 3, 2026: repo is LIVE — commit 14aea5f72dddcdb8a5c723c6d5a698889e3d8a76,
"Publish the Color, Hues, And Other Sorcery build source" (817 files, verified).
The announcement was planned to ride with this post, not before — so this
draft is ready to post whenever the owner approves it. Format: text + repo
link (LinkedIn renders the repo preview); no video attached.

Last week I posted about Color, Hues, And Other Sorcery, my mini-series on
the science of color for computer graphics. The most common question I got
wasn't about color — it was about how the show is made. So here it is,
all of it:

The full build source is now public:
https://github.com/fcoulombe/ColorHuesAndOtherSorcery

What's in there: the complete pipeline. Every diagram in every episode is
generated programmatically in Python and animated — no stock footage, no
keyframing by hand. The music is synthesized in code. Subtitles and
translations for seven languages are generated from the same scripts. I
write the manuscript; the build turns it into an episode in two aspect
ratios, with narration, dubs and subtitles.

It's also set up so anyone can bring their own LLM: the repo ships with
the agent context (AGENTS.md) and a config stub for any OpenAI-compatible
endpoint. Every AI step in the pipeline is file-in, file-out, so the model
is interchangeable — use ChatGPT, Claude, a local model, whatever you like.

Two honest caveats: the narration voices are a proprietary TTS catalog, so
the audio isn't in the repo — a fresh clone rebuilds every visual and
subtitle but needs locally recorded takes for a finished episode. And as I
said when I launched the show, these were made using LLMs: corrections are
genuinely welcome, and now you can file them against the actual code.

Licences: MIT for the code, CC BY 4.0 for the scripts and text. The show
name and cover art stay mine.

Seven episodes are out now, a new one every week.
Playlist: https://www.youtube.com/playlist?list=PLWO5bX6m1JgA

## Later

- From Ep7 on, the LinkedIn post ships in the normal launch sequence
  (LinkedIn stays last, per the settled order).
