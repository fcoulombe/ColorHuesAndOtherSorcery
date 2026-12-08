# Episode 22 — Display Fundamentals — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 make_clips.py` (programmatic clips, beats 1/2/5), then
`python3 build.py` to rebuild every output into `out/`, and
`python3 make_subtitles.py` for translated scripts + SRTs.

## Inputs
- `source.md` — verbatim manuscript ("Displays" tab). Do not edit. It also
  contains the Projectors/Screens deep-dives, which are Episodes 11/12;
  this episode covers Contrast Ratio, CRT, and an overview of both.
- `script.md` — narration paraphrased from source.md, 460 words, 5 beats.
  CRT wording (owner-approved, overrides the Doc): "excellent /
  near-perfect blacks" (not "perfect blacks") and "limited max
  resolution" (not "low resolution"). Spaced TTS spellings in
  panels.py NARR; DISPLAY carries caption text.
- `clips/beatN.mp4` — 1280x720, 10 s, text-free generated or programmatic:
  - beat1 (programmatic, make_clips.py): white patch + black patch,
    contrast ratio counting 1,000:1 → 1,000,000:1 (log sweep), grey ramp
    below gaining visible steps (4 → 32). Programmatic labels are part of
    the diagram (language-neutral numbers; headers carry the words).
  - beat2 (programmatic): CRT schematic — electron gun in a vacuum tube,
    beam sweeping the phosphor screen, scanlines painted line by line,
    3 raster cycles per clip. Plus `clips/beat2-atmospheric.mp4`
    (generated, archived alternate, unused): "A glowing vintage CRT
    television in a dark room, curved glass screen showing colorful
    abstract scanline patterns flickering softly, warm phosphor glow
    illuminating the darkness, cinematic, no people, no text".
  - beat3 (generated, media.generate_video): "A projector beam cutting
    through darkness in a dark room, bright cone of light from a small
    projector throwing a colorful abstract image onto a large blank
    white screen, dust particles drifting in the beam, cinematic, no
    people, no text" — raw render kept as media-generation-*.mp4.
  - beat4 (generated): "A wall of many glowing television screens and
    monitors in a dark room, each showing colorful abstract gradients and
    images, the screens slowly brightening together, cinematic, no
    people, no text" — raw render kept alongside.
  - beat5 (programmatic): trade-off chart — rows CRT / PROJECTOR /
    SCREENS × columns BLACKS / BRIGHTNESS / SIZE / VALUE, bars growing
    staggered per technology as the narration names the trade.
  - Portrait clips: beats 1/2/5 native 720x1280 renders from
    make_clips.py; beats 3/4 blurred-fill portrait renders of the
    generated clips (full frame, nothing cropped).
  - text-baked: no for generated clips; programmatic clips carry diagram
    labels/numbers only (see beat1/2/5 notes above).
- `audio/beatN.mp3` — TTS narration, Helio (avocado_v2:MAI_03) via
  `/opt/hatch/bin/tts speak --voice avocado_v2:MAI_03 --output …`.
  Raw durations: 30.91 / 32.83 / 30.89 / 31.92 / 33.53 s.
- Series assets (shared, `../../episode/`): sting/outro MP4s (48k),
  cover `../../cover-page-image.png`.

