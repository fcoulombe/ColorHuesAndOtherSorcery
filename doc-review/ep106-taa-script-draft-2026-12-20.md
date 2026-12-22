# Episode 103 — What is TAA? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Commissioned
Dec 20, 2026 with the rest of the Anti-Aliasing section
(Episodes 99–103).

Placement: Episode 103, closing the Anti-Aliasing section
(99–103), the last of the sampling sections before
Convolution (104–108). It follows "What is
F X A A?" (Episode 102) and takes that episode's closing weakness
— each frame judged alone — as its premise. Its own close wraps
the section (brute force, coverage, guesswork, memory) and
hands off only generically; no Convolution content is promised
or previewed.

Continuity: the episode opens by settling the name's two
meanings, per the mapping's instruction — the modern technique
(temporally-amortized supersampling) is the subject; the older
meaning (the class of techniques against temporal aliasing, the
wagon-wheel problem of Episode 99) is named as a distinction
and explicitly not taught. The episode stays consistent with
the section's ledger: supersampling is the reference (100),
M S A A's deferred-rendering problem is inherited from
Episode 101, and the filtering boundary is respected — T A A
accumulates shaded frames; it does not change how any texture
is read, and the narration never claims it does.

Spoken-text rules applied: plain speakable narration, series
tone. Letter acronyms are spaced for the TTS voice ("T A A",
"M S A A"). Game titles are spoken as written (Halo: Reach,
Crysis 2 — the numeral read as "two"). Narration as drafted:
789 words, ≈5:18 at the series' measured pace. Beat headers
below are planning aids for this draft only — they never reach
the screen.

