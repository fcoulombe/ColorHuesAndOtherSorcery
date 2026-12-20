# Chinese casting — round 1 (Nov 30, 2026)

Casting only — auditions only, no episode recorded until the owner picks by ear. This mirrors the French (Nov 28) and Spanish (Nov 28–29) rounds: same passage, same process, same tempo-fit method.

## What the TTS catalog actually holds for Chinese

Catalog: `/opt/muse/assets/voice-selector/voice_source.json` — 1,219 voices, all `avocado_v2` (same catalog as the French and Spanish castings).

- **Native Chinese (`language: zho`/`cmn`): exactly 0 voices.** The catalog's only non-English native block is French (`fra`, 15 voices). There is no native zh-CN/zh-TW voice at all — same situation as Spanish, Italian and Portuguese.
- **Accent "Chinese": 9 voices** (7 male, 2 female), catalogued `language: eng` — character voices whose accent is "Chinese". No other voice's description mentions Chinese, Mandarin or Cantonese.
- **Mandarin capability — not labelled, but verified empirically:** the catalog nowhere distinguishes Mandarin from Cantonese (no voice carries either word). The test that matters: all six shortlisted voices synthesize the episode's Mandarin script cleanly with `--language zh` — exact voice IDs returned by the TTS tool, no substitution, and faster-whisper (small, zh) transcribes every sample as the complete passage at p=1.00. Whatever their catalog provenance, these voices read Mandarin.
- **The script is Simplified Chinese:** `episodes/ep1-intro/script.zh.md` is headed 中文（简体） and written in Simplified characters throughout, and that is exactly what the auditions read. (Whisper's own transcripts occasionally come back in Traditional characters — zh4/zh6 — that is the ASR model's orthographic choice, not the voice's; the input text and the spoken content are the Simplified script.)

## Full candidate pool (all 9 Chinese-accent voices)

| Voice | ID | Gender | Catalog character | Sampled? |
|-------|----|--------|-------------------|----------|
| Deliberate Pillar | `avocado_v2:vd2_exacting_pillar` | M | Deep, brisk pacing, composed delivery; resonant, vocal fry, glowing timbre (Older) | ✅ #1 |
| Cheerful Scarf | `avocado_v2:vd2_r82_rep5k_0654_v068_28k_g5k` | M | Deep, moderate pacing, calm, **professional, informative** delivery; throaty (Older) | ✅ #2 |
| Jittery Canoe | `avocado_v2:vd2_r8_rep1k_0104_v068_28k_g5k` | M | Deep, moderate pacing, serious/stern delivery; warm, rounded timbre (Middle-aged) | ✅ #3 |
| Wholehearted Doorbell | `avocado_v2:vd2_r82_rep5k_0686_v068_28k_g5k` | M | Mid-low-pitched, moderate pacing, earnest delivery (Middle-aged) | ✅ #4 |
| Stoic Bucket | `avocado_v2:vd2_r82_rep5k_2279_v068_28k_g5k` | M | Mid-pitched, slow pacing, weary delivery; weathered, tinny timbre (Middle-aged) | ✅ #5 |
| Brisk Skate | `avocado_v2:vd3_vd2_brittle_fan` | F | Mid-pitched, fast pacing, controlled delivery (catalog tag: indignant) | ✅ #6 |
| Discerning Vase | `avocado_v2:vd2_brittle_fan` | F | High-pitched, fast pacing, **angry** delivery; worn, throaty (Elderly) — vd2 base of #6; lowest aesthetics score in the pool (0.55) | — angrier/higher variant of the only female base |
| Welcoming House | `avocado_v2:vd3_vd2_r82_rep5k_0654_v068_28k_g5k` | M | Deep, moderate pacing, cheerful, mellow delivery (Older) — vd3 variant of #2's base | — near-duplicate of #2 |
| Chatty Bus | `avocado_v2:vd3_vd2_r82_rep5k_0686_v068_28k_g5k` | M | Mid-pitched, moderate pacing, earnest, bright delivery (Middle-aged) — vd3 variant of #4's base | — near-duplicate of #4 |

The catalog's entire female Chinese bench is **one base voice in two variants** (Discerning Vase / Brisk Skate); Brisk Skate — mid-pitched and controlled rather than high and angry — is the one auditioned.

## Shortlist (auditioned; narrator register first)

Pace is given in Han characters per minute (the passage is 145 Han characters); Mandarin narration typically runs ~240–300 Han/min, so the fits below are the number that matters.

| # | Voice | ID | Gender | Why it's on the bench | Sample | Duration / pace | Tempo fit |
|---|-------|----|--------|----------------------|--------|-----------------|-----------|
| 1 | Deliberate Pillar | `avocado_v2:vd2_exacting_pillar` | M | Deep, composed, resonant (Older) — the gravitas/storyteller bench, and an in-band fit | `samples-zh/sample-zh1-deliberate-pillar_vd2_exacting_pillar.mp3` | 32.6 s / ~267 Han/min | 1.079 |
| 2 | Cheerful Scarf | `avocado_v2:vd2_r82_rep5k_0654_v068_28k_g5k` | M | Deep, calm, professional/informative (Older) — the explainer register; slowest of the six, fit flagged | `samples-zh/sample-zh2-cheerful-scarf_vd2_r82_rep5k_0654_v068_28k_g5k.mp3` | 38.0 s / ~229 Han/min | **1.258** |
| 3 | Jittery Canoe | `avocado_v2:vd2_r8_rep1k_0104_v068_28k_g5k` | M | Deep, serious/stern but warm and rounded — the brisk-efficiency bench, best male fit | `samples-zh/sample-zh3-jittery-canoe_vd2_r8_rep1k_0104_v068_28k_g5k.mp3` | 29.2 s / ~298 Han/min | 0.967 |
| 4 | Wholehearted Doorbell | `avocado_v2:vd2_r82_rep5k_0686_v068_28k_g5k` | M | Mid-low, earnest, expressive — the middle register; fit marginally over band | `samples-zh/sample-zh4-wholehearted-doorbell_vd2_r82_rep5k_0686_v068_28k_g5k.mp3` | 35.6 s / ~244 Han/min | **1.179** |
| 5 | Stoic Bucket | `avocado_v2:vd2_r82_rep5k_2279_v068_28k_g5k` | M | Mid, slow, weary/weathered — the world-weary storyteller color (timbre tagged tinny; judge by ear) | `samples-zh/sample-zh5-stoic-bucket_vd2_r82_rep5k_2279_v068_28k_g5k.mp3` | 34.2 s / ~254 Han/min | 1.131 |
| 6 | Brisk Skate | `avocado_v2:vd3_vd2_brittle_fan` | F | Mid-pitched, fast, controlled — the catalog's only viable female candidate; near-perfect fit | `samples-zh/sample-zh6-brisk-skate_vd3_vd2_brittle_fan.mp3` | 29.3 s / ~297 Han/min | 0.970 |

**Tempo fit** = Chinese sample duration ÷ English reference duration (30.24 s, below) = the atempo factor that would fit the Chinese take into the English timing. The series' comfort band from the French/Spanish fits is 0.85–1.15. Four of the six sit inside it; **Cheerful Scarf (1.258)** is the clear outlier and **Wholehearted Doorbell (1.179)** is marginally over — flags, not disqualifications; the owner picks by ear first.

## Audition passage

The SAME passage as the French and Spanish auditions (Ep1 beat 1 + the opening of beat 2), so the Chinese samples are directly comparable to those rounds. The Chinese text is the episode's own Chinese script (`episodes/ep1-intro/script.zh.md`, beats 1–2) — the same sentences a full dub would use, **taken as written**: unlike the French/Spanish auditions, "sRGB" is NOT spelled out as spaced letters, because the episode's Chinese script itself keeps "sRGB" and "lookdev" as Latin tokens inside the Chinese text, and the samples follow the script. If the owner wants letter-by-letter reading (or a Chinese rendering of lookdev) in a full dub, that is a script-level decision to make before recording — independent of the voice pick.

**English (96 words):**
> s R G B. That thing is pretty straightforward, right? That is the question that got me into this mess. I asked it to the head of lookdev at the VFX studio I was working at. He just stared back at me, shell-shocked. You could tell he had one too many color battle scars. And that picked my interest. So what are colors anyway? When you think about it, a color doesn't really exist without an observer — light bounces off the world, reaches your eye, and your visual system interprets it as a colorful image.

**中文（简体）(145 Han characters; also saved as `sample-passage.txt`):**
> sRGB。那东西挺简单的，对吧？就是这个问题把我拖进了这个烂摊子。我把这个问题问了我当时工作的视觉特效工作室的 lookdev 负责人。他只是盯着我，一脸震惊。看得出来，他身上有太多与颜色搏斗留下的伤疤。这勾起了我的兴趣。那么，颜色到底是什么？仔细想想，没有观察者，颜色并不真正存在——光从世界上反弹，进入你的眼睛，你的视觉系统把它解读成一幅彩色的图像。

**English reference:** the same passage rendered with the series narrator, Rueful Umbrella (`avocado_v2:vd2_somber_umbrella`), at natural pace — `samples-zh/sample-zh0-english_rueful-umbrella.mp3`, 30.24 s. It is the tempo-fit baseline and an A/B reference, not a candidate.

## QC

- Exact voice IDs confirmed in the TTS output for all six renders plus the English reference copy — no substitutions.
- faster-whisper (small, zh, p=1.00 on all six): every sample transcribes as the full passage, sentence-complete, key content intact （颜色搏斗留下的伤疤， 观察者， 视觉系统， 彩色的图像）. Only ASR-grade noise ("烂攀子" for 烂摊子 in two transcripts; Traditional-character orthography in two transcripts — same class as the French/Spanish rounds). Full transcripts in `asr-samples.log`.

## Next step

Owner listens and picks by ear. The samples are on the Mac at `ColorScienceBook/episodes/ep1-intro/dub-zh/samples-zh/` (synced byte-verified): `sample-zh0` is the English reference; `sample-zh1`–`sample-zh6` are the candidates, in the table order above. Once he picks, the winner records a first full episode through the same dub pipeline as French/Spanish — and nothing is uploaded until he has heard it.
