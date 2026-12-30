# Series localization pipeline — fr, es, it, pt, zh, pa

Goal: regenerating an episode in another language = translate ONE text file + run the build.
No re-generating visuals, no re-editing video by hand.

## The rules (apply to every new episode, starting now)

1. **Visuals carry no language.** Generated clips must be requested text-free wherever
   possible (no titles, no labels baked in). Any clip that does contain baked-in English
   text is flagged in the episode manifest as `text-baked: yes` — those are the only
   visuals that would ever need a second look for a localized version.
2. **All words live in text files.** Narration, on-screen titles, overlay labels and
   subtitles are strings in the episode's script file, keyed by chapter ID:
   `script.en.md`, `script.fr.md`, `script.es.md`, `script.it.md`, `script.pt.md`,
   `script.zh.md`, `script.pa.md`. Same chapter IDs in every language.
3. **Assembly is language-parameterized.** The build loops each chapter's visual to the
   length of THAT language's narration, so an episode's runtime adapts automatically:
   fr/es/it/pt narration typically runs 15–25% longer than en; zh is comparable.
   Nothing is timed by hand.
4. **Subtitles come free.** Chapter timings from the build produce a sidecar .srt per
   language. Always ship subtitles — for pa they are (for now) the main channel, see below.
5. **Numbers are spelled out in narration text** (TTS reads words, not digits, reliably),
   while formulas and units stay symbolic in overlays (256, 2^n, nm are universal).
6. **Idioms are flagged, not improvised.** Source scripts mark idioms with [idiom] so the
   translator makes one conscious choice per language. Running list: "color hell",
   "back-paddling", "show-stopper", "battle scars". Keep a consistent rendering per
   language in the glossary.
7. **Names stay names.** "François Coulombe" and the series title stay in Latin script in
   every language (branding). The intro sting therefore needs NO localized versions:
   cover + series title + author name only, nothing language-specific.
8. **Fonts are already covered.** This machine has Noto Sans/Serif CJK (zh) and
   Noto Sans Gurmukhi (pa) installed, so overlays and burned-in subtitles render
   correctly in all six languages. All six are left-to-right; no RTL handling needed.

## Formats — every episode ships in two shapes (decided Nov 25, 2026)

- **Landscape 1280x720** for YouTube.
- **Portrait 720x1280** for social (Reels / Shorts / TikTok).
- No source regeneration needed: portrait is produced at assembly. The sting gets a
  true portrait layout (cover on top, stacked title below). Episode bodies get the
  standard blurred-pad treatment: the landscape picture sharp and complete in the
  middle, a blurred, darkened enlargement of itself filling the frame behind it.
  Nothing is cropped, so diagrams and labels survive intact.
- Rule for future clips: keep the important action centred — the middle band is
  what a viewer focuses on in portrait, and centre-cropping stays possible later
  only if the subject lives in the middle.

## Voice support reality check (TTS used for narration)

- Supported: French, Spanish, Italian, Portuguese, Chinese — narration regenerates
  the same way as English. (Portuguese subtitles/scripts are TWO tracks since
  Dec 2, 2026: pt-BR and pt-PT — see Context.md, Languages.)
- NOT supported: Punjabi. The speech synthesizer refuses pa (same for ur, fa, ru…).
  Punjabi plan until that changes: subtitles + overlay text in Gurmukhi, with either
  the English voiceover, a human-recorded voiceover dropped into the same chapter
  slots, or a different TTS engine sourced later. The build does not block on it:
  chapters are audio files in slots, any source works.

## Per-episode folder layout

    i18n/<episode-slug>/
      manifest.md      — chapters: ID, visual clip file, text-baked flag, audio slot
      script.en.md     — source of truth (other languages mirror its chapter IDs)
      script.<lang>.md — translations, added per language
      build notes      — voice used, pace, any per-language fixes

## Glossary

See glossary.md — one agreed rendering per technical term per language, so
"quantization" doesn't become three different words across episodes.
Draft status: machine-drafted Nov 25, 2026; a native-speaker pass is recommended
before publishing, especially for pa where technical vocabulary is often borrowed
from English in practice.
