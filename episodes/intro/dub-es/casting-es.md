# Spanish casting — round 1: Argentinean / neutral Latin American (Nov 28, 2026)

The owner asked tonight (Nov 28, 2026): "would love to hear ep2 and spanish" — Ep2's French dub is already live on YouTube; Spanish starts here. Standing requirement (his earlier direction): the Spanish voice must have an **Argentinean (rioplatense) accent**, chosen **by ear**, because the TTS catalog carries no usable accent labels. Casting only — auditions only, no episode recorded until the owner picks by ear.

## What the TTS catalog actually holds for Spanish

Catalog: `/opt/muse/assets/voice-selector/voice_source.json` — 1,219 voices, all `avocado_v2` (same catalog as the French casting).

- **Native Spanish (`language: spa`): exactly 0 voices.** There is no native es-AR, es-419 or es-ES voice in the catalog at all. (French at least had 15 native fr-CA voices; Spanish has none.)
- **Accent "Spanish": 14 voices** (`vd2_*` / `vd3_*`, 12 male, 2 female), catalogued `language: eng` — character voices whose accent is "Spanish". **Only 3 of the 14 are explicitly described as "Latin American Spanish"** in the catalog's own long descriptions; the other 11 carry **no regional qualifier at all** — nothing in the catalog distinguishes peninsular from Latin American, let alone Argentinean. Verified Nov 28, 2026: they synthesize Spanish text cleanly with `--language es` (exact voice IDs returned by the TTS tool, no substitution; faster-whisper small/es transcribes every shortlisted sample as complete Spanish, p=1.00).

**Accent caveat (the plain limitation):** no voice in this catalog is identifiably Argentinean from its metadata. The 3 explicitly-Latin-American voices anchor the shortlist; the strongest narrator-register voices from the unqualified remainder fill it out, and the owner's ear makes the actual call — that is the point of the auditions. If none of the six reads as Argentinean/rioplatense enough, the fallback is an external TTS service with true es-AR voices (not pursued — same position as French round 2).

## Full candidate pool (all 14 Spanish-accent voices)

| Voice | ID | Gender | Catalog character | Sampled? |
|-------|----|--------|-------------------|----------|
| Bounding Current | `avocado_v2:vd2_r8_rep5k_2798_v068_28k_g5k` | M | Very deep, **Latin American Spanish**, fast pacing, defiant delivery; resonant, textured (Older) | ✅ #5 |
| Determined Lighthouse | `avocado_v2:vd2_r8_rep5k_2735_v068_28k_g5k` | M | Very deep, moderate pacing, resolute; cozy, warm, resonant (Middle-aged) | ✅ #3 |
| Composed Bugle | `avocado_v2:vd2_r82_rep5k_0014_v068_28k_g5k` | M | Mid-pitched, **Latin American Spanish**, moderate pacing, confident; warm, smooth (Middle-aged) | ✅ #2 |
| Theatrical Gong | `avocado_v2:vd2_r82_rep5k_0072_v068_28k_g5k` | M | Low, moderate pacing, dramatic delivery; breathy, foggy (Older) | — dramatic register |
| Tireless Pendulum | `avocado_v2:vd2_r82_rep5k_0141_v068_28k_g5k` | M | Deep, moderate pacing, casual, slightly emphatic (Older) | — bench |
| Droll Oboe | `avocado_v2:vd2_r82_rep5k_0180_v068_28k_g5k` | M | Low, **Latin American Spanish**, moderate pacing, wry calm; cozy, resonant (Middle-aged) | ✅ #1 |
| Searching Mandolin | `avocado_v2:vd2_r82_rep5k_0186_v068_28k_g5k` | M | Deep, moderate pacing, curious delivery; low rumbling (Middle-aged) | — curious register |
| Stubborn Kettledrum | `avocado_v2:vd2_r82_rep5k_0240_v068_28k_g5k` | M | Mid, moderate pacing, defiant delivery (Middle-aged) | — defiant register |
| Vivacious Loaf | `avocado_v2:vd2_r82_rep5k_2588_v068_28k_g5k` | M | Very deep, moderate pacing, exuberant; rumbling, breathy (Middle-aged) | — exuberant register |
| Restful Raincloud | `avocado_v2:vd2_r82_rep5k_2590_v068_28k_g5k` | M | Very deep, moderate pacing, bubbly/bouncing delivery (Middle-aged) | — bubbly register |
| Breezy Marmalade | `avocado_v2:vd2_r82_rep5k_2682_v068_28k_g5k` | M | Very deep, **slow pacing**, confident; resonant, textured (Middle-aged) | ✅ #4 |
| Stately Sailboat | `avocado_v2:vd2_r82_rep5k_2694_v068_28k_g5k` | F | High-pitched, moderate pacing, resolute, piping (Middle-aged) | — weaker of the 2 female voices |
| Determined Mast | `avocado_v2:vd3_vd2_r82_rep5k_2694_v068_28k_g5k` | F | Low-pitched, moderate pacing, resolute (Middle-aged) | ✅ #6 |
| Strong Kettledrum | `avocado_v2:vd3_vd2_r82_rep5k_0141_v068_28k_g5k` | M | High-pitched, moderate pacing, energetic, dry (Middle-aged) | — energetic register |

