# Build manifest — What is Mitchell Filtering? (Ep102, mitchell-filtering)

Prepped Dec 26, 2026 for a MAC build (owner direction: author on
the VM, render on the Mac). Everything below was pushed to
/Users/fcoulombe/src/ColorScienceBook/episodes/mitchell-filtering/
and byte-verified (sizes via files.list, text read-back, binaries
by upload-back md5). build-tools/sections.json was pushed too
(it carries Ep102/Ep103; the join/build registry derives from it).

## The combined Mac command (parent hands this over; both episodes)

    cd /Users/fcoulombe/src/ColorScienceBook/episodes/mitchell-filtering && python3 make_clips.py 2>&1 | tee ~/build-log-mitchell-lanczos.txt
    cd /Users/fcoulombe/src/ColorScienceBook/episodes/lanczos-resampling && python3 make_clips.py 2>&1 | tee -a ~/build-log-mitchell-lanczos.txt
    cd /Users/fcoulombe/src/ColorScienceBook && python3 build-tools/clean_all.py mitchell-filtering lanczos-resampling 2>&1 | tee -a ~/build-log-mitchell-lanczos.txt && python3 build-tools/build_all.py mitchell-filtering lanczos-resampling 2>&1 | tee -a ~/build-log-mitchell-lanczos.txt

(One combined command for both slugs per the commission; the
log is ~/build-log-mitchell-lanczos.txt. Fresh folders — no
stale clips exist, so no rm step is needed.)

## Expected results

- Clips: 8 (4 beats × landscape + portrait), durations from the
  fitted takes: beat1 59.30 s, beat2 56.78 s, beat3 65.22 s,
  beat4 52.33 s (plain cut total 233.3 s).
- Finals: landscape-with-intro-outro ≈ 253 s, portrait ≈ 253 s,
  8 subtitle streams each (en + fr/es/it/pt-br/pt-pt/zh/pa).
- Subtitle cue counts (from the VM run of make_subtitles.py):
  en 67, fr 61, es 60, it 60, pt-br 60, pt-pt 59, zh 47, pa 54.
- On-screen measured values the build should reproduce:
  detail kept (foliage ÷3): B-spline 20%, Mitchell 52%,
  Catmull-Rom 80%, bilinear 54%; rooftop edge: Mitchell
  overshoot/undershoot 0.0%/0.0%, width 1.83; Catmull-Rom
  undershoot 3.1%, width 1.50; kernel minima: Mitchell −0.036,
  Catmull-Rom −0.074.

## Mac-environment audit of the new code

make_clips.py imports: json, math, os, subprocess, sys, numpy,
PIL — all Mac-verified. External calls: ffprobe only (segment
durations). Fonts resolve bundled-first from the episode's own
fonts/ (DejaVuSans + DejaVuSans-Bold pushed below) — no
/usr/share/fonts dependence. build_umbrella.py / join_umbrella.py
/ panels.py / make_subtitles.py / make_timings.py are the fleet
templates (Mac-proven on OIT/Screen-Door) with episode data
swapped. No network, no /tmp state, no VM-only paths.

## Files (md5, VM side)

See the push verification table in the production report; the
authoritative list is the folder itself: 7 .py at the root,
timings.json, chapters.md, script.md + 7 script.<lang>.md,
source.md, stub.md, manifest.md, 4 cards (intro/outro × 2
orientations, title-only per the Dec 26, 2026 ruling; outro hue
208.3°), audio/ placeholders ×4, audio-umbrella/ takes ×4
(Rueful Umbrella; raw 54.32 / 51.88 / 59.52 / 47.80 s),
plates/ ×3 jpg + 3 generation sidecars, fonts/ ×2,
subtitles/ ×9 srt.
