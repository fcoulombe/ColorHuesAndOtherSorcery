# French casting — round 2: neutral / European French (Nov 27, 2026)

Round 1 (Nov 26) cast **Cranky Accordion** (`avocado_v2:vdc_13210_fr_ca`) and a full Ep1 pilot was built with it. The owner listened to the pilot and rejected the accent, then specified the direction: **neutral / European French**. This round re-opens casting under that brief. Casting only — no episode re-record until the owner picks by ear.

## What the TTS catalog actually holds for French

Catalog: `/opt/muse/assets/voice-selector/voice_source.json` — 1,219 voices, all `avocado_v2` (no other model/version/language pack is exposed by `/opt/hatch/bin/tts`).

- **Native French (`language: fra`): exactly 15 voices, ALL French Canadian** (`vdc_*_fr_ca`, accent "French Canadian") — the round-1 bench. There is **no native fr-FR voice** in the catalog.
- **Accent "French" (the catalog's non-Canadian French set): 20 voices** (`vd2_*` / `vd3_*`, 11 male, 9 female), catalogued `language: eng` — character voices whose accent is "French" as distinct from "French Canadian". Verified Nov 27: they synthesize French text cleanly with `--language fr` (exact voice IDs returned, no substitution; faster-whisper small/fr transcribes every sample as complete French, p=1.00, key terms intact). This is the only European-French path inside the current tool; the alternative would be an external TTS service (not pursued).

**Accent caveat:** "European/neutral" rests on the catalog's own accent distinction ("French" vs "French Canadian") plus the owner's ear — ASR verifies the words, not the accent. If none of these reads as neutral enough, the fallback inside the tool is the least-regional fr-CA voices from round 1 (samples in `samples/`).

## Candidates (all male, narrator-gravitas first; audition text = `sample-passage.txt`)

| # | Voice | ID | Catalog character | Sample | Duration / pace |
|---|-------|----|-------------------|--------|-----------------|
| 1 | Rumbling Gate | `avocado_v2:vd2_rumbling_gate` | Very deep, slow, husky, wry — closest analog to Rueful Umbrella | `samples-fr/sample-fr1-rumbling-gate_vd2_rumbling_gate.mp3` | 31.2 s / ~181 wpm |
| 2 | Gracious Cushion | `avocado_v2:vd2_r82_rep5k_2459_v068_28k_g5k` | Very deep, velvety, resonant/smoky, confident | `samples-fr/sample-fr2-gracious-cushion_vd2_r82_rep5k_2459_v068_28k_g5k.mp3` | 29.9 s / ~189 wpm |
| 3 | Sturdy Drawbridge | `avocado_v2:vd3_vd2_rumbling_gate` | Low, slow, wry (vd3 variant of Rumbling Gate); most measured pace | `samples-fr/sample-fr3-sturdy-drawbridge_vd3_vd2_rumbling_gate.mp3` | 32.7 s / ~172 wpm |
| 4 | Stalwart Porch | `avocado_v2:vd2_r8_rep1k_a089_v068_28k_g5k` | Mid-range, confident | `samples-fr/sample-fr5-stalwart-porch_vd2_r8_rep1k_a089_v068_28k_g5k.mp3` | 28.5 s / ~198 wpm |
| 5 | Merry Lantern | `avocado_v2:vd2_r8_rep1k_0276_v068_28k_g5k` | Low, joyful/direct/friendly — warmest of the set | `samples-fr/sample-fr6-merry-lantern_vd2_r8_rep1k_0276_v068_28k_g5k.mp3` | 28.1 s / ~201 wpm |
| 6 | Adoring Armchair | `avocado_v2:vd2_tender_beret` | Mid-range, tender — softest, least narrator-like | `samples-fr/sample-fr4-adoring-armchair_vd2_tender_beret.mp3` | 29.0 s / ~195 wpm |

Not sampled (of the 11 male "French"-accent voices): Elated Muffin and Prankish Domino (gleeful/high — wrong register), Joyous Scarecrow (deep but gleeful/fast), Chuckling Twig (indignant/fast), Joyous Carousel (vd3 joyful variant of Merry Lantern).

## QC

- Exact voice IDs confirmed in TTS output for all six renders — no substitutions.
- faster-whisper (small, fr, p=1.00 on all six): every sample transcribes as the full passage, sentence-complete, key terms intact (pétrin, cicatrices de guerre des couleurs, observateur, système visuel, image colorée). Only ASR-grade noise ("pétrain" spelling in fr4's transcript; "effets/faits visuels" variation — same as round 1).
- All six samples + this note synced to the Mac: `ColorScienceBook/episodes/ep1-intro/dub-fr/samples-fr/` (byte-verified).

## Next step

Owner picks by ear from the six samples → re-record Ep1 French narration with the winner, re-fit, rebuild the pilot. Note the round-1 tempo-fit question (beat 1 at 0.79×) is still open and independent of the voice pick.

---

# Round 3: women's voices (Nov 27, 2026)

The owner reviewed the round-2 (male) bench and directed: **use a woman's voice for French**. Same family as round 2 — the catalog's accent-"French" (non-Canadian) set holds **9 female voices**; there is still no native fr-FR voice (the native-French set remains the 15 fr-CA voices). Same accent caveat as round 2: "European/neutral" rests on the catalog's own accent distinction plus the owner's ear — ASR verifies the words, not the accent.

Shortlist = the 6 most narrator-appropriate (composed, storyteller register first); audition text = `sample-passage.txt`, samples in `samples-fr/`.

| # | Voice | ID | Catalog character | Sample | Duration / pace |
|---|-------|----|-------------------|--------|-----------------|
| 1 | Savvy Trinket | `avocado_v2:vd3_vd2_r82_rep5k_2157_v068_28k_g5k` | Mid-pitched, silky, confident, SLOW pacing — the most storyteller-like of the nine | `samples-fr/sample-frw1-savvy-trinket_vd3_vd2_r82_rep5k_2157_v068_28k_g5k.mp3` | 32.4 s / ~173 wpm |
| 2 | Charming Bouquet | `avocado_v2:vd2_r82_rep5k_2157_v068_28k_g5k` | Mid-pitched, silky, smooth confident, moderate pacing (the vd2 original of #1) | `samples-fr/sample-frw2-charming-bouquet_vd2_r82_rep5k_2157_v068_28k_g5k.mp3` | 30.2 s / ~185 wpm |
| 3 | Skittish Popcorn | `avocado_v2:vd2_dusky_tambourine` | Mid-high, commanding/forceful, moderate pacing — authoritative, slight edge | `samples-fr/sample-frw3-skittish-popcorn_vd2_dusky_tambourine.mp3` | 30.4 s / ~184 wpm |
| 4 | Outspoken Parasol | `avocado_v2:vd3_vd2_dusky_tambourine` | Mid-low pitch (lowest of the set after #5), light, moderate pacing — wary delivery | `samples-fr/sample-frw4-outspoken-parasol_vd3_vd2_dusky_tambourine.mp3` | 30.0 s / ~186 wpm |
| 5 | Modest Horseshoe | `avocado_v2:vd3_vd2_r82_rep5k_2017_v068_28k_g5k` | Low-pitched, bright, moderate pacing — sheepish delivery, softest authority | `samples-fr/sample-frw5-modest-horseshoe_vd3_vd2_r82_rep5k_2017_v068_28k_g5k.mp3` | 31.4 s / ~178 wpm |
| 6 | Humble Wheelbarrow | `avocado_v2:vd2_r82_rep5k_2017_v068_28k_g5k` | High-pitched, bright, authoritative, moderate pacing — youngest-sounding (Young Adult) | `samples-fr/sample-frw6-humble-wheelbarrow_vd2_r82_rep5k_2017_v068_28k_g5k.mp3` | 30.7 s / ~182 wpm |

Not sampled (of the 9 female "French"-accent voices): Protective Gatepost (`avocado_v2:vd2_fierce_whistle` — very high-pitched, fast, intense) and Brave Umbrella (`avocado_v2:vd3_vd2_fierce_whistle` — its vd3 variant, fast/intense/emphatic), Peppy Doorbell (`avocado_v2:vd2_zippy_chime` — high-pitched, fast, young/commercial register). All three are fast + high/intense — wrong register for narration.

## QC (round 3)

- Exact voice IDs confirmed in TTS output for all six renders — no substitutions.
- faster-whisper (small, fr, p=1.00 on all six): every sample transcribes as the full passage, sentence-complete, key terms intact (pétrin, cicatrices de guerre des couleurs, observateur, système visuel, image colorée). Only ASR-grade noise ("des faits visuels" in frw2, "aux justes" in frw3 — same class as rounds 1–2).

## Next step (round 3)

Owner picks by ear from the six women's samples → re-record Ep1 French narration with the winner, re-fit, rebuild the pilot. The round-1 tempo-fit question (beat 1 at 0.79×) is still open and independent of the voice pick.

---

# Decision + pilot rebuild (Nov 27, 2026)

**The owner picked voice 1: Savvy Trinket** (`avocado_v2:vd3_vd2_r82_rep5k_2157_v068_28k_g5k`). Ep1's French narration was re-recorded with her the same evening and the pilot rebuilt. Cranky Accordion's artefacts are preserved, not deleted: `dub-fr/raw-crankyaccordion-bak/`, `dub-fr/fitted-crankyaccordion-bak/` (incl. its `prenorm/`), `dub-fr/ep1-intro-french-audio-track-crankyaccordion.m4a`, and `out/*-dubfr-crankyaccordion.mp4`.

## Re-record QC

Same texts (`dub-fr/texts/`), same pipeline as round 2. All 8 takes returned the exact voice ID. Duration ratios vs the voice's sample pace (~174 wpm): 0.93–1.10 — no dragged takes. No silences >1.2 s. faster-whisper (small, fr, p=1.00 on all 8): every take sentence-complete and in order, no false starts/repeats — only ASR-grade noise, same class as rounds 1–3.

## Tempo fit (atempo = FR raw / EN raw, then per-beat loudnorm to −16 LUFS)

| beat | EN (s) | FR raw (s) | atempo | fitted (s) | round-2 atempo |
|------|--------|-----------|--------|------------|----------------|
| 1 | 18.768 | 19.560 | 1.042 | 18.776 | 0.793 |
| 2a | 22.200 | 23.952 | 1.079 | 22.208 | 1.041 |
| 2b | 16.992 | 18.048 | 1.062 | 16.999 | 1.172 |
| 3 | 30.648 | 34.632 | 1.130 | 30.656 | 0.851 |
| 4 | 23.880 | 24.912 | 1.043 | 23.891 | 0.955 |
| 5 | 21.672 | 21.192 | 0.978 | 21.664 | 1.093 |
| 6 | 23.712 | 26.928 | 1.136 | 23.716 | 1.217 |
| 7 | 16.008 | 16.440 | 1.027 | 16.019 | 0.895 |

**Every factor sits between 0.978 and 1.136 — none outside the 0.85–1.15 comfort band.** Round 2's two extremes are gone: beat 1 is now a gentle 1.042× speed-up (was a 0.793× stretch), and beat 6 is 1.136× (was 1.217×). Savvy Trinket's slower, storyteller pacing is simply a better tempo match for the English cut. Post-norm fitted loudness: −16.44 to −17.11 LUFS, TP ≤ −1.49 dBTP (beat 3 given a −2.0 TP target to tame an encode overshoot; lands −17.00 / −2.07). Pre-norm fitted files in `dub-fr/fitted-prenorm/`.

## Pilot rebuild

Method: a full stock build (`build_umbrella.py` + `join_umbrella.py`) in a scratch copy of the episode with the fitted French files as its `audio-umbrella` — the canonical segment files the round-2 swap relied on no longer exist on the VM, so the pipeline ran end-to-end instead. French plains: 189.188 s landscape / 189.176 s portrait (English: 189.121 / 189.088). Pilots = current canonical English with-intro-outro + the French joined cut's audio as second track (AAC stereo 48 kHz, language fra, title "Français"; English default, eng/"English"):

- `out/ep1-intro-episode-landscape-with-intro-outro-dubfr.mp4` — 206.140 s (canonical 206.133)
- `out/ep1-intro-episode-portrait-native-with-intro-outro-dubfr.mp4` — 206.116 s (canonical 206.100)
- `dub-fr/ep1-intro-french-audio-track.m4a` — Studio-ready standalone French track re-exported (AAC 128k, 48 kHz stereo, language fra), 206.141 s

Verified: 1 video + 2 audio + 7 mov_text streams per pilot; FR track −15.88 LUFS integrated (whole track incl. sting; round 2: −16.16); narration windows at −18.1 to −19.5 dB mean volume in every 10 s window (no silent windows); spot ASR on the joined cut confirms beats 1 and 6 land in their windows. Same known pilot limitation as round 2: portrait burned-in captions remain the English ones; French viewers have the embedded French subtitle track.

**State: awaiting the owner's ear — voice AND tempo judged together this time. Nothing uploaded anywhere.**
