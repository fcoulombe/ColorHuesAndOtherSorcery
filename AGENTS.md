# AGENTS.md — working in this repository

Context for an LLM (or a human) picking up the **Color, Hues, And Other
Sorcery** build source. The human-facing overview is `README.md`; this
file is the operational companion — how the pipeline fits together, the
rules the code already enforces, and the standards a change has to meet
before it counts as done.

`Context.md` at the root is the production notebook: a dated log of
decisions, audits and fixes kept while the series was made. It is the
deepest record of *why* things are the way they are, but it is a log,
not a spec — this file distills the parts that are still load-bearing.
`series-episode-map.md` is the episode index.

## What this is

A video series by François Coulombe explaining color science for
computer graphics — color models and spaces, gamma and sRGB, dynamic
range, HDR, displays, projectors, paint — one short episode at a time.
Each episode is built end-to-end from its own folder: narration script,
programmatic diagrams and animated clips, recorded narration, burned
and sidecar captions, and two native video cuts (landscape 1280×720,
portrait 720×1280). The series is adapted from the author's book
manuscript; the manuscript document itself is not part of this
repository — each episode folder keeps the extract it was authored
from as `source.md` (reference only, do not edit it).

## Pipeline architecture

1. **Authoring** — `episodes/<slug>/script.md` holds the narration.
   `panels.py` draws the diagrams programmatically (PIL/numpy) and
   carries the text in two forms: `NARR` (the exact strings sent to
   the TTS, with letter-spelled forms like "G P U" so the voice reads
   them correctly) and `DISPLAY` (the same sentences in normal
   spelling — the source for captions and subtitles). `make_clips.py`
   renders animated sequences frame by frame into `clips/`.
2. **Narration** — recorded with an external TTS CLI
   (`build-tools/umbrella_record.py`, configured by the `CHAOS_TTS_BIN`
   environment variable) into `episodes/<slug>/audio-umbrella/`. The
   audio is not stored in this repo (see "Bring your own LLM" below).
3. **Segment build** — `build_umbrella.py` combines panels, clips and
   narration into per-beat segments, burns the captions, normalizes
   loudness to −16 LUFS, and pads segment tails with a room-tone bed at
   the narration's own floor level — never bare digital silence.
4. **Join** — `join_umbrella.py` assembles the segments with the
   episode's intro card and outro into the finals, in both
   orientations. Portrait is rendered natively, never reframed from
   landscape, and its content matches the landscape cut factually.
5. **Subtitles and dubs** — `make_timings.py` (present in the newer
   episodes) measures ASR word onsets into `timings.json`;
   `make_subtitles.py` holds the sentence-aligned translations and
   writes the `.srt` tracks in `subtitles/`. The `dub-<lang>/` folders
   hold translated scripts, voice casting notes and assembly scripts
   for the dubbed audio tracks.

`build_all.py` at the root drives build → subtitles → join per episode
(`--marathon` also concatenates the series review cuts). `build-tools/`
holds the shared generators (intro/outro cards, sting), the narration
recorder and the output verifier (`build-tools/umbrella_verify.py`).

## Episode folder layout

Canonical files (not every episode has every one — the older episodes
time captions by word share and have no `make_timings.py`):

| file | role |
|---|---|
| `source.md` | manuscript extract the episode was authored from (reference only) |
| `script.md` / `script.<lang>.md` | narration text, English + translations |
| `panels.py` | programmatic diagrams + `NARR`/`DISPLAY` text + caption rendering |
| `make_clips.py` | animated sequences, rendered to `clips/` |
| `build_umbrella.py` | segment build (panels + clips + narration → segments) |
| `join_umbrella.py` | join segments + intro card/outro into the finals |
| `make_timings.py` / `timings.json` | ASR word onsets for caption timing |
| `make_subtitles.py` | sentence-aligned translations → `subtitles/*.srt` |
| `manifest.md` | the episode's inputs, decisions and known issues |
| `chapters.md` | chapter titles + timestamps for publishing |
| `subtitles/` | generated `.srt` tracks (incl. the intro-shifted "studio" English track) |
| `dub-<lang>/` | dub scripts, casting notes, assembly scripts |
| `audio-umbrella/`, `out/` | recorded takes and build outputs — **not in the repo** |

## Build rules

- **Dependencies: Python 3 + PIL + numpy + stdlib only**, plus a full
  ffmpeg build (on macOS, Homebrew's `ffmpeg-full` — the stock ffmpeg
  has no libass, so the `subtitles` filter is missing and portrait
  builds fail). Do not add third-party Python dependencies to the
  build path.
