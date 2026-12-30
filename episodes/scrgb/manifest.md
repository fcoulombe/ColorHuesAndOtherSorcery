# Ep132 — What is scRGB? (slug: scrgb)

- Narration: 520 words (beats 122 / 136 / 132 / 130), counted from panels.NARR before recording.
- Claims audit: passed before recording; anchors in source.md (IEC 61966-2-2 spine: scRGB shares the sRGB primaries and D65 white, linear transfer, extended range below 0 and above 1; reference white (1, 1, 1) at 80 nits, so value v maps to 80·v nits; 16-bit float / 64-bit integer encodings; first shipped in GDI+ with Windows Vista).
- Cards: v2 hue 110.0 (position 13 of the section), title only, intro == outro hue.
- TAIL_PAD {1: 0.47, 2: 0.45, 3: 0.34} from Mac ASR tails. HEADERS == panels.TITLES by construction in build_umbrella.py.
- Build: Mac, from the GitHub clone (repo main e4e17d7), Dec 30, 2026 — make_clips.py then `build_all.py scrgb` under /tmp/chaos-build-lock (log ~/build-log-cs-atlas-tail.txt). This replaces the earlier Dec 30 Mac build whose finals were wiped before pull-back; the rebuild reproduces its probed duration exactly (234.50 s).
- Finals: landscape with-intro-outro 234.500 s (md5 d5e9242e711d73ebbac041ce28443267), portrait 234.500 s — both 8 mov_text subtitle tracks. Gate: ≤300 s ✓ (65 s headroom).
- Frame audit: whole-episode pass on the pulled master — intro card (title only, hue 110.0 family), all four beat starts (header pill gated clear of in-clip headlines), the sRGB triangle at its true primaries inside the CIE 1931 locus with D65 marked, the nit ladder exact (0.25→20, 0.5→40, 1→80, 2→160, 4→320, 8→640, 12.5→1,000 nits; anchor (1, 1, 1)), the Windows Vista / GDI+ shipping chip, outro card hue matched to intro. No defects found.
- Package: files/publishing/staging/color-spaces-section/ep132-scrgb/ — scrgb-landscape.mp4 (md5 as above), thumbnail.png (6.5 s frame of the master), description.txt (Previous = Ep131 ACEScg VIDEO_ID placeholder; Next = Ep133 YCoCg VIDEO_ID placeholder), subtitles/ with all 16 files (studio set derived at packaging via +10.000 s shift; the derived English studio file is byte-identical to the episode's own en.studio.srt; PT-BR and PT-PT genuinely distinct).
- Flags: none open.