Factual base (per the owner's standing direction): the Wikipedia
article "Temporal anti-aliasing" (fetched Dec 20, 2026) as the
base — the two-meanings disambiguation, jitter and the Halton
sequence, reprojection via velocity vectors in the G-buffer,
history validation by depth and color, the transparency
drawback, and the comparison verdicts — resting on the survey
the article itself rests on (Yang, Liu & Salvi, "A Survey of
Temporal Antialiasing Techniques," Computer Graphics Forum
2020) and on Brian Karis's "High Quality Temporal
Supersampling" (SIGGRAPH 2014) for the validation craft.

## Beat 1 — Two Techniques, One Name (clip: beat1.mp4)
"Temporal anti-aliasing has an identity problem, so let us settle it first. The name has been used for two different things. The older one is a whole class of techniques against temporal aliasing itself — the wagon-wheel effect from Episode eighty-eight, wheels turning backward, motion strobing from frame to frame. Its toolbox was exposure and blur: faking the smear a real camera gives a fast wheel. That is a real problem, but it is not this episode, and it is not what anyone means today when a settings menu offers them T A A. The modern technique wearing the name — formally, temporally amortized supersampling — is a spatial anti-aliasing method. It fights jaggies, not wagon wheels. Its one-line summary: supersampling is the reference, and nobody can afford it — so spread its cost across time. Take a few of the samples this frame, a few more next frame, and keep every frame's work, blended into the picture you are looking at now. Early showcases were Halo: Reach and Crysis 2. Within the decade it had become the default answer in real-time rendering — the most common anti-aliasing in modern engines."

## Beat 2 — Jitter and the History Buffer (clip: beat2.mp4)
"The engine of it is a deliberate imperfection called jitter. Each frame, the entire scene is rendered shifted by a fraction of a pixel — a nudge, sideways and up or down, following a pattern designed to spread the nudges evenly, like the Halton sequence. Frame by frame, then, every pixel is sampled at a slightly different position inside itself: this frame near the center, next frame toward a corner. Alone, that would just make the image tremble. Instead, the renderer keeps a history buffer — the accumulated image from previous frames — and blends each new frame into it. Pixel by pixel, the accumulation quietly becomes what supersampling would have computed all at once: many samples, many positions, one average. The samples are amortized — paid off in installments, a few per frame — and a still scene converges toward the brute-force answer while costing barely more than one sample per frame. Hold the camera still and, within a handful of frames, the picture has quietly gathered its dozens of samples and settled. Cut to a new shot and the buffer starts over from nothing — which is why the first frame after a cut is the roughest picture T A A ever shows you."

## Beat 3 — Reprojection and Rejection (clip: beat3.mp4)
"The catch is that the world will not sit still. The surface under a pixel this frame was somewhere else last frame — the camera moved, the character ran, the door swung. So the renderer reprojects. Every pixel carries a velocity, recorded as it is drawn, stating where its surface was a frame ago — and that bookkeeping has to cover everything, including the motion nothing in the scene made: when the camera itself swings, every surface in view earns a velocity from the swing alone. The history is fetched from that old address, not from the same screen position, so a running character's history follows the character. But history also lies. A wall revealed this frame, hidden behind a truck last frame, has no honest past — fetch it anyway, and the truck's colors smear across the wall. That is ghosting. So every history sample is cross-examined before it is trusted: its depth compared against the depths now on record, its color checked against the colors surrounding the pixel today. Fail the examination, and the history is rejected, or reined in, and the pixel starts over from this frame alone. The whole craft of T A A is in that cross-examination."

## Beat 4 — Softness, Ghosts, and the Default (clip: beat4.mp4)
"Get the cross-examination wrong in one direction, and ghosts trail behind everything that moves. Get it wrong in the other — reject too eagerly — and the accumulation never builds, and you are back to jaggies. Even done well, the method has a temperament. Blending history is a kind of averaging, and averaging softens: T A A images are famously a little soft, a little smeared in motion. And transparent things — smoke, glass, particles, reflections — carry unreliable velocities, so they are where the artifacts gather. It also demands tuning — per game, per scene, per effect — in a way the older, dumber methods never asked of anyone. And still it won. It works hand in glove with the deferred rendering that broke M S A A. It smooths shader aliasing along with silhouettes. And it delivers most of supersampling's verdict at a small fraction of supersampling's price. That closes this section's arc: brute force, then coverage, then guesswork, then memory. Four answers to one law — you cannot show detail finer than your samples. You can only choose where, and when, to spend them."

---

Draft facts, for the record: Wikipedia base — "Temporal
anti-aliasing" (the name refers to two distinct forms: the
commonly understood modern meaning, formally temporally-
amortized supersampling — a spatial anti-aliasing technique
reusing data from previous frames to remove spatial aliasing —
and the older meaning, a general class of techniques that
remove temporal aliasing such as the wagon-wheel effect; the
article itself calls the modern name "somewhat of a misnomer").
Supporting sources, and what each anchors:

- "Temporal anti-aliasing", § Spatial aliasing: TAA reuses
  information from previously rendered frames to reduce
  aliasing such as jaggies and moiré in the current frame; it
  can achieve results comparable to supersampling at a small
  fraction of the computational cost, but produces soft images
  and can cause ghosting; it was popularized in video games in
  the 2010s, with Halo: Reach and Crysis 2 as two early
  examples, and is now the most common form of spatial
  anti-aliasing in real-time rendering and game engines. Beat
  1's summary and beat 4's verdicts, in the article's terms.
- "Temporal anti-aliasing", § Implementation: each pixel is
  sampled at a slightly different position each frame via a 2D
  offset — jitter — shifting the image by a fraction of a pixel,
  following a pattern such as a Halton sequence so every point
  is sampled evenly over time; old frames are blended into the
  current frame, accumulating historical data and approaching
  the result of supersampling over time. Beat 2, step for step.