## Shortlist (auditioned; narrator register first, mirroring the French process)

He gave no gender direction for Spanish (for French he ultimately directed women's voices and picked one), so the shortlist is the strongest candidates overall, gender noted per voice. The catalog's entire female Spanish bench is 2 voices; the stronger one is included (#6).

| # | Voice | ID | Gender | Why it's on the bench | Sample | Duration / pace | Tempo fit |
|---|-------|----|--------|----------------------|--------|-----------------|-----------|
| 1 | Droll Oboe | `avocado_v2:vd2_r82_rep5k_0180_v068_28k_g5k` | M | Explicitly **Latin American**; low, wry + calm, cozy/resonant — the closest analog to Rueful Umbrella's wry storyteller register | `samples-es/sample-es1-droll-oboe_vd2_r82_rep5k_0180_v068_28k_g5k.mp3` | 32.2 s / ~175 wpm | 1.063 |
| 2 | Composed Bugle | `avocado_v2:vd2_r82_rep5k_0014_v068_28k_g5k` | M | Explicitly **Latin American**; mid, warm/smooth/confident — cleanest narrator profile; highest aesthetics score in the pool (1.67) | `samples-es/sample-es2-composed-bugle_vd2_r82_rep5k_0014_v068_28k_g5k.mp3` | 31.5 s / ~179 wpm | 1.042 |
| 3 | Determined Lighthouse | `avocado_v2:vd2_r8_rep5k_2735_v068_28k_g5k` | M | Very deep, warm/resonant, resolute, moderate pace — the gravitas bench (region unspecified in catalog) | `samples-es/sample-es3-determined-lighthouse_vd2_r8_rep5k_2735_v068_28k_g5k.mp3` | 32.4 s / ~174 wpm | 1.073 |
| 4 | Breezy Marmalade | `avocado_v2:vd2_r82_rep5k_2682_v068_28k_g5k` | M | Very deep, **slow** pacing, confident/resonant — the storyteller pace that won the French casting for Savvy Trinket (region unspecified) | `samples-es/sample-es4-breezy-marmalade_vd2_r82_rep5k_2682_v068_28k_g5k.mp3` | 35.9 s / ~157 wpm | **1.188** |
| 5 | Bounding Current | `avocado_v2:vd2_r8_rep5k_2798_v068_28k_g5k` | M | Explicitly **Latin American** (the third and last one); very deep, gravelly/resonant, older — catalog says fast/defiant, though the render measured a moderate ~169 wpm; included on accent grounds, register is the owner's call by ear | `samples-es/sample-es5-bounding-current_vd2_r8_rep5k_2798_v068_28k_g5k.mp3` | 33.3 s / ~169 wpm | 1.102 |
| 6 | Determined Mast | `avocado_v2:vd3_vd2_r82_rep5k_2694_v068_28k_g5k` | F | Low-pitched, resolute, moderate pace — the lower-pitched of the catalog's only 2 female Spanish-accent voices (region unspecified) | `samples-es/sample-es6-determined-mast_vd3_vd2_r82_rep5k_2694_v068_28k_g5k.mp3` | 32.4 s / ~174 wpm | 1.070 |

**Tempo fit** = Spanish sample duration ÷ English reference duration (30.24 s, below) = the atempo factor that would fit the Spanish take into the English timing. The series' comfort band from the French fits is 0.85–1.15. Five of the six sit inside it; **Breezy Marmalade (1.188) is the only one outside** — he is simply the slowest voice, and picking him would mean a ~1.19× speed-up on every beat (beyond anything the French dub needed; Savvy Trinket's worst fit was 1.136). A flag, not a disqualification.

## Audition passage

The SAME passage as the French auditions (Ep1 beat 1 + the opening of beat 2), so the Spanish samples are directly comparable to the French ones. The Spanish text is the episode's own Spanish script (`episodes/ep1-intro/script.es.md`, beats 1–2) — the same sentences a full dub would use — with "S R G B" spelled out for TTS exactly as in the French audition file. Register: neutral Latin American — no "vosotros", no peninsular vocabulary (no "ordenador"-style terms). One open note: the series' Spanish script uses the neutral **tú** form ("Si lo piensas"), not rioplatense **voseo** ("si lo pensás"); the audition keeps the script's register. If the owner wants voseo in the text itself, that is a script-level decision to make before any episode is recorded — independent of the voice pick.

**English (96 words):**
> s R G B. That thing is pretty straightforward, right? That is the question that got me into this mess. I asked it to the head of lookdev at the VFX studio I was working at. He just stared back at me, shell-shocked. You could tell he had one too many color battle scars. And that picked my interest. So what are colors anyway? When you think about it, a color doesn't really exist without an observer — light bounces off the world, reaches your eye, and your visual system interprets it as a colorful image.

**Español (94 words; also saved as `sample-passage.txt`):**
> S R G B. Eso es bastante sencillo, ¿no? Esa es la pregunta que me metió en este lío. Se la hice al jefe de lookdev del estudio de efectos visuales donde trabajaba. Solo me miró fijamente, con cara de aturdido. Se notaba que tenía demasiadas cicatrices de batalla del color. Y eso despertó mi interés. Entonces, ¿qué son los colores, en realidad? Si lo piensas, un color no existe realmente sin un observador: la luz rebota en el mundo, llega a tu ojo y tu sistema visual la interpreta como una imagen colorida.

**English reference:** the same passage rendered with the series narrator, Rueful Umbrella (`avocado_v2:vd2_somber_umbrella`), at natural pace — `samples-es/sample-es0-english_rueful-umbrella.mp3`, 30.24 s / ~190 wpm. It is the tempo-fit baseline and an A/B reference, not a candidate.

## QC

- Exact voice IDs confirmed in the TTS output for all six renders plus the English reference — no substitutions.
- faster-whisper (small, es, p=1.00 on all six): every sample transcribes as the full passage, sentence-complete, key terms intact (cicatrices de batalla del color, observador, sistema visual, imagen colorida). Only ASR-grade noise ("Luke Deb" / "look-deb" for the English loanword *lookdev*, "SRGD" in es2's transcript — same class as the French rounds).

## Next step

Owner listens and picks by ear. The samples are on the Mac at `ColorScienceBook/episodes/ep1-intro/dub-es/samples-es/` (synced byte-verified): `sample-es0` is the English reference; `sample-es1`–`sample-es6` are the candidates, in the table order above. Once he picks, the winner records a first full episode through the same dub pipeline as French — Ep2 first, per his "hear ep2 and spanish" — and nothing is uploaded until he has heard it. If none of the six sounds Argentinean enough, say so and the search moves outside this catalog rather than settling.

---

# Decision + Ep1 pilot (Nov 29, 2026)

**The owner picked voice 3: Determined Lighthouse** (`avocado_v2:vd2_r8_rep5k_2735_v068_28k_g5k`). He first said voice 6 (Determined Mast), then switched to voice 3 seconds later — voice 3 is the pick of record; no Determined Mast takes were ever generated. Ep1's Spanish narration was recorded with Determined Lighthouse the same day and the pilot built, mirroring the French pilot pipeline exactly (`spoken-script.es.md` + `texts/`, beat 2 split 2a/2b at the same sentence boundary as the English; "sRGB"/"API" spoken as spaced letters "S R G B" / "A P I").

## Re-record QC

All 8 takes returned the exact voice ID. faster-whisper (small, es): every take sentence-complete and in order, no false starts/repeats — only ASR-grade noise ("SRGV"/"SRGB" for the spaced letters, "Corrijes" spelling — same class as the French rounds). No silences >1.2 s in any take (longest 0.79 s). Full transcripts in `asr-raw.log`. One fit-driven retake: beat 5's first take ran 25.008 s (fit 1.154, marginally over the 1.15 band edge); take 2 ran 23.928 s (fit 1.104, ASR-clean) and was used — take 1 kept as `raw/beat5-take1.mp3`.

## Tempo fit (atempo = ES raw / EN raw, then per-beat loudnorm to −16 LUFS with the series' gentle compressor)

| beat | EN (s) | ES raw (s) | atempo | fitted (s) |
|------|--------|-----------|--------|------------|
| 1 | 18.768 | 20.088 | 1.070 | 18.786 |
| 2a | 22.200 | 21.672 | 0.976 | 22.187 |
| 2b | 16.992 | 18.000 | 1.059 | 17.007 |
| 3 | 30.648 | 31.728 | 1.035 | 30.653 |
| 4 | 23.880 | 26.160 | 1.095 | 23.895 |
| 5 | 21.672 | 23.928 | 1.104 | 21.685 |
| 6 | 23.712 | 26.208 | 1.105 | 23.730 |
| 7 | 16.008 | 17.880 | 1.117 | 16.025 |

**Every factor sits between 0.976 and 1.117 — all inside the 0.85–1.15 comfort band**, a tighter spread than the French pilot's (0.978–1.136). Post-norm fitted loudness: −16.51 to −17.64 LUFS, TP ≤ −1.72 dBTP (single-pass loudnorm undershoot, same as French; the build's measured chain sets the final level). Pre-norm fitted files in `dub-es/fitted-prenorm/`; fitting script kept as `dub-es/fit.py`.

## Pilot build

Method: identical to the French pilot — a full stock build (`build_umbrella.py` + `join_umbrella.py`) in a scratch copy of the episode with the fitted Spanish files as its `audio-umbrella` (scratch removed after the build). Spanish plains: 189.239 s landscape / 189.239 s portrait (English: 189.121 / 189.088). Pilots = current canonical English with-intro-outro + the Spanish joined cut's audio as second track (AAC stereo 48 kHz, language spa; English default, eng):

- `out/ep1-intro-episode-landscape-with-intro-outro-dubes.mp4` — 206.261 s (canonical 206.133)
- `out/ep1-intro-episode-portrait-native-with-intro-outro-dubes.mp4` — 206.261 s (canonical 206.100)
- `dub-es/ep1-intro-spanish-audio-track.m4a` — Studio-ready standalone Spanish track (AAC 128k, 48 kHz stereo, language spa), **206.133 s** exactly (the joined audio's trailing 0.134 s of outro silence trimmed so the track matches the published final's duration to the millisecond; narration alignment untouched)

Verified: 1 video + 2 audio + 7 mov_text streams per pilot, layout identical to the French pilot; ES track −15.94 LUFS integrated (whole track incl. sting; French: −15.88); narration windows at −18.4 to −18.8 dB mean volume in every 10 s window (no silent windows); spot ASR on the joined cut confirms beats 1 and 6 land in their windows. Same known pilot limitation as French: portrait burned-in captions remain the English ones; Spanish viewers have the embedded Spanish subtitle track.

**State: awaiting the owner's ear. Nothing uploaded anywhere.**
