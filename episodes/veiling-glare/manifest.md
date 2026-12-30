# What is Veiling Glare? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Created Dec 28, 2026 by the owner-approved split of What is Contrast?
(doc-review/cameras-trim-proposals-2026-12-28.md). **Episode 63**
in the 172-episode order, Cameras section. Card hue: Cameras
position 12, hue scheme v2 nominal 262.1°.

## SOURCE / INHERITANCE note
Beat 2 ("The Lens Spends Contrast Before the Sensor Sees It") is the
parent's original Beat 3, inherited WHOLE: its recorded take
(audio-umbrella/beat2.mp3, md5 1e28526892fdb14c31236a7a370e5024 —
identical to the parent's pre-split beat3 take and to the backup at
files/hidden_files/cameras-trim-split-backup-2026-12-28/contrast/),
its subtitle text in all 8 tracks and its beat text are unchanged
(verified sentence-by-sentence against the pre-split package);
timings were re-derived in this folder (make_timings.py). Beat 1 is
new: 49 words re-grounding the ratio — a scene arrives carrying a
ratio, that ratio is the budget, and the lens stands in between —
after which Beat 2's first line lands on "budget". Recorded
Dec 28, 2026 (Rueful Umbrella, build-tools/umbrella_record.py).
Narration total 268 words (49 new + 219 inherited).

## VISUALS note
Genuine 3D per the Dec 26–27 bar: a multi-element 3D lens barrel
(projected geometry, Lambert shading) with the stray ray's
double-bounce path COMPUTED from the element layout; the bounced
fraction accumulates on the sensor inset as a visible wash, the
shadow floor rises, and the ratio at the sensor is MEASURED from
the inset's linear buffer — 1000:1 collapsing to 92:1 (under
100:1), replacing the old asserted arithmetic panel as the opening
proof. Beat 2's glare passage re-renders from the same simulation;
its arithmetic panel (1000 → 1010, 1 → 11, 1010:11) moves with the
beat and is re-rendered, not orphaned. Text follows
doc-review/text-fix-patterns-2026-12-27.md (header-pill gating,
caption end-gates, one owner per bottom baseline).

## FINALS (Dec 28, 2026, Mac build, JOIN DONE)
- out/veiling-glare-episode-landscape-with-intro-outro.mp4 —
  125.77 s, 8 subtitle tracks, md5 503e27374793351a0db19da347953ff0
  (Mac final, byte-identical in files/out/ and in the staging
  package publishing/staging/cameras-section/ep63-veiling-glare/).
- out/veiling-glare-episode-portrait-native-with-intro-outro.mp4 —
  8 subtitle tracks, md5 8ce685d351936514868dafe03bb3fda9.
- Cards: nominal hue 262.1° (Cameras position 12, v2); measured on
  the final: intro 286.6° / outro 286.6° (matched).
- Narration: 268 words (49 new / 219 inherited).
  Chapters in chapters.md.

## CINEMATIC VISUAL REDO — Dec 28, 2026 (owner redirect, 10:47 EST)

The genuine-3D lens barrel was rejected the same day ("Can't you
just use the cinematic?") and replaced the Ep1 way — visuals only;
narration, the inherited beat's take (byte-identical), timings,
subtitle text, cards and hues are unchanged (card/timings/SRT
md5s verified). Opening (Beat 1) and Beat 2's glare passage now
composite the stray-light story into a photographic lens-barrel
plate (clips/plate-lens.mp4 — the Interference episode's barrel
plate, copied in; the plate is a slow push-in, so the composite
stays in its stable first moment, src 1.2–1.75 s): honest rays and
the double-bounce stray path drawn as photographic glow over the
glass (entry high → rear-element bounce → front-element rear
bounce → out toward the sensor, flares at the bounce points), the
accumulating wash as a graded floor-lift + bloom feathered inside
the glass, and a sensor inset showing the Contrast episode's
street plate (clips/plate-sunshade.mp4, copied in) with the veil
added in linear light — its ratio MEASURED from the inset's own
normalised buffer each frame: 1000:1 → 92:1 (under 100:1), the
beat's own 1%-veil arithmetic. Beat 2's arithmetic panel is
unchanged (diagrammatic, moved with the beat as before). ALSO
FIXED in this pass: build_umbrella.py's HEADERS list was a copy of
the parent episode's pre-split list, so Beat 1's pill read "The
Ratio Itself" and Beat 2's "The World's Contrast…"; the list is
now this episode's two real titles (panels.py TITLES) and the
pills read "The Lens Stands in Between" / "The Lens Spends
Contrast Before the Sensor Sees It" (frame-verified). Rebuilt on
the Mac (make_clips.py → build_umbrella.py → join_umbrella.py;
make_subtitles.py not re-run — SRTs untouched). Pre-redo sources
and finals backed up at
files/hidden_files/cinematic-redo-backup-2026-12-28/ (proof
frames in its proof/ folder).

## FINALS (cinematic redo, Dec 28, 2026, Mac build, JOIN DONE)
- out/veiling-glare-episode-landscape-with-intro-outro.mp4 —
  125.77 s, 8 subtitle tracks, md5 db19737e4e2c4449565905659c3d0319
  (byte-identical in files/out/ and in the staging package
  publishing/staging/cameras-section/ep63-veiling-glare/, whose
  thumbnail.png was regenerated from the new master at 7 s —
  the intro card frame, unchanged as the card is unchanged).
- out/veiling-glare-episode-portrait-native-with-intro-outro.mp4 —
  125.80 s, 8 subtitle tracks, md5 1c9762f230e383fd6839d56ed10b1f76.
- Cards: unchanged — nominal 262.1°, measured 286.6° / 286.6°.
