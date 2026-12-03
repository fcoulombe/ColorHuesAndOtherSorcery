# Episode manifest — What's a Color Model (3-minute episode, v2)

Build: visuals looped to narration length per chapter; narration atempo 0.92; 1280x720.
To localize: translate script.en.md (see ../.. files: color-model-episode-3min-script.md)
into script.<lang>.md with the SAME chapter IDs, synthesize per-chapter audio into the
same slots, rerun the same assembly. Nothing else changes.

| Chapter | Visual clip | Text baked into visual? | Audio slot |
|---|---|---|---|
| ch1 — model is math | media-generation-color-model-01-what-is-a-model-0-8ea568ce-583d-4736-acec-98cf5d018b17.mp4 | yes (EN labels, mostly symbolic: tuples, sliders) | ch1.mp3 |
| ch2 — RGB primaries | media-generation-color-model-02-rgb-additive-su-0-39523130-93a8-45d9-8ec9-aba679b353ab.mp4 | yes (EN labels; known messy frame) | ch2.mp3 |
| ch3 — additive vs subtractive | media-generation-color-model-04-additive-subtra-0-51337bf7-9c24-4d35-8a63-8f84ade138a1.mp4 | yes (EN titles) | ch3.mp3 |
| ch4 — color depth | media-generation-color-model-05-color-depth-0-b5e16b12-2a30-4a99-929f-11667c8440d8.mp4 | yes (EN title; numbers universal) | ch4.mp3 |
| ch5 — quantization staircase | media-generation-color-model-03-bit-depth-quant-0-31cb2933-4a21-41a4-93d7-9f345cb47c23.mp4 | yes (EN title; some garbled small print) | ch5.mp3 |
| ch6 — banding / recap | media-generation-color-model-06-banding-v2-nopr-0-ace58f31-3b6a-4ff1-9f25-66eb4e89ce71.mp4 | yes (short EN labels: "8 bits — smooth", "1 bit per channel") | ch6.mp3 |

Localization notes for THIS episode:
- All six visuals have some baked English text (they predate the text-free rule).
  Numbers/symbols dominate in ch1/ch4; the worst for localization are ch2/ch3 titles.
  A strict localized edition would regenerate ch2/ch3 text-free; a pragmatic one
  ships with subtitles + localized narration and keeps visuals as-is.
- Intro sting is language-neutral by design (cover + title + author name) — reuse as-is.
- Voice (en): Helio. For fr/es/it/pt/zh pick one consistent voice per language and record it here when built.
- pa: no TTS available — subtitles-first edition (see ../README.md).
