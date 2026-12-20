# Portuguese casting — round 1 (Nov 30, 2026)

Casting only — auditions only, no episode recorded until the owner picks by ear. This mirrors the French (Nov 28) and Spanish (Nov 28–29) rounds: same passage, same process, same tempo-fit method.

## What the TTS catalog actually holds for Portuguese

Catalog: `/opt/muse/assets/voice-selector/voice_source.json` — 1,219 voices, all `avocado_v2` (same catalog as the French and Spanish castings).

- **Native Portuguese (`language: por`): exactly 0 voices.** The catalog's only non-English native block is French (`fra`, 15 voices). There is no native pt-BR or pt-PT voice at all — same situation as Spanish and Italian.
- **There is no "Portuguese" accent label in the catalog.** The Portuguese pool is the accent **"Brazilian": 11 voices** (7 male, 4 female), catalogued `language: eng` — character voices whose accent is Brazilian. No other voice's description mentions Portuguese, Brazilian, Mandarin-style regional splits, or anything else Portuguese-adjacent.
- **That matches the script:** `episodes/ep1-intro/script.pt.md` is Brazilian Portuguese (você register throughout — "Se você parar para pensar", "o seu sistema visual"), so the Brazilian-accent pool is the right pool; a European-Portuguese dub would have neither voices nor a script. Verified Nov 30, 2026: the shortlisted voices synthesize the Brazilian script cleanly with `--language pt` (exact voice IDs returned by the TTS tool, no substitution; faster-whisper small/pt transcribes every shortlisted sample as the complete passage, p=1.00).

## Full candidate pool (all 11 Brazilian-accent voices)

| Voice | ID | Gender | Catalog character | Sampled? |
|-------|----|--------|-------------------|----------|
| Honest Log | `avocado_v2:vd2_r8_rep1k_a042_v068_28k_g5k` | M | Deep, moderate pacing, earnest delivery; resonant, rumbling, thunderous timbre (Middle-aged) | ✅ #1 |
| Genial Custard | `avocado_v2:vd2_r82_rep5k_2498_v068_28k_g5k` | M | Deep, moderate pacing, composed delivery; rumbling, gruff, resonant timbre (Middle) | ✅ #2 |
| Devoted Bowl | `avocado_v2:vd2_tender_keepsake` | M | Mid-pitched, slow pacing, tender delivery (Middle-aged) | ✅ #3 |
| Beaming Cello | `avocado_v2:vd2_r82_rep5k_1903_v068_28k_g5k` | M | Very deep, slow pacing, smug delivery (Middle-aged) | ✅ #4 |
| Irked Stewpot | `avocado_v2:vd2_r82_rep5k_2234_v068_28k_g5k` | M | Very deep, moderate pacing, indignant delivery; smoky, warm, resonant timbre (Middle-aged) | ✅ #5 |
| Adoring Flower | `avocado_v2:vd3_vd2_r82_rep5k_2290_v068_28k_g5k` | F | Mid-pitched, fast pacing, exuberant delivery (Middle-aged) | ✅ #6 |
| Giggly Bell | `avocado_v2:vd2_fizzy_bell` | F | Very high-pitched, fast pacing, energetic; reedy, fragile timbre (Middle-aged) | — weakest narrator register in the pool |
| Befuddled Shelf | `avocado_v2:vd2_r8_rep1k_0486_v068_28k_g5k` | M | Deep, moderate pacing, **bewildered** delivery (Middle-aged) | — delivery register is the joke, not narration |
| Affectionate Pompom | `avocado_v2:vd2_r82_rep5k_2290_v068_28k_g5k` | F | High-pitched, moderately fast, exuberant/bubbly (Middle-aged) — vd2 base of #6 | — higher/bubblier variant of #6's base |
| Modest Seashell | `avocado_v2:vd2_r82_rep5k_2302_v068_28k_g5k` | F | Very high-pitched, moderate pacing, sheepish; catalog tags it **cartoonish** (Middle-aged) | — cartoon register |
| Merry Treetop | `avocado_v2:vd3_vd2_r82_rep5k_1903_v068_28k_g5k` | M | Mid-pitched, slow pacing, confident, silvery delivery (Middle-aged) — vd3 variant of #4's base | — near-duplicate of #4 |

The female bench is thin: all 4 female voices are high/very-high, bubbly or cartoonish character registers. Adoring Flower (mid-pitched variant) is the only one auditioned — the strongest of the four, and the owner's ear decides whether any female Portuguese voice is viable at all.

## Shortlist (auditioned; narrator register first)

