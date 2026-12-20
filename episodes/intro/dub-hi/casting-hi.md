# Hindi casting — round 1 (Nov 30, 2026)

Casting only — auditions only, no episode recorded until the owner picks by ear. This mirrors the French (Nov 28), Spanish (Nov 28–29) and Italian/Portuguese/Chinese (Nov 30) rounds: same passage, same process, same tempo-fit method. Hindi was added to the rollout Nov 30, 2026 (owner-approved); the Hindi scripts (`script.hi.md`, Ep1–Ep5) and Hindi subtitle tracks were prepared in the same pass.

## What the TTS catalog actually holds for Hindi

Catalog: `/opt/muse/assets/voice-selector/voice_source.json` — 1,219 voices, all `avocado_v2` (same catalog as the other castings).

- **Native Hindi (`language: hin`): exactly 0 voices.** The catalog's only language values are `eng` (1,204) and `fra` (15) — there is no native Hindi voice at all, same situation as Spanish/Italian/Portuguese/Chinese.
- **Accent "Indian": 26 voices** (18 male, 8 female), catalogued `language: eng` — character voices whose accent is "Indian". No voice anywhere in the catalog is labelled Hindi specifically, and no regional/register qualifier (e.g. Delhi vs Mumbai, formal vs colloquial) exists in the metadata — the owner's ear makes the call. Verified Nov 30, 2026: the shortlisted voices synthesize Hindi (Devanagari) text cleanly with `--language hi` (exact voice IDs returned by the TTS tool, no substitution; faster-whisper small/hi transcribes every shortlisted sample as the complete passage, p=1.00).

## Full candidate pool (all 26 Indian-accent voices)