## Build (build.py — adapted from Episode 6)
1. Per beat: loop clip to narration length, atempo 0.92, stereo 48 kHz,
   topic header overlay (~2.9 s, inside the beat; headers: "Contrast
   Ratio", "TV / CRT tube", "Projectors", "Screens", "The pattern: no
   free lunch") → `out/seg/segN.mp4`.
2. Concat → `out/ep10-display-fundamentals-episode-landscape.mp4`;
   sting + 2.5 s title card (EPISODE 10 / "Display Fundamentals") →
   `-with-intro.mp4`; + outro → `-with-intro-outro.mp4`.
3. Portrait (new pattern): NO persistent panel — the portrait visual
   fills 720x1280, header at beat start, .ass captions (word share)
   burned in → portrait-native + with-intro + with-intro-outro.

## Subtitles (make_subtitles.py)
- `script.fr/es/it/pt/zh/pa.md` — machine drafts, sentence-aligned 1:1
  with English (29 sentences), glossary renderings for display/screen.
  Punjabi has no TTS by design; subtitles are its primary channel.
- `subtitles/ep10-display-fundamentals.<lang>.srt` — 7 languages,
  29 cues each, last cue ends 174.00 s in every language (timed to the
  plain episode).

## Verification (Nov 26, 2026)
- All 6 outputs probed: landscape 1280x720, portrait 720x1280, audio
  stereo 2ch 48 kHz everywhere. Durations: plain 174.09 s landscape /
  174.12 s portrait; with-intro 182.62 / 182.66 s; with-intro-outro
  188.62 / 188.66 s. Segment durations 33.60 / 35.70 / 33.60 / 34.70 /
  36.47 s (= raw TTS / 0.92).
- Volumedetect on the landscape with-intro-outro, windows 0+30, 60+30,
  120+30, 150+38 s: mean -21.5 / -31.7 / -31.8 / -23.8 dB, max -4.1 /
  -9.8 / -9.9 / -4.0 dB — no silent window.
- Frame grabs in `verify/` (viewed): land/port beat1 (contrast ratio
  mid-count at 251,188:1, patches + stepped grey ramp), land/port CRT
  at beat offsets 38 s vs 43 s (raster clearly advanced — beam lower,
  ~2x the scanlines painted; animation confirmed, no Ken Burns),
  land beat5 (trade-off bars mid-growth). Portrait: full-frame visual,
  burned-in captions, no persistent panel.
- Build note: the runtime restarted twice mid-build; the delivered
  outputs were finished by `resume_build.py` (the portrait/title/join
  half of build.py, reusing the verified landscape segments). build.py
  itself is unchanged and remains the from-scratch path.

## Known issues / imperfections
- CRT diagram: the "PHOSPHOR SCREEN — scanlines painted line by line"
  caption under the tube is clipped at the right frame edge in both
  orientations (text wider than the frame). Supplementary label only —
  the topic header and narration carry the point. Fix = shorten/move
  the label in make_clips.py beat2 and re-render beat 2.
- Portrait beat 1: the white and black patches abut each other and
  their labels share one line ("BRIGHTEST WHITE DARKEST BLACK") —
  legible but tight.
- Beat 5 chart's fourth column is labelled VALUE (cost/value trade)
  rather than COST.
- Generated beats 3/4 portrait versions are blurred-fill renders of the
  landscape clips (full frame, nothing cropped), not native portrait
  generations.

## Mac sync
- DONE Nov 26, 2026: Mac was online. All deliverable files copied to
  /Users/fcoulombe/src/ColorScienceBook/episodes/ep10-display-fundamentals/
  (scripts + translations, build/make scripts, panels.py, audio,
  clips incl. portrait, subtitles, title cards, panels/*.ass, and all
  6 out/*.mp4; each output <50 MB, no splitting). Intermediates skipped
  (frame dirs, seg/pseg, logs, verify stills, resume_build.py).

## Beat 5 redesign (Nov 26, 2026)
- Owner screenshot of the old beat 5: the clip's baked-in title
  "EVERY DISPLAY IS A TRADE…" collided with the build's header chip
  ("The pattern: no free lunch"), and the comparison grid was mostly
  empty black boxes with sliver-thin bars. Beat 5 rebuilt from scratch.
- New visual (make_clips.py `beat5`, rendered by `render_seg` to the FULL
  37.38 s segment at 30 fps — it never loops): three technology cards
  (CRT / PROJECTOR / SCREENS), each with four chunky horizontal bars
  (BLACKS orange / BRIGHTNESS cyan / SIZE green / VALUE gold) with
  visible tracks, rounded pill fills and the attribute name at the left.
  NO baked-in title or footer — the header band stays completely clear
  for the build's header chip; no numeric values (qualitative lengths).
- Animation follows the narration (timings from word share): cards fade
  in; the four attribute rows establish one at a time as they are named;
  CRT activates (~0.40) — BLACKS sweeps near-full, SIZE a stub, others
  modest, other cards dim; PROJECTOR activates (~0.50) — SIZE sweeps
  near-full, BLACKS/BRIGHTNESS stay low under a subtle room-light wash
  over the card; SCREENS activates (~0.59) — all four settle mid-range;
  from ~0.69 all three cards rest at full brightness for the close.
- Bar levels, each tied to the episode's own words — CRT .95/.30/.12/.30
  (beat 2: "excellent, near-perfect blacks", "the picture was dim";
  beat 5: "won on blacks", "lost on size"); PROJECTOR .30/.35/.98/.45
  (beat 5: "win on size", "fight the room light"; beat 3: price swings
  with chip/source); SCREENS .60/.65/.55/.60 (beat 5: "split the
  difference"; beat 4: variants trade blacks vs brightness vs cost).
- Portrait layout compressed (cards end y≈1112) after a verification
  grab showed the burned-in captions touching the SCREENS card's VALUE
  row; captions now clear the cards entirely.
- Old clips backed up at the episode root: `beat5-grid.bak.mp4`,
  `beat5-grid-portrait.bak.mp4`.
- Verification: clips 1280x720 / 720x1280, 30 fps, 37.77 s (segment
  37.38 + headroom). Built seg5/pseg5 with build_umbrella.py's exact
  commands: both 37.376 s (old seg5 37.400 — 24 ms frame rounding),
  AAC stereo 48 kHz, silencedetect found no silence ≥2 s at −45 dB.
  Frame grabs viewed at establish / CRT / projector / screens / final
  in both orientations + built segments with header chip and captions:
  no title collision, bars chunky and legible, nothing overlapping.
  Landscape plain re-concatenated: 186.364 s (was 186.388; the −24 ms
  is the seg5 rounding).
- Build-environment note: a full `build_umbrella.py` run on this VM was
  OOM-killed twice in beat 2's split=5 xfade chain (the filter buffers
  ~5 copies of a 39 s 720p stream; 6 GB cell). Segments were therefore
  built one process at a time with the build's exact commands
  (beat 2's loop was assembled by pairwise xfades at the same offsets —
  19.2/28.4/37.6/46.8 s — then given the build's audio/header step;
  seg2 verified 39.133 s). The Mac build is unaffected.
- Pre-existing, NOT from this change: out/'s portrait plain cut and
  psegs 1–4 are stale (not from the Umbrella build); only pseg5 was
  rebuilt. A local `build_all.py ep10` regenerates everything.

- Capitalization pass (Nov 26, 2026, visual standard 11): sentence case applied to 1 on-screen string (make_clips.py beat 1 grey-ramp caption); clips re-rendered. Sources fixed only; plain cuts/joins rebuild via the local build_all.

## 2026-11-28 — format package rollout (caption position + intro card)
- Caption position: panels.py CAP_MARGIN_V and the .ass Cap style MarginV 54 → 330 (social safe zone, Ep1/Ep2 standard); panels/*.ass regenerated with write_ass — caption box bottom now y=975 (305 px above the frame bottom, clears the bottom-300px Reels/TikTok/Shorts UI zone). Verified by a beat-1 portrait test render through the build's own chain (verify-cappos/). Splitting algorithm, font and box style untouched.
- Portrait intro card regenerated with the fixed make_intro_cards.py (title block ends at or above y=920; measured on the settled 7 s frame, see verify-introcard/). Landscape card byte-identical, unchanged.
- Mac rebuild needs the seg/pseg cache-clear first (see build notes); the intro card needs no clear (feeds only the join).

- Nov 28, 2026 (title-first intro card rollout — owner approved the Ep1 pilot): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py. Hues NOT applied — the EPISODE_HUES demo table was zeroed for production, so the cards stay series orange pending the owner's hue verdict. Portrait settled frame (verify-introcard-v2/settled-7s.png) verified by bright-band scan: episode title is the topmost/strongest text (title glyphs y 478-592, above the acrostic at 631-843), and the whole block (title + acrostic + credit) ends at y=897 of 1280 — at/above the y=920 social-safe-zone standard. Cards are static inputs feeding only the join — no cache-clear needed; the episode picks the new card up on its next build. The series outro was mirrored to the new layout at the same time (see Context.md).

- Nov 28, 2026 (per-episode hue — GOLDEN-ANGLE system, owner-approved and applied): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py; this episode's hue rotation is 157.6° (accent lands at ~189.2° per the approved demo measurement). Verified on the VM: cards 10.00 s, portrait block ends at y=897, settled portrait frame PIXEL-IDENTICAL to the approved golden-angle demo render (episodes/ep1-intro/verify-huedemo-golden/cards/). Cards feed only the join — no cache-clear needed; the episode picks the hued card up on its next build. The series outro remains shared series orange (all joins hard-reference the shared outro asset; per-episode outros not wired — see Context.md).

- Nov 28, 2026 (per-episode HUED OUTRO — owner ruled "Hue the outros per episode too"): outro-card-landscape.mp4 + outro-card-portrait.mp4 generated in this folder by build-tools/make_outro_cards.py — the shared series outro video hue-rotated by this episode's golden-angle rotation (157.6°), silent audio stream-copied. Verified: 6.000 s, max volume −91 dB, settled-frame hue matches the approved demo's landed hue, portrait credit bottom y=897. join_umbrella.py uniformly patched (all 17 still byte-identical) to prefer the episode-local outro card and fall back to the shared outro when absent. Outros feed only the join — no cache-clear needed; the episode picks the hued outro up on its next build.

## 2026-11-28 — beats 2+3 "best of both worlds" rework (owner-approved)
- Owner verdict (Nov 28, 2026): beat 2's CRT explanation "very clear" but its images "very ugly and basic"; beat 3's projector explanation "not clear at all" but its images "really nice" — rework approved for beats 2 and 3 ONLY (beat 4 untouched).
- Beat 2 (CRT) — visual upgrade only, narration audio UNTOUCHED: clips/beat2.mp4 + portrait are now FULL segment-length programmatic renders (39.53 s; the render_seg pattern beat 5 already uses — the old 10 s loop unit could not carry ASR-timed labels; segment and episode durations unchanged). Glass envelope with sheen, electron gun with base pins and cathode heat glow, copper deflection coils, a glowing beam with impact spot that sweeps and paints the raster line by line (44 lines; picture = sky/sun/hills/house scene), refresh-band hold, a repaint pass on "paints whatever it is fed", dimming on "the picture was dim", beam off + phosphor afterglow decay into "nowhere to grow". A magnified RGB phosphor-triad inset tracks the beam. Labels CATHODE RAY TUBE / ELECTRON GUN / PHOSPHOR SCREEN land on ASR word onsets (faster-whisper small.en on the existing take, segment time: cathode 3.43 s, electron gun 7.17 s, phosphor 10.30 s). Old clips kept as clips/beat2.mp4.bak + portrait .bak. Portrait layout keeps all content above y~845 so the MarginV-330 caption box never touches the diagram.
- Beat 3 (Projectors) — narration rewritten + re-recorded, visual rebuilt:
  - OLD (34.248 s): "A projector takes the opposite approach: instead of building the picture inside a box, it throws light onto a blank screen across the room. Inside, two jobs are split apart. An imaging chip makes the picture, shaping the light pixel by pixel. And a light source makes the colour, whether that is a lamp, L E Ds, or lasers. Which chip, and which source, changes everything: the contrast, the brightness, the colour, and the price. That is a whole story of its own, so the next episode goes deep on projectors."
  - NEW (36.552 s, +6.7%): "A projector takes the opposite approach: it throws light onto a blank screen across the room. A source, a lamp, L E Ds, or lasers, makes raw light. The light hits an imaging chip that gates it pixel by pixel: millions of tiny mirrors, each tilting to pass its light or dump it. A lens throws that shaped light onto the screen. Which chip, and which source, changes everything: the contrast, the brightness, the colour, and the price. That is a whole story of its own, so the next episode goes deep on projectors."
  - Re-recorded with Rueful Umbrella (avocado_v2:vd2_somber_umbrella) via /opt/hatch/bin/tts; ASR QC pass (transcript exact, all 6 sentences complete, no false start). Old take kept as audio-umbrella/beat3.mp3.bak. Two longer drafts (39.9 s / 39.3 s) were trimmed to land inside ±10% of the old take.
  - Visual: clips/beat3.mp4 + portrait are full-length composites (40.13 s) produced by make_clips.py — the generated projector clip as the opening (~6.4 s, covering the throw sentence), crossfading into a programmatic light-path diagram: lamp glows at "source" (6.43 s), beam reaches the chip at "light hits" (12.07 s), the 12x8 mirror grid gates light pixel by pixel from "gates" (14.24 s; cells glow with the picture's brightness, dark pixels dump faint rays to an absorber bar), lens + throw cone at "lens" (22.43 s), the picture lands on the screen at "screen" (24.87 s). Labels LIGHT SOURCE / IMAGING CHIP / LENS / SCREEN land on the new take's ASR onsets. NO DLP / colour-wheel sequence in this beat — that direction was misrouted here and pulled back the same day; it belongs to Ep11 beat 2 (see the Ep11 manifest). Pristine portrait generated clip preserved as clips/portrait/beat3-gen-source.mp4 (the landscape source is the media-generation file, byte-identical to the old clip). Old composites kept as .bak.
  - Text homes updated: panels.py NARR[2], script.md, make_subtitles.py beat-3 arrays in all 6 languages (re-translated, 6 sentences each); subtitles regenerated via make_subtitles.py — the EN SRT carries the new wording. Pre-existing note: make_subtitles.py times SRTs from the retired audio/ (Helio) takes, so SRT totals stay 174.0 s; not altered by this rework.
- Verification: test segments for beats 2+3 built with build_umbrella.py's exact commands (the one-at-a-time VM method): seg/pseg 39.133 s and 39.733 s. Frames in verify-bestofboth/ — CRT raster visibly painting in both orientations, projector stages appearing in narration order, portrait persistent banners + MarginV-330 captions intact, no diagram/caption collisions.
- Owner rebuild: clean_all.py ep10-display-fundamentals first (the segment cache would otherwise reuse beat 2's old loop), then the PATH-prefixed build_all.py line.

## Nov 28, 2026 — series reorder: this episode is now Episode 14 (was 10)
Owner reorder (Nov 28, 2026): the old episodes 13–16 (SDR, Y'CbCr, DCI-P3, HDR) moved up to positions 7–10; the old 7–12 shifted to 11–16. Folder slug unchanged — the number is presentation, not identity. Card hue follows the NEW number (golden-angle formula in build-tools/make_intro_cards.py): this episode's rotation is now 347.6°. Intro cards (landscape + portrait) and outro cards (landscape + portrait) regenerated on the VM; verified 10.00 s / 6.000 s where sampled, portrait block ends at y=897, and the centre-tile hue lands on the same value the owner-approved golden-angle demo produced for this rotation. The Google Doc's tag for this episode now reads "Episode 14" (renumbered via a collision-safe placeholder pass, verified by re-reading the Doc: numbers 1–17 each used exactly once, no placeholders left). build_all.py, gen_dashboard.py, series-episode-map.md and Context.md encode the new order. Cards feed only the join — no cache-clear needed for the card change itself.

## Dec 6, 2026 — Folder renamed

Folder renamed ep24-display-fundamentals → ep25-display-fundamentals so the folder slug matches the episode number (Ep25), per the owner's Dec 6, 2026 decision. In-folder slug references (build/subtitle/timing scripts, subtitle filenames, out/ cut names) updated to match; earlier entries in this manifest keep the old slug as written.


## Capitalization pass — Dec 7, 2026

Series-wide on-screen-text capitalization audit (files/doc-review/capitalization-audit-series-2026-12-07.md): 3 defective strings corrected in this episode's sources (Title Case for titles/headers/diagram titles, sentence case for sentence-style labels, canonical forms). Text-only change — no layout, timing, narration or audio changes. Rebuild pending (unpublished episode — source fix + rebuild only).
