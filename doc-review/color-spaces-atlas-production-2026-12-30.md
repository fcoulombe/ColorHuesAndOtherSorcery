# Color Spaces and Models atlas (Ep120–133) — production state

Commission: owner, Dec 30, 2026, 10:44 EST — "Keep producing what you haven't
produced." All fourteen authored from scratch (census:
doc-review/unproduced-census-plan-2026-12-30.md). Pipeline per episode:
script (narration-only word count verified before recording) → claims audit
vs primary sources → record (Rueful Umbrella, build-tools/umbrella_record.py)
→ ASR timings on the Mac (~/chaos-whisper-venv, faster-whisper small) →
TAIL_PAD set from measured tails → cards (make_intro_cards.py /
make_outro_cards.py, v2 hues, title only) → Mac build under
/tmp/chaos-build-lock (make_clips.py explicitly, then build_all.py <slug>)
→ verify (≤300 s with-intro-outro, 8 subtitle tracks, frame audit) →
package in files/publishing/staging/color-spaces-section/ (16 subtitle
files, studio set derived at packaging via +10.000 s shift, byte-verified
against the episode's English studio file).

Hues (anchor 259.9°, golden angle 137.508° by within-section position):
cielab 259.9 · cieluv 37.4 · oklab 174.9 · oklch 312.4 · munsell 89.9 ·
ncs 227.4 · ictcp 4.9 · ipt 142.5 · cam16 280.0 · adobe-rgb 57.5 ·
prophoto-rgb 195.0 · acescg 332.5 · scrgb 110.0 · ycocg 247.5.

Chains: Ep119 (ZHR19xOnXtI) → Ep120 … Ep133 → Ep134 placeholder.

PAUSE (owner's instruction, Dec 30, 2026, 14:13 EST): the Mac project tree is
being fully wiped, resynced from the VM and rebuilt. All Mac-side building is
PAUSED until the parent confirms the wipe+resync+rebuild completed. VM-side
checkpoint verified Dec 30, 2026, ~14:15 EST: Ep120–130 folders are COMPLETE
on the VM (all 9 core files, 4 takes, timings.json, 9 subtitle files, both
with-intro-outro finals, manifest.md) and all 11 staging packages are complete
(landscape master, thumbnail, description, 16 subtitle files). Ep131–133
folders are VM-side through the timings stage (all core files, 4 takes,
timings.json); their Mac-side clips/builds were in progress and will be wiped
and rebuilt after the resync — expected under the owner's instruction.

| Ep | Slug | Words | Duration | Audit | Package | Status |
|---|---|---|---|---|---|---|
| 120 | cielab | 526 | 237.63 s | passed (spine in source.md) | ep120-cielab | DONE — packaged, 16 subtitle files byte-verified; two frame-audit defects fixed and re-verified |
| 121 | cieluv | 530 | 249.13 s | passed 13/13 (ISO/CIE 11664-5) | ep121-cieluv | DONE — packaged, 16 subtitle files byte-verified |
| 122 | oklab | 510 | 233.63 s | passed (Ottosson post) | ep122-oklab | DONE — packaged, 16 subtitle files byte-verified |
| 123 | oklch | 510 | 231.77 s | passed (Ottosson post; CSS Color 4) | ep123-oklch | DONE — packaged, 16 subtitle files byte-verified |
| 124 | munsell-color-system | 530 | 254.60 s | passed (spine in source.md) | ep124-munsell-color-system | DONE — packaged, 16 subtitle files byte-verified |
| 125 | natural-color-system | 529 | 257.50 s | passed (spine in source.md) | ep125-natural-color-system | DONE — packaged, 16 subtitle files byte-verified |
| 126 | ictcp | 515 | 230.60 s | passed (BT.2100/BT.2124 spine; all on-screen values computed) | ep126-ictcp | DONE — packaged, 16 subtitle files byte-verified |
| 127 | ipt | 529 | 242.13 s | passed (Ebner & Fairchild 1998 spine, source.md anchors) | ep127-ipt | DONE — packaged, 16 subtitle files byte-verified (three crews: two died in daemon restarts, third resumed and finished) |
| 128 | cam16 | 553 | 254.90 s | passed (Li et al. 2017; CIE 248:2022) | ep128-cam16 | DONE — packaged, 16 subtitle files byte-verified |
| 129 | adobe-rgb | 510 | 227.23 s | passed (Adobe RGB (1998) spec) | ep129-adobe-rgb | DONE — packaged, 16 subtitle files byte-verified |
| 130 | prophoto-rgb | 501 | 234.63 s | passed (ROMM / ISO 22028-2 spine) | ep130-prophoto-rgb | DONE — packaged, 16 subtitle files byte-verified. FLAG: finals built on the VM (identical machinery, md5-synced to the Mac) because /tmp/chaos-build-lock was held all session by the clean-rebuild-2026-12-30 marathon; Mac rebuild queued on the Mac and should reproduce them — confirm before staging |
| 131 | acescg | 555 | — | passed (ACES docs / ST 2065-1 spine) | — | CHECKPOINTED VM-side (takes, cards hue 332.5, timings, TAIL_PAD {1: 0.45, 2: 0.45, 3: 0.42}); PAUSED before Mac build — resumes at make_clips |
| 132 | scrgb | 520 | (Mac build probed 234.50 s, will be wiped) | passed (IEC 61966-2-2 spine) | — | CHECKPOINTED VM-side (takes, cards hue 110.0, timings, TAIL_PAD {1: 0.47, 2: 0.45, 3: 0.34}, generated subtitles pulled back); Mac build finished 14:14 EST but finals not pulled back — resumes at rebuild + frame audit + package |
| 133 | ycocg | 519 | — | passed (Malvar/Sullivan/Srinivasan spine) | — | CHECKPOINTED VM-side (takes, cards hue 247.5, timings, TAIL_PAD {1: 0.23, 2: 0.19, 3: 0.38}); PAUSED before Mac build — resumes at make_clips |
