# Ep133 — What is YCoCg? (slug: ycocg)

- Narration: 519 words (beats 114 / 132 / 126 / 147), counted from panels.NARR before recording.
- Claims audit: passed before recording; anchors in source.md (Malvar / Sullivan / Srinivasan spine: YCoCg splits luma from the orange (Co) and green (Cg) chroma axes; the reversible YCoCg-R form uses additions and bit shifts only, no multipliers and no loss; authors' tests report roughly +0.5 dB coding gain over YCbCr at much lower computational cost — stated on screen as the authors' result, not a universal figure).
- Cards: v2 hue 247.5 (position 14 of the section), title only, intro == outro hue.
- TAIL_PAD {1: 0.23, 2: 0.19, 3: 0.38} from Mac ASR tails. HEADERS == panels.TITLES by construction in build_umbrella.py.
- Build: Mac, from the GitHub clone (repo main e4e17d7), Dec 30, 2026 — make_clips.py then `build_all.py ycocg` under /tmp/chaos-build-lock (log ~/build-log-cs-atlas-tail.txt).
- Finals: landscape with-intro-outro 242.100 s (md5 d15a4d14f12eacafe6ef3e94bbb29c11), portrait 242.133 s — both 8 mov_text subtitle tracks. Gate: ≤300 s ✓ (58 s headroom).
- Frame audit: whole-episode pass on the pulled master — intro card (title only, hue 247.5 family), all four beat starts (header pill gated clear of in-clip headlines), the RGB three-brightness-copies demonstration on the computed test image, the single-pixel transform build-up (R 120 · G 106 · B 86), the YCoCg-R shifts headline, the coding-gain bars hedged as "In their tests / Authors' Tests", outro card hue matched to intro. No defects found.
- Package: files/publishing/staging/color-spaces-section/ep133-ycocg/ — ycocg-landscape.mp4 (md5 as above), thumbnail.png (6.5 s frame of the master), description.txt (Previous = Ep132 scRGB VIDEO_ID placeholder; Next = Ep134 Dissolve VIDEO_ID placeholder), subtitles/ with all 16 files (studio set derived at packaging via +10.000 s shift; the derived English studio file is byte-identical to the episode's own en.studio.srt; PT-BR and PT-PT genuinely distinct).
- Flags: none open.
