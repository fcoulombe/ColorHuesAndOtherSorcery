# Italian casting — round 1 (Nov 30, 2026)

Casting only — auditions only, no episode recorded until the owner picks by ear. This mirrors the French (Nov 28) and Spanish (Nov 28–29) rounds: same passage, same process, same tempo-fit method.

## What the TTS catalog actually holds for Italian

Catalog: `/opt/muse/assets/voice-selector/voice_source.json` — 1,219 voices, all `avocado_v2` (same catalog as the French and Spanish castings).

- **Native Italian (`language: ita`): exactly 0 voices.** The catalog's only non-English native block is French (`fra`, 15 voices). There is no native it-IT voice at all — same situation as Spanish.
- **Accent "Italian": 8 voices** (4 male, 4 female), catalogued `language: eng` — character voices whose accent is "Italian". No regional qualifier exists anywhere in the catalog (no Roman/Tuscan/northern/southern distinction, and no other voice's description mentions Italian). Verified Nov 30, 2026: they synthesize Italian text cleanly with `--language it` (exact voice IDs returned by the TTS tool, no substitution; faster-whisper small/it transcribes every shortlisted sample as the complete passage, p=1.00).

## Full candidate pool (all 8 Italian-accent voices)

| Voice | ID | Gender | Catalog character | Sampled? |
|-------|----|--------|-------------------|----------|
| Affectionate Suitcase | `avocado_v2:vd2_r8_rep1k_0447_v068_28k_g5k` | M | Deep, **slow pacing**, tender delivery (Middle-aged) | ✅ #1 |
| Soulful Fountain | `avocado_v2:vd3_vd2_r8_rep1k_0447_v068_28k_g5k` | M | Mid-pitched, **slow pacing**, tender delivery (Middle-aged) — vd3 variant of the same base as #1 | ✅ #2 |
| Sunny Chimney | `avocado_v2:vd2_r8_rep1k_a013_v068_28k_g5k` | M | Mid-pitched, moderate pacing, cheerful welcoming delivery (Middle-aged); catalog flavor tags mention a Halloween/vampire character origin | ✅ #3 |
| Proud Tambourine | `avocado_v2:vd2_r82_rep5k_2019_v068_28k_g5k` | M | Mid-pitched, fast pacing, defiant delivery; rolling, bubbling timbre (Middle-aged) | ✅ #4 |
| Mirthful Geranium | `avocado_v2:vd3_vd2_r8_rep1k_0024_v068_28k_g5k` | F | Low-pitched, moderate pacing, joyful delivery (Older) | ✅ #5 |
| Cheerful Chestnut | `avocado_v2:vd2_r82_rep5k_2045_v068_28k_g5k` | F | Mid-high-pitched, fast pacing, cheerful, brassy delivery (Middle-aged) | ✅ #6 |
| Laughing Seed | `avocado_v2:vd2_r8_rep1k_0024_v068_28k_g5k` | F | High-pitched, moderate pacing, joyful delivery (Older) — vd2 variant of #5's base | — highest/joyful register, weakest narrator fit |
| Courteous Platter | `avocado_v2:vd3_vd2_r82_rep5k_2045_v068_28k_g5k` | F | High-mid-pitched, fast pacing, cheerful, glossy delivery (Middle-aged) — vd3 variant of #6's base | — near-duplicate of #6, glossier |

## Shortlist (auditioned; narrator register first)

| # | Voice | ID | Gender | Why it's on the bench | Sample | Duration / pace | Tempo fit |
|---|-------|----|--------|----------------------|--------|-----------------|-----------|
| 1 | Affectionate Suitcase | `avocado_v2:vd2_r8_rep1k_0447_v068_28k_g5k` | M | Deep, slow, tender — the closest analog to Rueful Umbrella's older-storyteller register in this pool | `samples-it/sample-it1-affectionate-suitcase_vd2_r8_rep1k_0447_v068_28k_g5k.mp3` | 36.8 s / ~147 wpm | **1.216** |
| 2 | Soulful Fountain | `avocado_v2:vd3_vd2_r8_rep1k_0447_v068_28k_g5k` | M | Mid-pitched variant of the same slow/tender storyteller profile | `samples-it/sample-it2-soulful-fountain_vd3_vd2_r8_rep1k_0447_v068_28k_g5k.mp3` | 35.1 s / ~154 wpm | **1.161** |
| 3 | Sunny Chimney | `avocado_v2:vd2_r8_rep1k_a013_v068_28k_g5k` | M | Mid, moderate, cheerful/welcoming — the warm explainer register (ignore the catalog's Halloween flavor tags; judge by ear) | `samples-it/sample-it3-sunny-chimney_vd2_r8_rep1k_a013_v068_28k_g5k.mp3` | 35.8 s / ~151 wpm | **1.183** |
| 4 | Proud Tambourine | `avocado_v2:vd2_r82_rep5k_2019_v068_28k_g5k` | M | Mid, fast, defiant/brassy — the energy bench; best male tempo fit in the pool | `samples-it/sample-it4-proud-tambourine_vd2_r82_rep5k_2019_v068_28k_g5k.mp3` | 34.2 s / ~158 wpm | 1.129 |
| 5 | Mirthful Geranium | `avocado_v2:vd3_vd2_r8_rep1k_0024_v068_28k_g5k` | F | Low-pitched, moderate, joyful (Older) — the strongest female narrator candidate; best fit of the six | `samples-it/sample-it5-mirthful-geranium_vd3_vd2_r8_rep1k_0024_v068_28k_g5k.mp3` | 33.2 s / ~163 wpm | 1.098 |
| 6 | Cheerful Chestnut | `avocado_v2:vd2_r82_rep5k_2045_v068_28k_g5k` | F | Mid-high, fast, cheerful/brassy — the brighter female bench | `samples-it/sample-it6-cheerful-chestnut_vd2_r82_rep5k_2045_v068_28k_g5k.mp3` | 35.9 s / ~151 wpm | **1.187** |

**Tempo fit** = Italian sample duration ÷ English reference duration (30.24 s, below) = the atempo factor that would fit the Italian take into the English timing. The series' comfort band from the French/Spanish fits is 0.85–1.15. **Flag: four of the six sit above the band (1.161–1.216)** — Italian runs longer than English for the same content and the two storyteller-pace voices are the slowest. Picking #1 would mean a ~1.22× speed-up on this passage (the French dub's worst per-beat fit was 1.136; the Spanish pilot's 1.117). A flag, not a disqualification — per-beat fits vary, and the owner picks by ear first.

## Audition passage

The SAME passage as the French and Spanish auditions (Ep1 beat 1 + the opening of beat 2), so the Italian samples are directly comparable to those rounds. The Italian text is the episode's own Italian script (`episodes/ep1-intro/script.it.md`, beats 1–2) — the same sentences a full dub would use — with "sRGB" spelled out as "S R G B" for TTS exactly as in the French and Spanish audition files.

**English (96 words):**
> s R G B. That thing is pretty straightforward, right? That is the question that got me into this mess. I asked it to the head of lookdev at the VFX studio I was working at. He just stared back at me, shell-shocked. You could tell he had one too many color battle scars. And that picked my interest. So what are colors anyway? When you think about it, a color doesn't really exist without an observer — light bounces off the world, reaches your eye, and your visual system interprets it as a colorful image.

**Italiano (90 words; also saved as `sample-passage.txt`):**
> S R G B. È piuttosto semplice, giusto? È la domanda che mi ha cacciato in questo guaio. L'ho posta al responsabile del lookdev dello studio di effetti visivi dove lavoravo. Mi ha solo fissato, con l'aria sconvolta. Si capiva che aveva troppe cicatrici di battaglia legate ai colori. E questo ha stuzzicato il mio interesse. Allora, cosa sono davvero i colori? Se ci pensi, un colore non esiste davvero senza un osservatore: la luce rimbalza sul mondo, raggiunge il tuo occhio e il tuo sistema visivo la interpreta come un'immagine colorata.

**English reference:** the same passage rendered with the series narrator, Rueful Umbrella (`avocado_v2:vd2_somber_umbrella`), at natural pace — `samples-it/sample-it0-english_rueful-umbrella.mp3`, 30.24 s / ~190 wpm. It is the tempo-fit baseline and an A/B reference, not a candidate.

## QC

- Exact voice IDs confirmed in the TTS output for all six renders plus the English reference copy — no substitutions.
- faster-whisper (small, it, p=1.00 on all six): every sample transcribes as the full passage, sentence-complete, key terms intact (cicatrici di battaglia legate ai colori, osservatore, sistema visivo, immagine colorata). Only ASR-grade noise ("L'opposta" for *L'ho posta*, "look dev" for the loanword *lookdev* — same class as the French/Spanish rounds). Full transcripts in `asr-samples.log`.

## Next step

Owner listens and picks by ear. The samples are on the Mac at `ColorScienceBook/episodes/ep1-intro/dub-it/samples-it/` (synced byte-verified): `sample-it0` is the English reference; `sample-it1`–`sample-it6` are the candidates, in the table order above. Once he picks, the winner records a first full episode through the same dub pipeline as French/Spanish — and nothing is uploaded until he has heard it.
