# Episode 8 — What is an sRGB Texture? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 make_clips.py`, then `python3 build_umbrella.py`, then
`python3 join_umbrella.py`, then `python3 make_subtitles.py` here to
rebuild everything into `out/`.

Displayed as **Episode 8**. The folder number (18) is the production
number — the series' 18th folder — while the display number is 8.
Card hue follows the DISPLAY number: hue(8) = 242.556° (golden-angle
table in build-tools/make_intro_cards.py).

## SOURCE note
This episode's material began as beats 5–6 of Episode 7 (ep13-sdr),
written Nov 30, 2026 in the Ep7 rework (graphics-API content mirrored
in the manuscript's SDR tab, "sRGB in graphics APIs: Vulkan, Metal,
Direct3D" section — drafts in files/doc-review/ep7-srgb-additions-draft-2026-11-30.md),
and reframed Dec 1, 2026 to the owner's VIEWS correction: sRGB lives
in the view, not the image; images/swapchains are created plain in
Vulkan/Metal/Direct3D alike and converted through an sRGB view;
mutable formats allow a double view; data textures sample through
plain views; compute shaders write to storage images with NO sRGB
conversion. Split into this standalone episode Dec 1, 2026 (below).

## Inputs
- `script.md` — narration per beat (3 beats, ~810 words). Spaced
  spellings for TTS ("s R G B"); panels.py DISPLAY carries the
  caption text. Beats: 1 When do you use an sRGB texture? (added
  Dec 2, 2026) · 2 sRGB Texture Sampling · 3 sRGB Framebuffer
  Blending (headers use the manuscript's sub-section names).
- `audio-umbrella/beat1.mp3`, `beat2.mp3`, `beat3.mp3` — Rueful
  Umbrella takes (avocado_v2:vd2_somber_umbrella). Beat 1 (added
  Dec 2, 2026) is a fresh full take carrying the Ep7 pointer
  itself. Beat 2 (texture sampling; Ep7's former beat 5 via
  ep13-sdr) was re-recorded whole on Dec 2, 2026 with the singular
  GPU line, then its head framing sentence was trimmed off at the
  measured pause (raw 8.580 s) so the pointer is not repeated
  mid-episode; the untrimmed take is kept as
  beat2-pre-renumber.bak.mp3, and the pre-singular spliced take as
  beat1-pre-singular.bak.mp3 (its old beat number). Beat 3
  (framebuffer blending; Ep7's former beat 6) is the moved take,
  renamed from beat2.mp3. Earlier Ep7-era backups kept alongside
  (beat1-pre-split.bak.mp3; beat1/2-pre-views and beat1/2-pre-d3d).
- `clips/beatN.mp4` — programmatic clips (`make_clips.py`, PIL,
  ~30 fps unique frames): beat 1 carries the pipeline-rule diagram
  and the two-sphere lighting proof (Dec 2, 2026); beat 2 carries
  the API opening sequence and the mipmap filtering scene (Dec 2,
  2026; the underlying checkerboard filtering demo settles 188 in
  linear, 128 in gamma space) and the three view chips (Vulkan
  VK_FORMAT_R8G8B8A8_SRGB / Metal MTLPixelFormatRGBA8Unorm_sRGB /
  Direct3D DXGI_FORMAT_R8G8B8A8_UNORM_SRGB); beat 3 carries the alpha-ramp
  blend comparison ("Blended in gamma space — too dark, with a
  fringe"), the pipeline panel ("Every write through an sRGB view:"
  0.74 → 0.51 → 0.63), the MSAA panel ("Averages in linear too, on
  an sRGB view —") and the footer "Compute: no view → no
  conversion". On-screen labels say "gamma space"; the narration's
  settled spoken wording keeps "encoded" (owner, Nov 30, 2026).
- `timings.json` — ASR-anchored caption timings (make_timings.py,
  faster-whisper word onsets; the Ep7 pipeline carried over).
- `subtitles/` — 7 SRTs + EN Studio SRT from make_subtitles.py
  (EN 101 cues). Translated scripts script.<lang>.md exist for
  fr/es/it/pt/zh/pa (moved from ep13-sdr, beats renumbered 5–6 → 1–2
  at the split, then 1–2 → 2–3 on Dec 2, 2026; their framing
  sentence was dropped with the EN trim). Beat 1's translations are
  PENDING (Dec 2, 2026): the six translated tracks carry beats 2–3
  only — no placeholder text anywhere. No Hindi script: Hindi
  narration scripts exist for Episodes 1–6 only.
- Intro/outro cards: `intro-card.mp4`, `intro-card-portrait.mp4`,
  `outro-card-landscape.mp4`, `outro-card-portrait.mp4` —
  regenerated Dec 1, 2026 at hue 242.556° via
  build-tools/make_intro_cards.py / make_outro_cards.py (title-first
  portrait card, block ends at y=897, label-free centre tile).

## Dec 1, 2026 — created by the Ep7 split (owner decision)

Ep7's six-beat cut ran 468 s (~7:48) against the series' ~3-minute
format. Owner: "A bit long but good enough. These were supposed to
be 3 min videos. Maybe we should move the sRGB bit about Vulkan
Metal Direct3D to its own episode. It essentially talks about sRGB
hardware acceleration." — split approved as: new Episode 8, old
Episodes 8–17 renumber to 9–18. Title settled from the owner's own
framing: "What is sRGB Hardware Acceleration?".

The two beats moved with their narration, clips, panels/clips code
and all six translated scripts. One addition: beat 1 opens with the
framing sentence above, because Ep7's beat 5 opened mid-thought
("None of this is just theory"), which dangled as an episode
opening. The sentence is in all 7 script languages. build_umbrella.py
carries the room-tone bed (segment tails are never bare apad digital
silence — see ep13-sdr/manifest.md, Dec 1, 2026 room-tone entry) and
the TAIL_PAD value the join between them had in ep13-sdr
(TAIL_PAD = {1: 0.480} — ep13's old pad 5; the last beat takes no
pad). Chapters: 0:10 sRGB Texture
Sampling, 2:28 sRGB Framebuffer Blending (chapters.md). NOT
LAUNCHED; launch package is the Episode 8 instance in
files/publishing/publishing-checklist.md.

## Dec 1, 2026 — VM verification (production chain)

build_umbrella.py + join_umbrella.py run on the VM: segments
138.648 / 123.443 s; plains 262.112 s landscape / 262.154 s
portrait; finals with intro/outro 279.13 s / 279.17 s, 7 subtitle
streams each; embedded EN track 80 cues, last cue ends 271.409 s
(= Studio SRT). The single join (1→2) measures 0.869 s
(silencedetect −40 dB — identical to this join's pre-split
measurement as Ep7's 4→5) with 0.0% exact-zero samples, longest
zero run 0.000 s and gap RMS −56.6 dBFS: the room-tone bed carries
the join at the narration's own floor. Frame spot-checks: portrait
opening (persistent "sRGB Texture Sampling" banner, the three view
chips, checkerboard panels at 188 linear / 128 gamma, burned
caption flowing from the spliced framing sentence) and beat 2
(blend comparison with fringe label, pipeline 0.74 → 0.51 → 0.63,
"Swapchains & targets — created plain in every API", MSAA panel
"on an sRGB view", footer "Compute: no view → no conversion") all
render as designed. Mac rebuild owns the deliverable finals:
make_clips.py, then clean_all.py + build_all.py
ep18-srgb-hardware.

- Dec 2, 2026 — Mac build failure diagnosed & fixed: the owner's first Mac build_all run marked ep18 FAIL while the other 11 episodes passed. Every step actually ran on the Mac (make_clips rendered both clips; build_umbrella, make_subtitles and join_umbrella all produced output). The failure was join_umbrella.py's final self-check on the PORTRAIT with-intro-outro join: video 279.200 s vs audio 279.038 s = 0.162 s skew, over the 0.15 s limit, so it raised "duration mismatch" AFTER writing the file but BEFORE embed_subs — which is why the Mac portrait final had no subtitle tracks and collect() never ran. Cause: cross-version ffmpeg rounding (Mac ffmpeg-full AAC priming made the audio 0.037 s shorter than the VM build's in both orientations, and the portrait xfade chain came out one frame longer: 279.200 vs VM 279.166; VM skew on the same join is 0.091 s). The check exists to catch a collapsed audio timeline (Ep4 shipped ~25 s short, Nov 28, 2026) — a seconds-scale failure. Fix: tolerance raised 0.15 → 0.30 s in both checks in join_umbrella.py (all 18 episode copies — the file is one byte-identical template — patched identically, still byte-identical, py_compile OK), with the reasoning recorded in a comment at the check. Patched copies synced to the Mac byte-verified (12,805 B each). VM re-run of ep18's join_umbrella.py: JOIN DONE, all four joins OK, 7 subtitle tracks embedded in every final. No missing assets were involved: ep18 is self-contained (its make_clips/build reference the same hardcoded DejaVu paths as every other episode; make_clips ran fine on the Mac). Owner only needs to re-run build_all for ep18-srgb-hardware (no make_clips, no clean) to collect the finals.

- Dec 2, 2026 — Mac rebuild VERIFIED (PASS): owner re-ran `build_all.py ep18-srgb-hardware` at ~09:24 EST. All four finals fresh (09:24:46–09:25:05 EST): landscape with-intro-outro 10,124,538 B / 279.133 s, portrait with-intro-outro 9,954,573 B / 279.200 s, landscape with-intro 9,685,762 B / 272.134 s, portrait with-intro 9,586,778 B / 272.176 s — every one carries exactly 7 subtitle streams (the Dec 1 portrait subtitle regression is fixed). collect() landed both with-intro-outro copies in the project-level out/ (same sizes/mtimes). Join 1→2 on the Mac landscape final, silencedetect −40 dB gap 147.852–148.761 s (0.909 s): 11.97% exact-zero samples, longest zero run 0.052 s, gap RMS −63.1 dBFS.
- Dec 2, 2026 — join-bed finding (flagged, not a rebuild failure): the Mac final's join numbers match the VM's own verified build essentially exactly (VM final: 0.906 s gap, 12.13% zeros, 0.053 s run, −62.2 dBFS; VM plain: 0.868 s, 12.65%, 0.053 s, −64.8 dBFS), so the Mac rebuild faithfully reproduced the VM build — but neither matches the Dec 1 VM-verification figures above (0.0% / 0.000 s / −56.6 dBFS), which could not be reproduced on the VM build by the same method. Cause found: beat 1's take opens with a fade-in from near-silence (head 0–0.10 s RMS −96.4 dBFS), so the head-probe fitted the room-tone bed gain far below the narration's pause floor — the bed in the tail pad measures −76…−77 dBFS against the take's own pause floor of ~−52…−60 dBFS, and the 52 ms zero run straddles the concat seam (148.628–148.680 s) inside an already −63 dBFS-quiet stretch. It is not the Ep7-style 0.6 s dead-air cliff (the surrounding level is ~20 dB below the narration floor), but the bed is quieter than intended; the robust fix is to probe the bed gain from the take's pauses (as the Dec 1 room-tone port did for the other episodes) rather than the take head — owner's call, needs an ep18 rebuild if taken up.

- Dec 2, 2026 — join bed level FIXED (owner-approved): build_umbrella.py's bed-gain probe switched from the inherited ep13 head probe to the Dec 1 port's pause-centre probe — `_pause_floor_db` added, and `_probe_rms_db` / `_pause_floor_db` / `_bed_gain_db` are now byte-identical to ep9-optics-lenses' (plus `import math`). Cause, per the finding above: beat 1's take opens with a fade-in from near-silence (raw head 0–0.10 s RMS −96.4 dBFS; fitted-chain head probe −74.4 dBFS), so the head probe fitted the bed ~20 dB under the take's pause floor (pad bed measured −76…−77 dBFS). Probe check under the new code: pause floors −56.3 dBFS (beat 1) / −56.1 dBFS (beat 2), so both beds now land at ≈−56 dBFS. VM production-chain rebuild after clean_all (the bed is baked into segment tails): plains 262.112 / 262.154 s, finals 279.133 / 279.166 s — durations unchanged; 7 subtitle streams in every final; join_umbrella all OK. Join verification (Ep7 method, landscape plain, silencedetect −40 dB gap 137.898–138.766 = 0.869 s): gap RMS −62.1 → −58.9 dBFS (landscape final identical: −58.9 dBFS over its 0.906 s gap); exact-zero share 12.14% → 7.02%; the pad itself (138.248–138.648) measures RMS −59.0 dBFS with longest zero run 0.000 s. The gap's one remaining zero run (0.043 s at 138.679–138.722) sits inside beat 2's own take head — its recorded fade-in from digital zero — not in the pad. Context.md's room-tone standard gained a line recording that ep18 now pause-probes like the port. Changed build_umbrella.py + this manifest + Context.md synced to the Mac byte-verified. Owner rebuild on the Mac: `python3 clean_all.py ep18-srgb-hardware`, then the PATH-prefixed `build_all.py ep18-srgb-hardware` — clean is mandatory, the bed is baked into the segment tails.
- Dec 2, 2026 — Mac rebuild after bed fix VERIFIED (PASS): owner clean+build handed 12:44 EST; all finals fresh 13:43 EST — landscape with-intro-outro 10,124,627 B / 279.133 s, portrait with-intro-outro 9,954,709 B / 279.200 s, with-intro 9,685,760 B / 272.134 s and 9,586,795 B / 272.176 s — exactly 7 subtitle streams in every final, collected copies in project out/ MD5-identical; join 1→2 on the landscape final (silencedetect −40 dB gap 147.852–148.761 s, 0.909 s) RMS −59.4 dBFS (VM post-fix target −58.9, pre-fix Mac −63.1) with tail-pad (148.202–148.602 s) RMS −59.3 dBFS and longest zero run 0.000 s — the pause-probe bed fix landed; the gap's only remaining zero run (0.039 s at 148.641–148.680 s) is beat 2's own take-head fade-in, not the pad.

## Dec 2, 2026 — owner review round (3 points; investigated, NOT yet applied)

### 1. Title — rename proposed: "What is sRGB Hardware Acceleration?" → "What is an sRGB texture?"
Owner's call Dec 2, 2026. Nothing renamed yet. Surfaces the old title
touches (inventoried Dec 2, 2026):
- `build_umbrella.py` line 399: `EP_TITLE = "What is sRGB Hardware
  Acceleration?"` — the single source the intro-card builder reads
  (build-tools/make_intro_cards.py reads EP_TITLE per its docstring);
  the rendered `intro-card.mp4` / `intro-card-portrait.mp4` in this
  folder carry the title baked in and would be regenerated.
  build_umbrella.py's module docstring (line 2) also carries it.
- `script.md` line 1 header (`# Episode 18 — What is sRGB Hardware
  Acceleration?`); the six translated scripts (script.fr/es/it/pt/
  zh/pa.md) carry the same English header line.
- `panels.py`, `make_timings.py`, `make_subtitles.py` docstrings;
  make_subtitles.py line 368 also writes the title into generated
  subtitle-file headers (`# Episode 18 — … (<lang>)`).
- This manifest's title line (line 1) and body mentions.
- `files/Context.md`: episode table line 378 and the split note
  line 404.
- `files/series-episode-map.md` line 37.
- `files/build-tools/gen_dashboard.py` line 25 (short title "sRGB
  Hardware Acceleration") and the generated `files/dashboard.html`.
- Publishing checklist, Episode 8 instance: section heading; Status
  paragraph; Release details **Title:** line; the drafted YouTube
  description (title is not in the description body — chapters are
  beat names only); the Facebook caption's first line; the
  cross-link chain step (the "Episode 8 — What is sRGB Hardware
  Acceleration? — is out now" line to append to Ep7's Reel caption,
  and the "▶ Next episode:" line for Ep7's YouTube description); the
  thumbnail/title-card check line. Also the checklist's "Series TOC
  post — corrected text" line 39: `Episode 8 — What is sRGB Hardware
  Acceleration? — coming soon` — the same line the live Facebook TOC
  post carries; a rename means patching the live post's Ep8 line too.
  The Ep7 instance's history paragraph also names it (historical).
- Publishing assets `publishing/assets/ep8-youtube-thumbnail.png`
  and `ep8-reel-cover-introcard.png`: filenames carry no title, but
  the title text is baked into both images (intro-card frames) —
  both would be re-extracted from the regenerated cards.
- Historical mentions NOT to rewrite: ep13-sdr/manifest.md (records
  the split naming), this manifest's Dec 1 entries.
- Not affected: chapters.md / checklist chapters (beat names only),
  subtitle SRT filenames (slug-based: srgb-hardware.en.studio.srt),
  folder slug, card hue (follows the display number, not the title).
  No LinkedIn Ep8 draft exists yet, so nothing to change there.

### 2. Pronunciation — "GPUs" heard as "GPO"
Owner, Dec 2, 2026: "This is probably for most voices but it
pronounces GPUs 'GPO' which sounds kinda weird." Spoken occurrences
in this episode (the TTS text lives in script.md's beat quotes and
is mirrored verbatim in panels.py's BEATS strings, lines 25–26;
panels.py line 32 maps the spaced spellings back to "GPU"/"API" for
captions):
- Beat 1: "Modern **G P Us** implement the s R G B curve in
  hardware, and every graphics A P I exposes it through s R G B
  pixel formats."
- Beat 2: "When a translucent fragment lands on the target, the
  **G P U** decodes the stored pixel back to linear, blends it with
  the incoming color, and re-encodes the result on store."
The plural token "G P Us" is the suspect: the trailing lowercase "s"
hangs off the spaced letters and the voice fuses it (heard as
"GPO"). The singular "G P U" (beat 2) is the settled spaced-letter
form (series rule: letter-pronounced acronyms stay spaced — "s R G
B", "A P I", "D V B", "R G B"). Series sweep: NO other episode's
script.md or panels.py narration contains a spoken GPU/G P U — the
only other hits are ep13-sdr/panels.py line 36 (the caption
`.replace()` code itself) and ep1-intro/panels.py line 141 (an
on-screen diagram label "GPU / API", not spoken). script.md line 8's
"the GPUs do for free" is editorial header prose, never recorded.
PROPOSED fix (not yet recorded): restructure beat 1 to the singular
so both beats use the proven form — "A modern G P U implements the
s R G B curve in hardware, …" — rather than respelling the plural
("G P U s" / "G P U's" risk the same fusion; if the plural must
stay, decide by a short test take). A fix means re-recording beat
1's take (or splicing the sentence), re-running ASR timings, and
re-matching the six translated dub scripts at dub time (they
currently carry "GPU/GPUs" unspaced, language-appropriate:
fr "Les GPU modernes", es "Las GPU modernas", it "Le GPU moderne",
pt "As GPUs modernas", zh "现代 GPU", pa "GPU").

### 3. Beat 1 visual — replace the idle checkerboards during the API span
Owner, Dec 2, 2026: "The first bit when we explain there's a
graphics api extension, instead of showing the checker patterns, we
should create some cool graphics about Vulkan metal and direct3d
pointing to the extensions by names and referencing the spec if
possible."
Findings: the narration span is beat 1, sentences 2–4 (fitted
segment time 9.783–26.304 s; ≈0:20–0:36 in the final after the 10 s
intro): "None of this is just theory. Modern G P Us implement the
s R G B curve in hardware, and every graphics A P I exposes it
through s R G B pixel formats. Those formats exist so you never
write the conversion by hand." (The script never says the word
"extension" — it says the APIs "expose it through s R G B pixel
formats"; in all three APIs these formats are core, not extensions.)
Current visual (make_clips.py `b1()` / `_b1_static()`, clips/
beat1.mp4): the FULL static composite is on screen from frame 0 —
the three view-format chips (Vulkan view — VK_FORMAT_R8G8B8A8_SRGB /
Metal view — MTLPixelFormatRGBA8Unorm_sRGB / Direct3D view —
DXGI_FORMAT_R8G8B8A8_UNORM_SRGB, one row at y=148), the texel grid,
the two rule panels, and both checkerboard patches at q=0 (full
black/white checker, unconverged). Nothing animates until the
filtering window at fitted 83.247–104.095 s — so the checkerboards
sit idle for the first ~83 s, including the whole API span.
PROPOSAL (not yet built): a dedicated opening sequence in
make_clips.py for fitted 0–~27 s (through "…never write the
conversion by hand", optionally extending over "The hardware path
does the true conversion, exactly, for free" at 54.4–58.7 s):
three API panels build in staggered — API name (Vulkan / Metal /
Direct3D, white bold) → an animated arrow draws down → its sRGB
view-format name lands in a cyan-outlined code chip (the exact
names already in the chips and the manuscript draft:
VK_FORMAT_R8G8B8A8_SRGB · MTLPixelFormatRGBA8Unorm_sRGB ·
DXGI_FORMAT_R8G8B8A8_UNORM_SRGB) → the spec reference fades in
beneath in muted text ("Vulkan® Specification — VkFormat" /
"Metal — MTLPixelFormat · Apple Developer Documentation" /
"Direct3D — DXGI_FORMAT · Microsoft Learn"); the three arrows
converge on a bottom bar "fixed-function hardware — the exact
conversion, for free". The existing composite (texel grid,
checkerboards, rule panels) fades in after the sequence; the
checkerboard animation window is unchanged. Programmatic PIL at
30 fps like the rest of make_clips.py; white text only (cyan chips,
gold arrows — the file's existing accents; no orange text).
Portrait: this episode's portrait is the blurred-pad reframe of the
landscape segment (720×405 band, persistent portrait banner), so
the sequence flows to portrait automatically — format names must
stay legible at 720 wide (stack the three panels vertically in the
band if the chip font would drop under ~16 px). FLAG: the three
spec titles are standard external references, NOT named in the
project sources (the manuscript draft names only the formats) —
verify the exact spec wording at build time.

Dec 2, 2026 (later) — owner review round IMPLEMENTED: rename, GPU
fix, API sequence, mipmap scene, new beat 1, book update; three-beat
build verified on the VM.

- RENAME executed: "What is an sRGB texture?" now stands in
  build_umbrella.py (EP_TITLE + docstring), script.md and the six
  translated script headers, panels.py / make_timings.py /
  make_subtitles.py docstrings and the make_subtitles.py
  subtitle-header stamp, this manifest's title line, Context.md
  (episode table + split note), series-episode-map.md,
  build-tools/gen_dashboard.py (dashboard.html regenerated,
  12,565 B), and the publishing checklist's Ep8 instance (heading,
  Title line, Facebook caption first line, Ep7 cross-link chain
  lines, thumbnail line, TOC corrected-text line). Dated historical
  mentions were left as-is everywhere. Intro cards regenerated
  (build-tools/make_intro_cards.py); publishing assets re-extracted
  from the new 6.5 s frames (ep8-youtube-thumbnail.png 1280×720,
  ep8-reel-cover-introcard.png 720×1280). The live Facebook TOC
  post was NOT touched (patch at launch, per the checklist).
- GPU LINE: the texture beat was re-recorded whole with the
  singular line ("A modern G P U implements the s R G B curve in
  hardware, …"), Rueful Umbrella, 132.56 s take. ASR readback
  verifies the sentence verbatim; captions display "A modern GPU
  implements the sRGB curve in hardware," via the existing DISPLAY
  chain. Superseded takes: beat1-pre-singular.bak.mp3 (the spliced
  plural take), beat2-pre-renumber.bak.mp3 (the re-record before
  its trim, under its new beat number).
- NEW BEAT 1 — "When do you use an sRGB texture?" (owner: the why
  first, then the how; the old beats are now 2–3). 192 words,
  written from the owner's tl;dr: the Ep7 pointer, the rule (sRGB
  texture in + sRGB framebuffer out, usually both, everything
  between stays linear), linear wanted the moment any 3D shading
  starts, then the sphere proof. Full take 66.6 s
  (audio-umbrella/beat1.mp3). Because the pointer now lives in
  beat 1, the texture beat's own framing sentence was trimmed from
  its head at the measured pause (raw 8.580 s; take 132.56 →
  123.98 s) — beat 2 now opens "None of this is just theory.", and
  the six translation lists dropped their framing sentence to stay
  1:1. Visual (make_clips.py b1): the three-box pipeline diagram
  building under the rule, then two lit spheres (numpy, R=230,
  L=(0.85,−0.20,0.49) normalized) — linear shading vs gamma-space
  shading, gold band on N·L = 0.5 on both, cyan band where half
  actually lands in gamma space. Math verified against the render:
  at N·L = 0.5 linear shading gives 0.50 linear → code 188;
  gamma-space shading gives code 128 = 0.214 linear ("0.21" on
  screen); half (188) appears in gamma space only at N·L = 0.7354.
  The beat's translations are PENDING (see Inputs): the translated
  subtitle tracks carry beats 2–3 only, and the dubs will need the
  beat recorded in all five dub languages when translated.
- API SEQUENCE (now beat 2's opening, make_clips.py): three
  stacked panels build in staggered over the API passage (fitted
  1.2–19.1 s; API sentence 2.565–13.609) — API name → gold arrow →
  cyan chip with the sRGB view format → spec reference fading in
  ("Vulkan® Specification — VkFormat" / "Metal — MTLPixelFormat ·
  Apple Developer Documentation" / "Direct3D — DXGI_FORMAT ·
  Microsoft Learn") — then the three arrows converge on the bottom
  bar "fixed-function hardware — the exact conversion, for free".
  Chips are DejaVu Bold 29 (the 38-char Direct3D chip measures
  1,044 px; ≥16 px in the 720 px portrait band), stacked vertically
  per the legibility rule. Frame-verified in the landscape frames
  and in the portrait final (banner + chips + caption together).
- MIPMAP SCENE (beat 2's filtering window, fitted ≈78.4–100.6 s):
  the checkerboards now tell the mip story. Correct path: step
  chips "1 · decode sRGB → linear" (cyan) and "2 · generate
  mipmaps" (gold); the level-0 caption flips "codes 0 / 255" →
  "linear 0 / 1" with a cyan outline at the decode moment; the
  chain builds level by level (0.5 at every level) and settles on
  the 188 swatch, captioned "0.5 linear, encoded". Wrong path: red
  chip "no decode — average the codes"; the chain settles at 128,
  "only ≈ 0.21 linear — too dark". Narration unchanged; the
  filtering sentence's second half now plays over the post-scene
  window (two panels + the two result swatches side by side).
- PIPELINE GENERALIZATIONS: make_timings.py's beat loop and
  make_subtitles.py's seg_durs() had the two-beat count hardcoded
  (range(1, 3)); both now derive from len(panels.DISPLAY). New
  TAIL_PAD = {1: 0.480, 2: 0.480} in panels.py, build_umbrella.py
  and make_clips.py (beat 3 keeps no pad, as before).
- BUILD (VM verification build; owner rebuilds on the Mac):
  segments 72.871 / 135.241 / 123.443 s; plains 331.576 s landscape
  / 331.654 s portrait; finals with intro/outro 348.600 s /
  348.666 s; exactly 7 subtitle streams in each final (EN 101
  cues; fr/es/it/pt/zh/pa 69/69/69/66/51/58 cues, beats 2–3 only).
  Joins measured in the built landscape final: 1→2 gap 0.735 s at
  −49.2 dBFS gap RMS; 2→3 gap 0.689 s at −51.2 dBFS (11 ms under
  the 0.70–0.90 audit band's floor; clean take-end, no clipped
  word — left as-is); both gaps 0.00% exact-zero samples, longest
  zero run 0.000 s — the room-tone bed carries both joins.
  Frame-verified in the finals: intro cards (new title), beat-1
  pipeline + spheres (landscape and portrait band, persistent
  banner), beat-2 API sequence and mip scene, portrait burned
  caption of the GPU sentence. Chapters updated: 0:10 When do you
  use an sRGB texture? / 1:22 sRGB Texture Sampling / 3:38 sRGB
  Framebuffer Blending (chapters.md + checklist).
- BOOK: the beat was mirrored into the manuscript the same day —
  Google Doc SDR tab, new Heading-2 section "When do you use sRGB
  textures and framebuffers?" after the graphics-API section
  (before "Y'CbCr"), two paragraphs with bold lead-ins, verified by
  re-reading the tab; the passage is recorded in
  files/doc-review/ep8-when-to-use-addition-draft-2026-12-02.md.

- BEAT-1 TRANSLATIONS (Dec 2, 2026, drafts for owner review): beat 1
  ("When do you use an sRGB texture?") translated into all six
  subtitle languages and inserted into script.<lang>.md before Beat 2;
  23 beat-1 cues prepended to each subtitle track on the EN timings
  (0.000–71.804 s; beat-2 first cue still at 72.871 s). Totals now:
  fr 92, es 92, it 92, pt 89, zh 74, pa 81 cues (was 69/69/69/66/51/58,
  beats 2–3 only). All six files independently verified: sequential
  numbering, strictly increasing timestamps, first cue at 0.000 s.
  Conventions kept: ES neutral tú; PT matched the file's existing
  European forms for episode consistency (beats 2–3 already use
  "descodifica"/"desmontámos"/"numa") — a Brazilianization pass, if
  wanted, should cover the whole PT track at once; ZH Simplified,
  Mandarin read; sRGB/GPU/API/Vulkan/Metal/Direct3D kept Latin.
  "The falloff lies" rendered idiomatically per language (FR "La
  décroissance ment."; ES "La caída de brillo miente"; IT "La caduta
  inganna."; PT "A queda mente."; ZH "这种衰减在说谎。"; PA "ਫਾਲਆਫ
  ਝੂਠ ਬੋਲਦਾ ਹੈ।"). No dubs recorded — beat-1 dubs (fr/es/it/pt/zh)
  are still pending, a separate later step. Studio SRTs: the pipeline
  generates a Studio-offset SRT for English only
  (srgb-hardware.en.studio.srt, already includes beat 1); no
  per-language studio files exist. Pre-existing beats 2–3 lines over
  the 42-char aim (up to 84 chars, incl. one ZH beat-3 line at 37
  chars vs the 36 aim) were left untouched.

- Dec 2, 2026 (Portuguese split into two tracks — owner decision): Portuguese is now TWO separate subtitle/script tracks, pt-BR and pt-PT. Audit of this episode's existing Portuguese: EUROPEAN (evidence: "função por troços", "fazer batota", "demasiado", heavy enclisis; "você" used for direct address). The existing files were renamed script.pt-pt.md and subtitles/ep18-srgb-hardware.pt-pt.srt; a new Brazilian variant covering all 3 beats was created by register adaptation (sentence segmentation and cue timestamps preserved exactly): script.pt-br.md (42 sentences) and subtitles/ep18-srgb-hardware.pt-br.srt (89 cues). Pipeline updated: make_subtitles.py now carries PT_BR + PT_PT — this also BACKFILLED the generator's empty PT beat-1 slot from the shipped script — and join_umbrella.py embeds 8 mov_text streams in future builds. Beat-1 dubs in all languages remain pending (separate step).

- Dec 4, 2026 (subtitle defect found + fixed; YouTube re-upload): the Dec 2, 2026 beat-1 translation drafts recorded above lived in the script.<lang>.md files, but the subtitle generator's inline lists in make_subtitles.py were still empty for beat 1 in fr/es/it/pa/zh — and since the generator rewrites the script files from its lists on every run, the shipped subtitle tracks silently carried beats 2–3 only (first translated cue at 72.871 s; pt-BR/pt-PT unaffected, their lists were already filled). The first YouTube upload's translated studio tracks were worse: derived from pre-split Ep7 material, they carried Ep7's script text. Fix (Dec 4, 2026): the five empty beat-1 lists were filled with 9-sentence translations aligned 1:1 with the English (fr 198 words; es 190; it 177; pa 192; zh 345 characters), make_subtitles.py regenerated all scripts and SRTs (fr 91, es 90, it 90, pa 77, zh 67 cues; every fixed language's first cue now at 0.000 s), and the Mac finals were rebuilt. The same evening, after the owner's capital-T title ruling, the episode was re-uploaded to YouTube with the corrected intro card and the corrected subtitle tracks: new video https://youtu.be/_SLffTbVN1E; the first upload (https://youtu.be/7Gl5PQGgsY8) was deleted once the new one verified live.

- Dec 5, 2026 (three visual fixes + final re-upload): the owner's review of the published cut found three visual defects, all fixed in make_clips.py. (1) Beat 1's twin spheres were lit from the side and read as vertical half-lit eggs; the light in _sphere_field is now directly overhead — L = (0.0, −0.8721, 0.4894), keeping the old light's out-of-plane tilt so the projected contours stay shallow ellipses — making the N·L = 0.5 contour a horizontal band, with the gamma sphere's halfway contour (N·L = 0.7354) sitting visibly higher (68 px in the landscape render); values and captions unchanged (188 vs 128). (2) Beat 3's blend bars met at a seam, leaving the gamma fringe a hairline; the overlap now starts at x 64 of the 530 px bar with the fragment's coverage feathering in over a 300 px smoothstep ramp, so the linear bar shows a smooth blend across a real area and the gamma bar a broad dark band across the whole overlap zone. (3) Beat 3's yellow pipeline highlight cycled free-running ((t % 7.0)) out of sync with the narration; it is now driven by the ASR word onsets in timings.json for the write-path sentence (Stored at the sentence start, Decode on "decodes", Blend on "blends", Encode on "re-encodes"), with highlight OFF as the fallback if timings are unavailable — the free-running cycle is removed. Clips re-rendered at 30 fps (durations unchanged), finals rebuilt (348.60 s landscape / 348.67 s portrait, 8 subtitle tracks), and the episode re-uploaded to YouTube on Dec 5, 2026 as https://youtu.be/NSF2hO-BajU; the Dec 4 upload (https://youtu.be/_SLffTbVN1E) was deleted once the new one verified live (playlist Ep1 → Ep8, Ep7 chain re-pointed). NSF2hO-BajU is the current Ep8.


## Capitalization pass — Dec 7, 2026

Series-wide on-screen-text capitalization audit (files/doc-review/capitalization-audit-series-2026-12-07.md): 20 defective strings corrected in this episode's sources (Title Case for titles/headers/diagram titles, sentence case for sentence-style labels, canonical forms). Text-only change — no layout, timing, narration or audio changes. Rebuild pending; re-upload of the published episode is HELD (owner decision Dec 7, 2026 — fix everything, do not re-upload yet).
