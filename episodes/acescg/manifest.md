# Ep131 — What is ACEScg? (slug: acescg)

- Narration: 555 words (beats 123 / 138 / 166 / 128), counted from panels.NARR before recording.
- Claims audit: passed before recording; anchors in source.md (ACES documentation / SMPTE ST 2065-1 spine: AP0 imaginary primaries enclosing the visible locus, D60 white, ACES2065-1 as half-float OpenEXR interchange; AP1 working primaries for ACEScg; ACEScc pure log on AP1, ACEScct log with linear toe below 0.0078125; AP0↔AP1 conversion as a primaries matrix change at the same white; floating-point values unbounded, reference diffuser at 1.0).
- Cards: v2 hue 332.5 (position 12 of the section), title only, intro == outro hue.
- TAIL_PAD {1: 0.45, 2: 0.45, 3: 0.42} from Mac ASR tails. HEADERS == panels.TITLES by construction in build_umbrella.py.
- Build: Mac, from the GitHub clone (repo main e4e17d7), Dec 30, 2026 — make_clips.py then `build_all.py acescg` under /tmp/chaos-build-lock (log ~/build-log-cs-atlas-tail.txt). Clips 58.13 / 59.40 / 67.50 / 54.63 s.
- Finals: landscape with-intro-outro 256.433 s (md5 9365bb59dcf005e77b010b85234d5d72), portrait 256.433 s — both 8 mov_text subtitle tracks. Gate: ≤300 s ✓ (44 s headroom).
- Frame audit: whole-episode pass on the pulled master — intro card (title only, hue 332.5 family), all four beat starts (header pill shows the beat title, in-clip headline gated clear at every beat start), AP0/AP1 chromaticity constructions (AP0 triangle enclosing the locus, AP1 nested inside, D60 marked, "Same White / Same Color / New Primaries Only"), the linear-addition demo (0.40 + 0.40 = 0.80, uniform grey cells), outro card hue matched to intro. No defects found.
- Package: files/publishing/staging/color-spaces-section/ep131-acescg/ — acescg-landscape.mp4 (md5 as above), thumbnail.png (6.5 s frame of the master), description.txt (Previous = Ep130 ProPhoto RGB VIDEO_ID placeholder; Next = Ep132 scRGB VIDEO_ID placeholder), subtitles/ with all 16 files (studio set derived at packaging via +10.000 s shift; the derived English studio file is byte-identical to the episode's own en.studio.srt; PT-BR and PT-PT genuinely distinct).
- Flags: none open.
