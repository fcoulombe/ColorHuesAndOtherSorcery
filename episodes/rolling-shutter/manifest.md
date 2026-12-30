# What is Rolling Shutter? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into `out/`.

Created Dec 28, 2026 by the owner-approved split of What is Shutter
Speed? (doc-review/cameras-trim-proposals-2026-12-28.md). **Episode 57**
in the 172-episode order, Cameras section. Card hue: Cameras position 6,
hue scheme v2 nominal 157.0°.

## SOURCE / INHERITANCE note
Beat 2 ("The Frame Is Not an Instant") is the parent's original Beat 3,
inherited WHOLE: its recorded take (audio-umbrella/beat2.mp3, md5
139eb757bb008e63191022104d74c820 — identical to the parent's pre-split
beat3 take and to the backup at
files/hidden_files/cameras-trim-split-backup-2026-12-28/shutter-speed/),
its subtitle text in all 8 tracks and its beat text are unchanged;
timings were re-derived in this folder (make_timings.py) like every
beat. Beats 1 and 3 are new: Beat 1 (44 words) re-grounds the premise —
the shutter's bargain was a length of time, and no frame is exposed all
at once; Beat 3 (14 words) is the one-line close handing to the
aperture. Both recorded Dec 28, 2026 (Rueful Umbrella,
build-tools/umbrella_record.py). Narration total 262 words
(44 + 204 inherited + 14).

## VISUALS note
Genuine 3D per the Dec 26–27 bar: a 3D street scene (car, poles,
propeller) rendered with COMPUTED readout — each horizontal band is
rendered at the capture time of its lines (t − (1 − y/H)·T_READ), so
the poles' lean (camera pan), the car's slant and the bent propeller
are simulated by the timing, not drawn. Beat 1 is that simulation;
Beat 2's rolling-shutter passage is re-rendered from the same
simulation; its motion-blur passage keeps the parent's waterfall
plate and its 180°-disc passage stays drawn (genuinely
diagrammatic). Beat 3 shows the same street taken all at once
(global readout) under the close line. Text follows
doc-review/text-fix-patterns-2026-12-27.md (header-pill gating,
caption end-gates, one owner per bottom baseline).

## FINALS (Dec 28, 2026, Mac build, JOIN DONE)
- out/rolling-shutter-episode-landscape-with-intro-outro.mp4 — 126.27 s,
  8 subtitle tracks, md5 447d703bfaa4bead0d0f8cbc5242003b (Mac final,
  byte-identical in files/out/ and in the staging package).
- out/rolling-shutter-episode-portrait-native-with-intro-outro.mp4 —
  8 subtitle tracks, md5 cf849a4b9988717ea8aa85902f2a89aa.
- Segments (plain cuts): 18.90 / 83.86 / 6.48 s; plain total 109.24 s.
- Cards: nominal hue 157.0° (Cameras position 6, v2); measured on the
  final: intro 186.4° / outro 186.4° (matched; +29.4° sting offset).
- Narration: 262 words (44 new / 204 inherited / 14 new).
  Chapters in chapters.md.
- Staging package: publishing/staging/cameras-section/
  ep57-rolling-shutter/ (master, 16 SRTs, thumbnail, description with
  Ep56 ← / Ep58 → chains).

## CINEMATIC REDO — Dec 28, 2026 (owner redirect, visuals only)
The Dec 28 build's software-rendered 3D street was rejected by the
owner ("Can't you just use the cinematic?"). Rebuilt the Ep1 way.
Changed file: `make_clips.py` only (pre-redo copy in
files/hidden_files/cinematic-redo-backup-2026-12-28/). Narration
(incl. the byte-identical inherited Beat 2 take), timings, subtitle
text/timings, cards and hues unchanged.
- Opening (Beat 1) and Beat 2's rolling passage (were the Python 3D
  street): a photographic street plate — plate-road (a car
  approaching under streetlights on a wet night street, copied from
  episodes/fresnel-effect) — with the rolling-shutter skew COMPUTED
  from the readout timing and composited INTO the plate: band j is
  taken from the plate at that line's own capture time
  (tau + (y/H − 0.5)·T_READ, T_READ = 1.5 s) and shifted by the pan
  accumulated over the readout (72 px), so the plate itself warps
  line by line and reads as one photographic image, graded
  throughout. Beat 3 is the same plate taken all at once (global
  readout, no warp). The 180°-disc passage stays drawn, as before.
Rebuilt on the Mac (build.py chain, stale beat clips removed first,
ffmpeg-full first in PATH; inputs md5-verified both sides). Proof
frames: files/hidden_files/cinematic-redo-backup-2026-12-28/proof/.

## FINALS — cinematic redo (Dec 28, 2026, Mac, JOIN DONE)
- out/rolling-shutter-episode-landscape-with-intro-outro.mp4 —
  126.27 s (pre-redo 126.27 s — unchanged), 8 subtitle tracks,
  md5 86ac3860d172add3586ea0b7a5d3291a (Mac final, byte-identical in
  files/out/ and in the staging package).
- out/rolling-shutter-episode-portrait-native-with-intro-outro.mp4 —
  126.33 s, 8 subtitle tracks, md5 004bff527430fd523152c4e808c1348e.
- Cards untouched (card files predate the redo); measured on the new
  final: intro 187.6° / outro 187.8° (matched; pre-redo measure
  186.4° by the earlier sampling method).
- Staging package refreshed (master + thumbnail only):
  publishing/staging/cameras-section/ep57-rolling-shutter/ —
  description and packaged subtitles unchanged.
