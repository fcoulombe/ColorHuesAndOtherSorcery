# What is Point Sampling? — manifest

## Dec 23, 2026 — Mac build failure: wrong make_subtitles.py on the Mac (fixed)

The episode's first Mac build (Dec 23, 2026) failed at
make_subtitles.py with `AssertionError: fr beat 1: 13 vs 9`.
Root cause was NOT a table misalignment in this folder: the
make_subtitles.py sitting in the Mac's copy of this episode
folder was the **Reflection episode's** make_subtitles.py
(49,989 bytes, 500 lines; docstring "Subtitles for the
Reflection episode", FR beat 1 opening "Toute photographie
commence par un rebond", all tables [9, 9, 10, 9]). Its literal
FR table (9 entries) was checked against the EN table derived
at runtime from this episode's current panels.py (13 sentences)
— hence 13 vs 9. The VM's own make_subtitles.py (49,398 bytes)
is correct: a programmatic check of every table against EN
[13, 10, 12, 11] shows all seven languages (fr, es, it, pt-br,
pt-pt, zh, pa) aligned on all four beats; no table data was
changed. The retry driver never hit the assert because it ran
the VM's correct file on the VM. The Mac sync manifest recorded
this file as synced at the correct VM size, but the sync
compares VM↔manifest, never VM↔Mac bytes, so the wrong file
on the Mac was invisible to it.

Fix and verification (Dec 23, 2026):
- Ran the VM's make_subtitles.py end-to-end: exit 0
  (en 103, fr 94, es 91, it 94, pt-br 87, pt-pt 87, zh 65,
  pa 80 cues; studio SRT 103 cues at +10.0 s). All 9
  regenerated SRTs are byte-identical to the previously
  shipped ones — no cue changed in any language.
- Pushed to the Mac serially, every file byte-verified
  (bytes_written == VM size): make_subtitles.py (49,398) and
  the 9 SRTs in subtitles/ (en 8,002; en.studio 8,002;
  fr 8,609; es 8,226; it 8,318; pa 14,023; pt-br 7,896;
  pt-pt 7,944; zh 6,857).
- Re-fetched the Mac's make_subtitles.py after the push:
  byte-identical to the VM copy (cmp clean). The episode is
  build-ready again; the rebuild itself is François's run.
