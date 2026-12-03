# Rueful Umbrella re-voice — status (coordinator table)

STAND-DOWN (Nov 26, ~13:50 UTC): the user builds ALL episodes locally on his
Mac. VM builds stopped; NO out/ syncs from the VM anymore. Coordinator's
remaining scope: Ep1 standard build_umbrella.py (inputs only), input prep
(record + scripts) for ep12/14/16/17. Eps 2–8, 10, 11, 13, 15 inputs are
synced by a separate worker. Ep9 is fully the user's.
Pass-1 results below are VM-side history (superseded by local builds).

| Ep | Record | Plains | Subs | Joins | Verify | Mac sync |
|----|--------|--------|------|-------|--------|----------|
| ep1-intro | ✓ 8 segs | INPUT PREP DONE: standard build_umbrella.py written (audio-umbrella swap incl. beat2a/2b, joins removed, 4s music title, font fallbacks in build/panels/overlays), join_umbrella.py filenames fixed to intro-episode-*, py_compile OK, inputs SYNCED, Mac audio-umbrella count = 8 verified. ⚠️ NO make_subtitles.py exists for ep1 — flagged to parent |
| ep2-whats-a-color-model | ✓ 6 segs | ✓ 178.32s | ✓ 38 cues ×7 (manual) | pass 2 | ✓ plains | PENDING (Mac asleep) — NOTE: portrait .ass caption fix dispatched (old DURS in panels.py) |
| ep3-hsv | ✓ 6 segs | ✓ 179.35s | ✓ 41 cues ×7 | pass 2 | ✓ plains | ✓ SYNCED (pass-1 set) |
| ep4-lms-pantone-xyz | ✓ 6 segs | ✓ 197.85s | ✓ 34 cues ×7 | pass 2 | ✓ plains | ✓ SYNCED (pass-1 set) |
| ep5-color-space | ✓ 6 segs | ✓ 196.12/196.03s | ✓ 35 cues ×7 | pass 2 | ✓ plains | ✓ SYNCED (pass-1 set) |
| ep6-dynamic-range | ✓ 6 segs | ✓ 178.95s | ✓ 39 cues ×7 | pass 2 | ✓ plains | ✓ SYNCED (Mac awake) |
| ep20-light-perception | ✓ 7 segs | ✓ 194.89s | ✓ 38 cues ×7 | pass 2 | ✓ plains | PENDING (Mac asleep again) |
| ep9-bt-standards | queued | | | | | |
| ep21-optics-lenses | ✓ 7 segs (VM) | REASSIGNED — user builds locally on Mac (pilot); VM rebuild skipped, nothing synced to Mac out/ | | | | parent verifies |
| ep22-display-fundamentals | queued | | | | | |
| ep23-projectors | queued | | | | | |
| ep24-screens | ✓ 6 segs | INPUT PREP DONE (build_umbrella.py to spec, helpers present, py_compile OK) — sync PENDING, flush running |
| ep7-sdr | ✓ 4 segs | ✓ 129.65s | ✓ 21 cues ×7 | pass 2 | ✓ plains | ✓ SYNCED (pass-1 set) |
| ep10-ycbcr | ✓ 6 segs | INPUT PREP DONE — sync PARTIAL (script+beat1/2 landed; beat3–6 pending, flush running) |
| ep12-dci-p3 | ✓ 3 segs | ✓ 62.45s | ✓ 11 cues ×7 | pass 2 | ✓ plains | ✓ SYNCED (pass-1 set) |
| ep13-hdr | ✓ 6 segs | INPUT PREP DONE — sync PARTIAL (build_umbrella.py landed; panels.py+audio pending, flush running) |
| ep25-paint | ✓ 6 segs | INPUT PREP DONE (build_umbrella.py+panels.py to spec) — sync PENDING, flush running |
