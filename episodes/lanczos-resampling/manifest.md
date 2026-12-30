# What is Lanczos Resampling? (Ep103) — Mac build manifest

PRODUCTION COMPLETE on the VM, Dec 26, 2026. Mac prep pushed
and verified the same day (table below). Build route: MAC —
do NOT render clips or finals on the VM.

## The combined command (parent hands this over; covers both
## new episodes, one log)

    cd /Users/fcoulombe/src/ColorScienceBook/episodes/mitchell-filtering && python3 make_clips.py 2>&1 | tee ~/build-log-mitchell-lanczos.txt
    cd /Users/fcoulombe/src/ColorScienceBook/episodes/lanczos-resampling && python3 make_clips.py 2>&1 | tee -a ~/build-log-mitchell-lanczos.txt
    cd /Users/fcoulombe/src/ColorScienceBook && python3 build-tools/clean_all.py mitchell-filtering lanczos-resampling 2>&1 | tee -a ~/build-log-mitchell-lanczos.txt && python3 build-tools/build_all.py mitchell-filtering lanczos-resampling 2>&1 | tee -a ~/build-log-mitchell-lanczos.txt

Fresh folders — no stale clips, no rm step needed.

## Expected results

- make_clips.py: 8 clips (4 beats x landscape/portrait).
  Segment durations 49.81 / 58.54 / 67.61 / 60.52 s.
- build_all: finals ~256 s, both orientations, 8 subtitle
  streams each (en + fr/es/it/pt-br/pt-pt/zh/pa).
- Subtitle cue counts (from the VM run of make_subtitles.py):
  en 66, fr 63, es 61, it 58, pt-br 60, pt-pt 60, zh 49,
  pa 55; all tracks end 00:03:56,485.
- On-screen values the build must reproduce (computed at
  import): detail kept a=2 80% / a=3 103%; rooftop edge a=3
  undershoot 3.8% (overshoot 1.8%); frequency responses —
  Lanczos a=3 passes 0.50 at Nyquist and is ~0.01 by 0.75
  cycles/sample, the tent sags to 0.41 at Nyquist.

## Mac-environment audit of the new code

make_clips.py imports json/math/os/subprocess/sys/numpy/PIL
only; the sole external call is ffprobe (segment durations).
Kernels are the closed-form sinc products — no scipy. Fonts
resolve bundled-first from the episode's own fonts/ (the Mac
has no /usr/share/fonts). Plates are the same three JPEGs as
Ep102 (byte-identical copies). Cards were generated on the VM
with the current title-only generators (intro 10.0 s, outro
6.0 s, outro hue 345.8) and pushed — cards do not travel in
the sync set. build-tools/sections.json on the Mac carries
both episodes at Filtering positions 102/103 (pushed and
verified during the Ep102 prep).

## Verification (Dec 26, 2026)

Every file below was pushed with files.write (byte-for-byte)
or arrived via the sync set, then verified: sizes via
files.list, TAIL_PAD read-back in panels.py and
build_umbrella.py, and md5 of every binary via files.upload
read-back against the VM originals. (Table in the production
report to the parent.)
