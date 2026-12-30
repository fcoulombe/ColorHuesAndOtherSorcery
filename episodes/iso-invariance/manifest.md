# What is ISO Invariance? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Created Dec 28, 2026 as the split-off of What is ISO? (Episode 60),
per files/doc-review/cameras-trim-proposals-2026-12-28.md (Ep58
plan, owner-approved). Episode 61 of the series (Cameras section,
position 10; card hue v2 nominal 347.1, measured intro/outro
15.5°/15.5°).

## STRUCTURE (281 words, 2 beats)
- Beat 1 — The Facts the Claim Stands On (NEW, 55 words, recorded
  Dec 28, 2026, Rueful Umbrella): re-grounds the two facts the arc
  stands on — a sensor's sensitivity never changes; the dial is
  gain applied after the photons are counted; the noise belongs
  to the light. Beat 2's first line ("Follow that logic and a
  strange claim falls out") lands on this opening's logic.
- Beat 2 — Invariance, Second Natives, and the Honest Relabel
  (226 words): the parent's former Beat 4, inherited WHOLE — the
  recorded take moved byte-identical (md5
  4fcc9fdc01f2d72ec7ed83fae36006e1, NOT re-recorded), subtitle
  text unchanged, the invariance hedges exactly as recorded
  ("mostly true", "past some setting", "a property of a sensor's
  readout design, not a law of nature", "a measurement, not a
  promise"). Timings re-derived in this folder (ASR speech_end
  94.565 s — identical to the parent's original Beat 4 measure).
  Its close (the film-rating line, S8) stands as recorded.
- Translations: Beat 1 translated fresh in all seven languages;
  Beat 2 carries the parent's Beat 4 translation lists verbatim
  (pt-PT via the fleet's pt-BR derivation, as in the parent).

## VISUALS
- Beat 1: NEW genuine-3D opening built on the parent's
  night-street scene (photon3d.NightStreet, shared with
  episodes/iso): the same scene accumulates photons, then
  resolves into the two-gain comparison — identical accumulated
  counts at gain ×1 brightened ×8 in post vs gain ×8 at capture,
  shadows pulled up side by side at matched viewing exposure;
  the shadow difference is MEASURED off the renders and printed
  under the panels (~0.8% at panel time — the invariance claim
  performed, downstream read noise the only differing term).
- Beat 2: the parent's Beat 4 invariance / dual-native panels,
  chips and band lines inherited, re-timed to this episode's
  anchors. No visual is orphaned.
- Text patterns per doc-review/text-fix-patterns-2026-12-27.md
  (hdr_gate headlines, end-gated band lines, shrink-to-fit chips).

## FINALS (Mac-built, md5-verified to this folder's out/)
- iso-invariance-episode-landscape-with-intro-outro.mp4 —
  136.4 s, 8 subtitle tracks.
- iso-invariance-episode-portrait-native-with-intro-outro.mp4 —
  8 subtitle tracks.
- Staging package: publishing/staging/cameras-section/
  ep61-iso-invariance/ (16 SRTs, thumbnail, description with
  chains to Ep60 / Ep62 staged URLs).


## Visual redirect (Dec 28, 2026, owner: "use the cinematic")

The bare-Python 3D split first built for this episode was
DISCARDED on the owner's redirect. Final opening = the same
photographic night plate as the parent's Ep60 opening
(plate-night.mp4, own copy in clips/): the Poisson accumulation
composited into the plate (photonplate.py), then the same
centre crop of the plate at two gains side by side — ISO 800
brightened in post vs ISO 6400 gain at capture, matched
exposure, shadow difference measured off the composited
panels. Beat 2 keeps the inherited panels whole. Final master
md5 12ead5fd05db6fd5dbd1a662aba3561c, 136.4 s, 8 subtitle tracks,
hues 15.5/15.5. Package:
publishing/staging/cameras-section/ep61-iso-invariance/
(refreshed with the cinematic master).