- "Temporal anti-aliasing", § Implementation (reprojection):
  velocity vectors are maintained in the G-buffer, allowing each
  pixel's previous-frame location to be calculated; the previous
  frame's pixel at that location is accumulated into a history
  buffer at its new location — this is reprojection; accurate
  velocities are required to prevent smearing. Invalid history
  from occlusion changes (a pixel newly visible after being
  blocked) causes ghosting unless detected; detection compares
  the historical depth against the current pixel's neighborhood
  depth values, and color can validate history, a sudden color
  change indicating new lighting or an incorrect velocity.
  Beat 3's cross-examination is these two checks in plain words.
- "Temporal anti-aliasing", § Implementation (drawback) and
  § Comparison to other methods: TAA does not work well with
  transparent objects, particles, or reflections, because they
  produce incorrect velocity vectors (typically one velocity per
  pixel); ghosting and blurriness are its two specific
  disadvantages, reducible but real; it requires more engine-
  and game-specific tuning than other methods; it works with
  deferred shading where MSAA does not, reduces aliasing better
  than the post-process methods, and is more temporally stable
  than they are. Beats 3 and 4 divide these between them.
- Yang, Liu & Salvi 2020 (the survey the article cites fifteen
  times) and Karis 2014, "High Quality Temporal Supersampling":
  the survey is the article's scholarly spine for the modern
  definition; Karis is the canonical implementation account —
  beat 3's "color checked against the colors surrounding the
  pixel today" is the plain-words form of the neighborhood
  validation/clamping Karis describes, and the narration keeps
  it at that level rather than naming the technique.

Disagreements and loose ends, flagged rather than resolved:
(1) **The "Aliasing" article's framing disagrees** — it calls
temporal anti-aliasing "a special case of MSAA." This draft
follows the dedicated article and its survey: temporally-
amortized SUPERsampling, an accumulation of supersampling
across frames. The two characterizations cannot both be taught;
the dedicated article, resting on the peer-reviewed survey,
governs, and Episode 99's draft records the same flag from its
side. (2) **"Most of supersampling's verdict"** (beat 4) is the
narration's plain form of the article's "results comparable to
supersampling... at a small fraction of the computational cost"
— a comparison of outcomes in many situations, per the article,
not a measured equivalence; the narration's "most of" keeps the
hedge the source carries. (3) **Screen-door transparency** —
the article notes dithering/screen-door transparency works with
TAA and is smoothed by it; withheld from the narration (a
mitigation inside a drawback, one layer too deep for this
episode) and recorded here. (4) **Withheld descendants:**
Nvidia's TXAA and Lottes' TSSAA (named in the article as
implementations), and DLSS, which the article describes as
operating on similar principles and thought of as an advanced
TAA. None is taught: DLSS in particular is a reconstruction
and upscaling system with its own literature, well past this
section's ledger, and naming it in the narration would promise
an episode the series does not contain. (5) **"Within the
decade"** (beat 1) compresses the article's "popularized in
video games in the 2010s" — Halo: Reach (2010) and Crysis 2
(2011) are the article's early examples; no release years are
spoken, so the compression cannot be caught out by a date.
(6) **Beat 2's rough first frame after a cut** is the direct
consequence of the implementation account: a scene change
invalidates the accumulated history wholesale, so accumulation
restarts — stated in the narration as the observable result
("the roughest picture T A A ever shows you"), not as a figure
from any source. Beat 3's camera-swing velocity is the same
kind of consequence: reprojection is defined over per-pixel
velocities, and camera motion induces them for every pixel,
which the narration states in one clause.

Positional correction (Dec 20, 2026, applying the cross-section
consistency pass's watch item): beat 4's narration said T A A
"It smooths shader aliasing and texture edges along with
silhouettes" — texture-edge smoothing belongs to the Filtering
section's side of the boundary (Episodes 85–89), not to T A A;
the phrase "and texture edges" is removed, and the line now
reads "It smooths shader aliasing along with silhouettes."
Nothing else was changed.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 79 to Episode 92; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 92 to Episode 94; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 94 to Episode 103; in-text references updated by topic. No teaching content, facts or hedges changed.