- Build one episode:

  ```sh
  python3 clean_all.py <slug>
  PATH=/opt/homebrew/opt/ffmpeg-full/bin:$PATH python3 build_all.py <slug>
  ```

  (The `PATH=` prefix is for macOS; on Linux a full ffmpeg on the PATH
  is enough.)
- **The segment cache is duration-based.** `build_umbrella.py` reuses
  a cached segment whose duration matches, so a change to narration,
  titles, captions or margins that does not change durations silently
  does nothing until the stale segments are deleted. That is what
  `clean_all.py` is for — run it before `build_all.py` whenever
  content changed without a duration change.
- **Clips are not re-rendered by clean or build.** After editing
  `panels.py` / `make_clips.py` sources, re-run the episode's
  `make_clips.py` explicitly, then clean + build.
- The assembled "plain" episode files are stream-copy concats whose
  audio carries small timestamp gaps at the segment joins. Any
  decode → re-encode must pass the audio through `aresample=async=1`,
  or the narration drifts against the picture.
- Repository hygiene: no absolute paths from a local machine, no
  personal identifiers, no manuscript text beyond the per-episode
  `source.md` extracts already here. (The renderers' operating-system
  font paths are the documented exception — see the README caveats.)

## Visual and editorial standards

These are enforced by the code and by the review history in
`Context.md`; a change that breaks one is not done, however clean the
diff looks.

- The visual must depict the actual concept being narrated. Movement
  must be the diagram itself animating — **no Ken Burns** drifting,
  panning or zooming of stills.
- Programmatic clips render at a **true 30 fps** — unique frames, no
  frame-duplication upconverts.
- Every sub-topic opens with on-screen text naming it. The names come
  from the manuscript's sub-section names (listed per episode in
  `series-episode-map.md`), never from planning vocabulary: no
  "Beat N" or similar ever reaches the screen.
- **In-episode text is white.** No orange text in panels, clips,
  headers or overlays; orange survives only in the logo/cover artwork
  and the intro/outro cards, and in diagram elements whose colour
  matches the data they annotate. Titles, headers and diagram titles
  are Title Case; sentence-style labels and annotations use sentence
  case with a capital first word; canonical forms for proper nouns,
  acronyms and standard names are preserved (e.g. sRGB, Rec. 709).
- Portrait: the subsection title banner **persists for the whole
  subsection**; landscape keeps brief headers. Portrait banner ink
  stays inside the safe margins (x 72..648 of the 720-wide frame) with
  shrink-to-fit at the renderer, and the burned portrait captions sit
  at MarginV 330, clear of the bottom social-UI zone.
- Information-dense pages appear whole from the first frame — no
  progressive reveal; emphasis follows the narration on the element
  itself.
- When the spectral locus is the subject of a beat, no gamut triangle
  is drawn inside it.
- **Verify in the render, not just the source.** A fix counts when the
  rendered frames or the built segment show it: frame-grab the
  affected beats, check durations and stream layout, run
  `build-tools/umbrella_verify.py`. Fix defects at the source (the
  generator code), never by patching outputs.

## Bring your own LLM

The series is produced with LLM assistance, and the pipeline is
designed so that any LLM can perform the AI steps:

- **Touchpoints:** drafting and adapting episode scripts; translating
  the scripts and producing the sentence-aligned subtitle text in
  `make_subtitles.py` (against the glossary in `i18n/`); QC passes —
  ASR read-backs of the recorded narration, caption-timing checks,
  consistency sweeps.
- **Every AI step is file-in / file-out** — text in, text out, and the
  text is what gets committed. No model call happens inside the build.
  The default mode is manual: paste text into a chat model (or a local
  model) and paste the result back into the files. An optional
  endpoint can be configured for future tooling via
  `CHAOS_LLM_BASE_URL` / `CHAOS_LLM_API_KEY` / `CHAOS_LLM_MODEL` (see
  the stub in `build-tools/llm_config.py`); unset = manual.
- **What an LLM cannot do here:** the narration voices are a separate,
  non-pluggable piece — a proprietary TTS voice catalog reached
  through the external `tts` CLI (`CHAOS_TTS_BIN`). The voices are not
  interchangeable with the LLM layer, and the recorded audio is not in
  this repo, so a fresh clone can rebuild every visual and subtitle
  but needs locally recorded takes for a complete final.

## Licensing

Code is MIT (`LICENSE`); episode scripts, subtitle text and written
docs are CC BY 4.0 (`LICENSE-content.md`). The show name "Color, Hues,
And Other Sorcery" and the cover art/logo are **not** licensed under
either — all rights reserved on the branding. Third-party and
generated assets are listed in `NOTICE`.