| Voice | ID | Gender | Catalog character | Sampled? |
|-------|----|--------|-------------------|----------|
| Tranquil Basket | `avocado_v2:vd2_quirky_basket` | F | High-pitched, fast pacing, animated delivery (Older) | — high/animated register |
| Pointed Quill | `avocado_v2:vd2_crisp_reed` | F | High-pitched, moderate pacing, scornful, bouncy delivery (Middle-aged) | — scornful register |
| Chortling Tuba | `avocado_v2:vd2_gleeful_tuba` | M | High-pitched, moderate pacing, gleeful, bouncy delivery; resonant warm timbre (Middle-aged) | — gleeful register |
| Ironic Page | `avocado_v2:vd2_r8_rep1k_0196_v068_28k_g5k` | M | Mid-pitched, moderate pacing, wry delivery (Middle-aged) | — bench (wry register; shortlist slots went to deeper voices) |
| Knowing Cabinet | `avocado_v2:vd2_r8_rep1k_0673_v068_28k_g5k` | M | Very deep, **fast pacing**, sly/bouncy/joyous delivery; cartoonish, warm round timbre (Middle-aged) | — pre-checked for tempo (fit 1.569, no better than the shortlist) and cartoonish register |
| Grounded Cup | `avocado_v2:vd2_r8_rep1k_0369_v068_28k_g5k` | M | Mid-pitched, moderate pacing, calm delivery (Middle-aged) | — bench |
| Impassioned Rudder | `avocado_v2:vd2_r8_rep5k_3220_v068_28k_g5k` | M | Deep, moderate pacing, resolute steady delivery; resonant warm timbre (Middle-aged) | ✅ #1 |
| Jovial Map | `avocado_v2:vd2_r8_rep1k_0347_v068_28k_g5k` | M | Mid-pitched, moderate pacing, joyful skeptical delivery; warm tone (Older) | — bench |
| Joyful Ribbon | `avocado_v2:vd2_r8_rep500_0128_v068_28k_g5k` | F | High-pitched, moderate pacing, joyful delivery (Young Adult) | — high register |
| Cautious Harbor | `avocado_v2:vd2_r8_rep1k_0681_v068_28k_g5k` | M | Deep, moderate pacing, wary delivery; resonant, avuncular tone (Middle-aged) | ✅ #2 |
| Urgent Raindrop | `avocado_v2:vd2_r8_rep1k_0639_v068_28k_g5k` | F | Very high-pitched, moderate pacing, impatient delivery (Middle-aged) | — impatient register |
| Sheepish Cloud | `avocado_v2:vd2_r8_rep1k_0506_v068_28k_g5k` | M | Mid-pitched, moderate pacing, sheepish delivery (Middle-aged) | — sheepish register |
| Skipping Pebble | `avocado_v2:vd2_r8_rep5k_2803_v068_28k_g5k` | F | High-pitched, moderate pacing, calm delivery (Middle-aged) | — bench (vd2 base of #6, higher pitched) |
| Spirited Trumpet | `avocado_v2:vd2_r82_rep500_0197_v068_28k_g5k` | F | Very high-pitched, moderate pacing, energetic delivery (Middle-aged) | — very high register |
| Plucky Trombone | `avocado_v2:vd2_r82_rep5k_0710_v068_28k_g5k` | M | High-pitched, moderate pacing, dramatic delivery (Young Adult) | — high register |
| Exuberant Bongo | `avocado_v2:vd2_r82_rep5k_0718_v068_28k_g5k` | M | Mid-pitched, fast pacing, exuberant delivery; resonant, nasal timbre (Middle-aged) | — exuberant/nasal register |
| Ebullient Grandstand | `avocado_v2:vd2_r82_rep5k_0728_v068_28k_g5k` | M | Low-pitched, fast pacing, exuberant explanatory delivery; sportscaster / radio announcer (Older) | ✅ #5 |
| Worried Lantern | `avocado_v2:vd2_r82_rep5k_0735_v068_28k_g5k` | F | High-pitched, fast pacing, anxious delivery (Young Adult) | — anxious register |
| Attentive Key | `avocado_v2:vd2_r82_rep5k_0736_v068_28k_g5k` | M | Low-mid-pitched, moderate pacing, soft, calm, friendly, instructive delivery (Middle-aged) | ✅ #4 |
| Astonished Bell | `avocado_v2:vd2_r82_rep5k_0740_v068_28k_g5k` | M | Mid-pitched, moderate pacing, surprised conspiratorial delivery; smooth tone (Middle-aged) | — conspiratorial register |
| Deadpan Skylight | `avocado_v2:vd2_r82_rep5k_0754_v068_28k_g5k` | M | Low-pitched, moderate pacing, resolute delivery (Older) | ✅ #3 |
| Buoyant Gong | `avocado_v2:vd2_r82_rep5k_0756_v068_28k_g5k` | M | Mid-pitched, moderate pacing, composed, corrective delivery (Middle-aged) | — bench |
| Gentle Raincloud | `avocado_v2:vd3_vd2_r8_rep5k_2803_v068_28k_g5k` | F | Low-pitched, **slow pacing**, calm breathy delivery (Middle-aged) | ✅ #6 |
| Settled Lamppost | `avocado_v2:vd3_vd2_r8_rep1k_0369_v068_28k_g5k` | M | Mid-pitched, subtle Indian accent, moderate pacing, calm delivery (Middle-aged) — vd3 variant of Grounded Cup's base | — near-duplicate of the bench voice |
| Daring Skyscraper | `avocado_v2:vd3_vd2_r82_rep5k_0756_v068_28k_g5k` | M | Mid-pitched, moderate pacing, defiant delivery (Adult) | — defiant register |
| Dedicated Window | `avocado_v2:vd3_vd2_r82_rep5k_0736_v068_28k_g5k` | M | Mid-pitched, moderate pacing, tired delivery (Young Adult) — vd3 variant of #4's base | — near-duplicate of #4, tired register |

## Shortlist (auditioned; narrator register first)

| # | Voice | ID | Gender | Why it's on the bench | Sample | Duration / pace | Tempo fit |
|---|-------|----|--------|----------------------|--------|-----------------|-----------|
| 1 | Impassioned Rudder | `avocado_v2:vd2_r8_rep5k_3220_v068_28k_g5k` | M | Deep, resolute and steady, resonant warm timbre — the closest analog to Rueful Umbrella's gravitas in this pool; best fit of the six | `samples-hi/sample-hi1-impassioned-rudder_vd2_r8_rep5k_3220_v068_28k_g5k.mp3` | 45.2 s / ~158 wpm | **1.494** |
| 2 | Cautious Harbor | `avocado_v2:vd2_r8_rep1k_0681_v068_28k_g5k` | M | Deep, resonant, avuncular — the older-storyteller bench | `samples-hi/sample-hi2-cautious-harbor_vd2_r8_rep1k_0681_v068_28k_g5k.mp3` | 47.3 s / ~151 wpm | **1.563** |
| 3 | Deadpan Skylight | `avocado_v2:vd2_r82_rep5k_0754_v068_28k_g5k` | M | Low, resolute, Older — dry storyteller register (see the QC note on this sample) | `samples-hi/sample-hi3-deadpan-skylight_vd2_r82_rep5k_0754_v068_28k_g5k.mp3` | 45.9 s / ~156 wpm | **1.518** |
| 4 | Attentive Key | `avocado_v2:vd2_r82_rep5k_0736_v068_28k_g5k` | M | Low-mid, soft/calm/friendly/instructive — the explainer register | `samples-hi/sample-hi4-attentive-key_vd2_r82_rep5k_0736_v068_28k_g5k.mp3` | 45.7 s / ~156 wpm | **1.512** |
| 5 | Ebullient Grandstand | `avocado_v2:vd2_r82_rep5k_0728_v068_28k_g5k` | M | Low, Older, radio-announcer/explanatory — the broadcast bench (catalog says fast; on Hindi text it measured mid-pack) | `samples-hi/sample-hi5-ebullient-grandstand_vd2_r82_rep5k_0728_v068_28k_g5k.mp3` | 46.4 s / ~154 wpm | **1.534** |
| 6 | Gentle Raincloud | `avocado_v2:vd3_vd2_r8_rep5k_2803_v068_28k_g5k` | F | Low-pitched, slow, calm and breathy — the strongest female narrator candidate (the pool's other female voices are high-pitched) | `samples-hi/sample-hi6-gentle-raincloud_vd3_vd2_r8_rep5k_2803_v068_28k_g5k.mp3` | 46.8 s / ~153 wpm | **1.546** |

**Tempo fit** = Hindi sample duration ÷ English reference duration (30.24 s, below) = the atempo factor that would fit the Hindi take into the English timing. The series' comfort band from the French/Spanish fits is 0.85–1.15. **Big flag: all six sit at 1.49–1.56, far above the band** — and it is a property of the pool on Hindi text, not of these picks: the Hindi passage carries 119 words to the English 96, and every candidate (plus a catalog-"fast" seventh voice pre-checked at 1.569) reads it at ~150–158 wpm against the reference's ~190 wpm. For comparison, the worst flags in earlier rounds were Portuguese's male bench (1.164–1.323) and Italian #1 (1.216). A full Hindi dub would therefore lean on the pipeline's TTS `--speed` re-take rescue (precedent: speed 90–107 in the French/Spanish dubs; Hindi would need materially more, untested) on top of atempo. A flag, not a disqualification — per-beat fits vary, the owner picks by ear first, and a pilot beat would prove the fit path before any episode is committed.

## Audition passage

The SAME passage as the French, Spanish and Italian rounds (Ep1 beat 1 + the opening of beat 2), so the Hindi samples are directly comparable to those rounds. The Hindi text is the episode's own new Hindi script (`episodes/ep1-intro/script.hi.md`, beats 1–2) — the same sentences a full dub would use — with "sRGB" spelled out as "S R G B" for TTS exactly as in the other rounds' audition files.

**English (96 words):**
> s R G B. That thing is pretty straightforward, right? That is the question that got me into this mess. I asked it to the head of lookdev at the VFX studio I was working at. He just stared back at me, shell-shocked. You could tell he had one too many color battle scars. And that picked my interest. So what are colors anyway? When you think about it, a color doesn't really exist without an observer — light bounces off the world, reaches your eye, and your visual system interprets it as a colorful image.

**हिन्दी (119 words; also saved as `sample-passage.txt`):**
> S R G B। वह चीज़ तो काफ़ी सीधी-सरल है, है ना? यही वह सवाल है जिसने मुझे इस झंझट में डाला। मैंने यह सवाल उस VFX स्टूडियो के lookdev प्रमुख से पूछा जहाँ मैं काम करता था। वह बस मुझे घूरता रहा, हक्का-बक्का। साफ़ पता चल रहा था कि उस पर रंगों की लड़ाइयों के बहुत ज़्यादा निशान पड़ चुके थे। और उसी ने मेरी दिलचस्पी जगाई। तो, रंग असल में हैं क्या? जब आप इसके बारे में सोचते हैं, तो कोई रंग किसी देखने वाले के बिना असल में मौजूद नहीं होता — रोशनी दुनिया से टकराकर उछलती है, आपकी आँख तक पहुँचती है, और आपका दृश्य तंत्र उसे एक रंगीन छवि के रूप में समझता है।

**English reference:** the same passage rendered with the series narrator, Rueful Umbrella (`avocado_v2:vd2_somber_umbrella`), at natural pace — `samples-hi/sample-hi0-english_rueful-umbrella.mp3`, 30.24 s / ~190 wpm. It is the tempo-fit baseline and an A/B reference, not a candidate.

## QC

- Exact voice IDs confirmed in the TTS output for all six renders — no substitutions.
- faster-whisper (small, hi, p=1.00 on all six): every sample transcribes as the full passage, sentence-complete, key terms intact (रंगों की लड़ाइयों के निशान, दृश्य तंत्र, रंगीन छवि). Only ASR-grade noise on the English loanwords (lookdev / VFX come back mangled in Devanagari transliteration — same class as the French/Spanish rounds). Full transcripts in `asr-samples.log`.
- One sample-specific note: #3 Deadpan Skylight's ASR transcript shows a repeated phrase fragment in the beat-2 sentence ("…देखने वाले के तो कोई रंग किसी देखने वाले के बिना…") — either a genuine stumble in the render or an ASR artefact. Worth the owner's ear; if he picks #3, re-render and re-check that sentence before any episode work.

## Next step

Owner listens and picks by ear. The samples are on the Mac at `ColorScienceBook/episodes/ep1-intro/dub-hi/samples-hi/` (synced byte-verified): `sample-hi0` is the English reference; `sample-hi1`–`sample-hi6` are the candidates, in the table order above. Once he picks, the winner records a first full episode through the same dub pipeline as French/Spanish — and nothing is uploaded until he has heard it.