| # | Voice | ID | Gender | Why it's on the bench | Sample | Duration / pace | Tempo fit |
|---|-------|----|--------|----------------------|--------|-----------------|-----------|
| 1 | Honest Log | `avocado_v2:vd2_r8_rep1k_a042_v068_28k_g5k` | M | Deep, earnest, resonant/rumbling — the cleanest narrator profile in the pool | `samples-pt/sample-pt1-honest-log_vd2_r8_rep1k_a042_v068_28k_g5k.mp3` | 38.8 s / ~146 wpm | **1.282** |
| 2 | Genial Custard | `avocado_v2:vd2_r82_rep5k_2498_v068_28k_g5k` | M | Deep, composed, gravelly/resonant — the gravitas bench | `samples-pt/sample-pt2-genial-custard_vd2_r82_rep5k_2498_v068_28k_g5k.mp3` | 40.0 s / ~141 wpm | **1.323** |
| 3 | Devoted Bowl | `avocado_v2:vd2_tender_keepsake` | M | Mid, slow, tender — the storyteller-pace bench, and the least-bad male tempo fit | `samples-pt/sample-pt3-devoted-bowl_vd2_tender_keepsake.mp3` | 35.2 s / ~160 wpm | **1.164** |
| 4 | Beaming Cello | `avocado_v2:vd2_r82_rep5k_1903_v068_28k_g5k` | M | Very deep, slow, dark — Rueful Umbrella's pitch class; catalog says "smug", judge by ear | `samples-pt/sample-pt4-beaming-cello_vd2_r82_rep5k_1903_v068_28k_g5k.mp3` | 39.0 s / ~145 wpm | **1.288** |
| 5 | Irked Stewpot | `avocado_v2:vd2_r82_rep5k_2234_v068_28k_g5k` | M | Very deep, moderate; smoky/warm/resonant timbre (catalog delivery tag is "indignant") | `samples-pt/sample-pt5-irked-stewpot_vd2_r82_rep5k_2234_v068_28k_g5k.mp3` | 39.7 s / ~142 wpm | **1.312** |
| 6 | Adoring Flower | `avocado_v2:vd3_vd2_r82_rep5k_2290_v068_28k_g5k` | F | Mid-pitched, fast, exuberant — the only female voice auditioned, and the only in-band fit of the six | `samples-pt/sample-pt6-adoring-flower_vd3_vd2_r82_rep5k_2290_v068_28k_g5k.mp3` | 28.6 s / ~197 wpm | 0.947 |

**Tempo fit** = Portuguese sample duration ÷ English reference duration (30.24 s, below) = the atempo factor that would fit the Portuguese take into the English timing. The series' comfort band from the French/Spanish fits is 0.85–1.15. **This is the round's biggest caveat: five of the six — the entire male bench — sit above the band (1.164–1.323).** Portuguese runs longer than English for the same content, and these male voices are deliberate pacers on top of that. A male-voice Portuguese dub would need ~1.2–1.3× speed-ups on passages like this one — well beyond anything the French (worst 1.136) or Spanish (worst pilot beat 1.117) dubs needed, into territory where atempo artifacts become audible. Per-beat fits will vary, but the direction is consistent across five independent voices. A flag, not a disqualification — but if the owner picks a male voice, expect the fitting step to be the hard part of that dub.

## Audition passage

The SAME passage as the French and Spanish auditions (Ep1 beat 1 + the opening of beat 2), so the Portuguese samples are directly comparable to those rounds. The Portuguese text is the episode's own Portuguese script (`episodes/ep1-intro/script.pt.md`, beats 1–2) — the same sentences a full dub would use — with "sRGB" spelled out as "S R G B" for TTS exactly as in the French and Spanish audition files.

**English (96 words):**
> s R G B. That thing is pretty straightforward, right? That is the question that got me into this mess. I asked it to the head of lookdev at the VFX studio I was working at. He just stared back at me, shell-shocked. You could tell he had one too many color battle scars. And that picked my interest. So what are colors anyway? When you think about it, a color doesn't really exist without an observer — light bounces off the world, reaches your eye, and your visual system interprets it as a colorful image.

**Português (94 words; also saved as `sample-passage.txt`):**
> S R G B. Isso é bem simples, certo? Essa é a pergunta que me meteu nessa confusão. Fiz essa pergunta ao chefe de lookdev do estúdio de efeitos visuais onde eu trabalhava. Ele apenas me encarou, atordoado. Dava para ver que ele tinha cicatrizes de batalha demais com cores. E isso despertou meu interesse. Então, o que são as cores, afinal? Se você parar para pensar, uma cor não existe de verdade sem um observador: a luz rebate no mundo, chega ao seu olho e o seu sistema visual a interpreta como uma imagem colorida.

**English reference:** the same passage rendered with the series narrator, Rueful Umbrella (`avocado_v2:vd2_somber_umbrella`), at natural pace — `samples-pt/sample-pt0-english_rueful-umbrella.mp3`, 30.24 s / ~190 wpm. It is the tempo-fit baseline and an A/B reference, not a candidate.

## QC

- Exact voice IDs confirmed in the TTS output for all six renders plus the English reference copy — no substitutions.
- faster-whisper (small, pt, p=1.00 on all six): every sample transcribes as the full passage, sentence-complete, key terms intact (cicatrizes de batalha demais com cores, observador, sistema visual, imagem colorida). Only ASR-grade noise ("Luke Deve"/"Luke Dev" for the English loanword *lookdev*; Whisper's occasional Spanish-style "cicatrices" spelling — same class as the French/Spanish rounds). Full transcripts in `asr-samples.log`.

## Next step

Owner listens and picks by ear. The samples are on the Mac at `ColorScienceBook/episodes/ep1-intro/dub-pt/samples-pt/` (synced byte-verified): `sample-pt0` is the English reference; `sample-pt1`–`sample-pt6` are the candidates, in the table order above. Once he picks, the winner records a first full episode through the same dub pipeline as French/Spanish — and nothing is uploaded until he has heard it.
