# Color, Hues, And Other Sorcery

The build source for **Color, Hues, And Other Sorcery**, a video series by
François Coulombe that explains color science for computer graphics — color
models and spaces, gamma and sRGB, dynamic range, HDR, displays, projectors,
paint — one short episode at a time.

- YouTube: https://www.youtube.com/channel/UCFpOE1dInU0ZuboeaW1r-zQ
- Facebook Page: https://www.facebook.com/ColorHuesAndOtherSorcery
- Series playlist: https://www.youtube.com/playlist?list=PLWO5bX6m1JgA

The series is adapted from the author's book manuscript *Color Science for
Computer Graphics*. The manuscript itself is not part of this repository;
what is here is everything that turns the episode scripts into finished
videos: the render code, the build pipeline, the scripts and the subtitles.

## How an episode is built

1. **Authoring** — each episode lives in `episodes/<slug>/`: a `script.md`
   (the narration text), `panels.py` (the diagrams, drawn programmatically
   with PIL/numpy) and `make_clips.py` (animated sequences, rendered frame
   by frame at a true 30 fps).
2. **Narration** — the script is recorded with an external text-to-speech
   CLI (see `build-tools/umbrella_record.py`; the tool is configured with
   the `CHAOS_TTS_BIN` environment variable). The recorded takes are audio
   files and are **not** stored in this repo.
3. **Segment build** — `build_umbrella.py` in each episode folder combines
   panels, clips and narration into per-beat segments, burns the captions,
   and normalizes loudness to −16 LUFS.
4. **Join** — `join_umbrella.py` assembles the segments with the episode's
   intro card and outro into the final episode, in two native cuts:
   landscape 1280×720 and portrait 720×1280 (portrait is rendered natively,
   never reframed).
5. **Subtitles and dubs** — captions are timed from ASR-measured word
   onsets (`make_timings.py`, `make_subtitles.py`). Each episode ships
   subtitle tracks in seven languages beyond English; the `dub-<lang>/`
   folders hold the translated scripts, voice casting notes and assembly
   scripts for the dubbed audio tracks.

Shared tooling lives in `build-tools/` (intro/outro card and sting
generators, the dashboard generator, the narration recorder). `Context.md`
is the project's production notebook; `series-episode-map.md` is the
episode index; `publishing/` holds the release checklists and plans.

## Build one episode

Requirements: Python 3 with **PIL** and **numpy** only, plus a full
**ffmpeg** build on the PATH.

```sh
python3 clean_all.py ep1-intro
PATH=/opt/homebrew/opt/ffmpeg-full/bin:$PATH python3 build_all.py ep1-intro
```

(The `PATH=` prefix is for macOS/Homebrew's `ffmpeg-full`; on Linux a full
ffmpeg on the PATH is enough.) Episode slugs and numbers are in
`series-episode-map.md`; `build_all.py --help`-style usage is documented at
the top of `build_all.py` and `clean_all.py`.

Two honest caveats:

- Narration audio is not in this repo (see step 2), so a clone can rebuild
  every visual and subtitle but needs locally recorded takes in
  `episodes/<slug>/audio-umbrella/` for a complete final.
- The renderers load DejaVu Sans / DejaVu Sans Bold from the standard
  Linux system font path (`/usr/share/fonts/truetype/dejavu/`). The intro
  cards use the bundled Inter SemiBold (see `NOTICE`).

## AI-assisted workflow — bring your own LLM

The series is produced with LLM assistance, and the pipeline is built
so that **any** LLM can perform the AI steps:

- **Script drafting and adaptation** — episode scripts are drafted and
  adapted from the manuscript as plain text files
  (`episodes/<slug>/script.md`).
- **Translation and subtitle generation** — the translations held in
  each episode's `make_subtitles.py` are sentence-aligned text,
  produced with an LLM against the glossary in `i18n/`; the same step
  produces the per-language `script.<lang>.md` files.
- **QC passes** — ASR read-backs of the recorded narration,
  caption-timing checks and consistency sweeps run over the text and
  the built outputs (see `build-tools/umbrella_verify.py`).

The key design fact: **every AI step is file-in / file-out** — text
in, text out, and the text is what gets committed. No model call
happens inside the build, so the workflow is model-agnostic: a chat
model used by hand, a local model, or an API endpoint all work the
same way. The default is manual — paste text in, paste the result
back. For future tooling, an optional endpoint can be configured with
the `CHAOS_LLM_BASE_URL` / `CHAOS_LLM_API_KEY` / `CHAOS_LLM_MODEL`
environment variables (see the stub in `build-tools/llm_config.py`);
unset, everything stays manual.

One piece is **not** pluggable this way: the narration voices come
from a proprietary TTS voice catalog, reached through the external
`tts` CLI (`CHAOS_TTS_BIN`, step 2 above). The voices are a separate
piece from the LLM layer, and the recorded audio is not in this repo.

## Repository layout

```
build_all.py / clean_all.py   series-wide build drivers
build-tools/                  sting/outro/intro-card generators, TTS recorder
episodes/<slug>/              one folder per episode: code, script, subtitles
i18n/                         translation glossary
infographics/                 episode-page infographic generator
publishing/                   release checklists and platform plans
Context.md                    production notebook (the dated decision log)
AGENTS.md                     working context and rules for LLM agents
series-episode-map.md         episode index
cover-art-video.png           show artwork used by the sting/outro builders
cover-page-image.png          show artwork (master cover)
```

## Licence

- **Code** — all software in this repository (build tooling, episode
  generators, every `.py` file): **MIT License** — see `LICENSE`.
- **Creative text** — the episode scripts (`episodes/*/script*.md`,
  including translations), the subtitle texts (`episodes/*/subtitles/`),
  and the written documentation: **CC BY 4.0** — see `LICENSE-content.md`.

The show name "Color, Hues, And Other Sorcery" and the cover art/logo are
**not** licensed under either licence — all rights reserved on the
branding. The narration voices and the sting music are generated audio
assets (not distributed in this repo), and the published videos are not
covered either. Third-party components are listed in `NOTICE`.
