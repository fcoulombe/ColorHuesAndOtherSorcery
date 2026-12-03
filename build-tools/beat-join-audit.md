# Beat-join audit — tail room at every beat join, all 17 episodes

Measured Nov 28, 2026 on the VM builds (landscape segments, `out/concat.txt` playback order;
portrait segments share the same audio timing). Method: ffmpeg `silencedetect`
(noise=-40 dB, min silence 0.1 s) for narration start/end per segment, plus an
`astats` RMS reading over the final 50 ms of any segment whose tail is < 0.35 s.
**Join air** = previous segment's tail (silence after its last narration) + next
segment's lead-in (silence before its first narration). A join is TIGHT below 0.35 s.
**Truncation** = narration energy still present in the final 50 ms (RMS well above
the ~-65 dB floor) with a measured tail of 0.00 s — the last word's decay is cut off.

Mechanism (series-wide): every episode's `build_umbrella.py` sets the segment
duration to exactly the fitted narration length (`dur(raw take) / ATEMPO`, cut with
`-t`). There is NO designed padding anywhere — the only tail room at any join is
whatever trailing silence the raw TTS take itself happens to contain.

## Tight joins (air < 0.35 s) — the fix list

| Episode | Join | Prev tail (s) | Next lead-in (s) | Air (s) | Final-50 ms RMS | Verdict |
|---|---|---|---|---|---|---|
| ep3-hsv | seg1 -> seg2 | 0.22 | 0.00 | **0.22** | -65.9 dB | Tight |
| ep3-hsv | seg3 -> seg4 | 0.26 | 0.00 | **0.26** | -68.3 dB | Tight |
| ep21-optics-lenses | seg2 -> seg3 | 0.00 | 0.00 | **0.00** | -74.4 dB | Zero air — next beat starts at 0.00 s |
| ep23-projectors | seg4 -> seg5 | 0.00 | 0.12 | **0.12** | -62.6 dB | Owner-reported (LCoS → Light sources); decay clipped |
| ep23-projectors | seg5 -> seg6 | 0.24 | 0.00 | **0.24** | -66.4 dB | Tight |
| ep7-sdr | seg3 -> seg4 | 0.00 | 0.11 | **0.11** | -47.1 dB | Owner-reported (sRGB → sRGB Transfer Function); decay clipped |
| ep10-ycbcr | seg2 -> seg3 | 0.00 | 0.12 | **0.12** | -35.8 dB | TRUNCATION — loudest cut in the series |
| ep10-ycbcr | seg4 -> seg5 | 0.23 | 0.11 | **0.34** | -68.3 dB | Tight |
| ep10-ycbcr | seg5 -> seg6 | 0.34 | 0.00 | **0.34** | -67.3 dB | Tight |
| ep12-dci-p3 | seg1 -> seg2 | 0.14 | 0.10 | **0.24** | -67.1 dB | Tight |
| ep12-dci-p3 | seg2 -> seg3 | 0.30 | 0.00 | **0.30** | -61.7 dB | Tight |
| ep25-paint | seg1 -> seg2 | 0.32 | 0.00 | **0.32** | -64.8 dB | Tight |
| ep25-paint | seg4 -> seg5 | 0.28 | 0.00 | **0.28** | -67.9 dB | Tight |

Total: 13 tight joins in 7 episodes (ep3, ep9, ep11, ep13, ep14, ep15, ep17).
The Ep11 beat 4→5 join was previously measured in the Ep4-audio chat as 0.10 s tail /
0.22 s air with a different threshold; under this audit's uniform method it reads
0.00 s tail / 0.12 s air. Same conclusion: effectively no breath at the join.

## Ep1 note

Ep1's VM segment folder holds only seg2r of its concat chain (the rest live on the
Mac), so its joins were derived from the production narration takes instead
(segment duration = fitted take length exactly, so take tails scaled by 1/ATEMPO
are the segment tails). All six Ep1 joins measure 0.39–0.65 s of air — none tight,
no fix.

## All joins, all episodes

### ep1-intro

Take-derived (see note above): seg1r→seg2r 0.64 · seg2r→seg3r 0.39 · seg3r→seg4r 0.65 · seg4r→seg5r 0.53 · seg5r→seg6r 0.50 · seg6r→seg7r 0.54. All ≥ 0.35 s.

### ep2-whats-a-color-model

| Join | Prev tail (s) | Next lead-in (s) | Air (s) |
|---|---|---|---|
| seg1r -> seg2r | 0.45 | 0.12 | 0.57 |
| seg2r -> seg3r | 0.40 | 0.14 | 0.55 |
| seg3r -> seg4r | 0.40 | 0.11 | 0.51 |
| seg4r -> seg5r | 0.42 | 0.12 | 0.54 |
| seg5r -> seg6r | 0.42 | 0.13 | 0.55 |
| (last segment seg6r tail — feeds the outro hold+crossfade) | 0.48 | — | — |

### ep3-hsv

| Join | Prev tail (s) | Next lead-in (s) | Air (s) |
|---|---|---|---|
| seg1 -> seg2 | 0.22 | 0.00 | 0.22 **TIGHT** |
| seg2 -> seg3 | 0.31 | 0.10 | 0.42 |
| seg3 -> seg4 | 0.26 | 0.00 | 0.26 **TIGHT** |
| seg4 -> seg5 | 0.31 | 0.11 | 0.42 |
| seg5 -> seg6 | 0.36 | 0.14 | 0.50 |
| (last segment seg6 tail — feeds the outro hold+crossfade) | 0.36 | — | — |

### ep4-lms-pantone-xyz

| Join | Prev tail (s) | Next lead-in (s) | Air (s) |
|---|---|---|---|
| seg1 -> seg2 | 0.47 | 0.14 | 0.61 |
| seg2 -> seg3 | 0.39 | 0.12 | 0.52 |
| seg3 -> seg4 | 0.44 | 0.15 | 0.59 |
| seg4 -> seg5 | 0.43 | 0.00 | 0.43 |
| seg5 -> seg6 | 0.38 | 0.14 | 0.51 |
| (last segment seg6 tail — feeds the outro hold+crossfade) | 0.44 | — | — |

### ep5-color-space

| Join | Prev tail (s) | Next lead-in (s) | Air (s) |
|---|---|---|---|
| seg1 -> seg2 | 0.44 | 0.13 | 0.57 |
| seg2 -> seg3 | 0.37 | 0.14 | 0.51 |
| seg3 -> seg4 | 0.42 | 0.10 | 0.52 |
| seg4 -> seg5 | 0.40 | 0.15 | 0.55 |
| seg5 -> seg6 | 0.41 | 0.13 | 0.53 |
| seg6 -> seg7 | 0.36 | 0.13 | 0.49 |
| (last segment seg7 tail — feeds the outro hold+crossfade) | 0.45 | — | — |

### ep6-dynamic-range

| Join | Prev tail (s) | Next lead-in (s) | Air (s) |
|---|---|---|---|
| seg1 -> seg2 | 0.33 | 0.14 | 0.47 |
| seg2 -> seg3 | 0.35 | 0.13 | 0.48 |
| seg3 -> seg4 | 0.34 | 0.12 | 0.46 |
| seg4 -> seg5 | 0.32 | 0.14 | 0.46 |
| seg5 -> seg6 | 0.40 | 0.00 | 0.40 |
| seg6 -> seg7 | 0.31 | 0.12 | 0.44 |
| (last segment seg7 tail — feeds the outro hold+crossfade) | 0.33 | — | — |

### ep20-light-perception

| Join | Prev tail (s) | Next lead-in (s) | Air (s) |
|---|---|---|---|
| seg1r -> seg2r | 0.44 | 0.13 | 0.57 |
| seg2r -> seg3r | 0.40 | 0.00 | 0.40 |
| seg3r -> seg4r | 0.45 | 0.10 | 0.55 |
| seg4r -> seg5r | 0.43 | 0.12 | 0.55 |
| seg5r -> seg6r | 0.44 | 0.14 | 0.58 |
| seg6r -> seg7r | 0.47 | 0.12 | 0.59 |
| (last segment seg7r tail — feeds the outro hold+crossfade) | 0.45 | — | — |

### ep9-bt-standards

| Join | Prev tail (s) | Next lead-in (s) | Air (s) |
|---|---|---|---|
| seg1 -> seg2 | 0.38 | 0.13 | 0.50 |
| seg2 -> seg3 | 0.34 | 0.12 | 0.45 |
| seg3 -> seg4 | 0.30 | 0.12 | 0.42 |
| seg4 -> seg5 | 0.37 | 0.13 | 0.50 |
| seg5 -> seg6 | 0.33 | 0.13 | 0.46 |
| (last segment seg6 tail — feeds the outro hold+crossfade) | 0.36 | — | — |

### ep21-optics-lenses

| Join | Prev tail (s) | Next lead-in (s) | Air (s) |
|---|---|---|---|
| seg1 -> seg2 | 0.45 | 0.00 | 0.45 |
| seg2 -> seg3 | 0.00 | 0.00 | 0.00 **TIGHT** |
| seg3 -> seg4 | 0.37 | 0.14 | 0.51 |
| seg4 -> seg5 | 0.37 | 0.13 | 0.50 |
| seg5 -> seg6 | 0.37 | 0.10 | 0.48 |
| seg6 -> seg7 | 0.35 | 0.00 | 0.35 |
| (last segment seg7 tail — feeds the outro hold+crossfade) | 0.15 | — | — |

### ep22-display-fundamentals

| Join | Prev tail (s) | Next lead-in (s) | Air (s) |
|---|---|---|---|
| seg1 -> seg2 | 0.33 | 0.13 | 0.46 |
| seg2 -> seg3 | 0.39 | 0.13 | 0.52 |
| seg3 -> seg4 | 0.41 | 0.12 | 0.54 |
| seg4 -> seg5 | 0.37 | 0.12 | 0.49 |
| (last segment seg5 tail — feeds the outro hold+crossfade) | 0.36 | — | — |

### ep23-projectors

| Join | Prev tail (s) | Next lead-in (s) | Air (s) |
|---|---|---|---|
| seg1 -> seg2 | 0.36 | 0.11 | 0.48 |
| seg2 -> seg3 | 0.43 | 0.00 | 0.43 |
| seg3 -> seg4 | 0.32 | 0.11 | 0.43 |
| seg4 -> seg5 | 0.00 | 0.12 | 0.12 **TIGHT** |
| seg5 -> seg6 | 0.24 | 0.00 | 0.24 **TIGHT** |
| (last segment seg6 tail — feeds the outro hold+crossfade) | 0.29 | — | — |

### ep24-screens

| Join | Prev tail (s) | Next lead-in (s) | Air (s) |
|---|---|---|---|
| seg1 -> seg2 | 0.37 | 0.13 | 0.50 |
| seg2 -> seg3 | 0.38 | 0.13 | 0.51 |
| seg3 -> seg4 | 0.34 | 0.10 | 0.45 |
| seg4 -> seg5 | 0.33 | 0.13 | 0.45 |
| seg5 -> seg6 | 0.41 | 0.12 | 0.54 |
| (last segment seg6 tail — feeds the outro hold+crossfade) | 0.21 | — | — |

### ep7-sdr

| Join | Prev tail (s) | Next lead-in (s) | Air (s) |
|---|---|---|---|
| seg1 -> seg2 | 0.31 | 0.12 | 0.43 |
| seg2 -> seg3 | 0.39 | 0.12 | 0.51 |
| seg3 -> seg4 | 0.00 | 0.11 | 0.11 **TIGHT** |
| (last segment seg4 tail — feeds the outro hold+crossfade) | 0.31 | — | — |

### ep10-ycbcr

| Join | Prev tail (s) | Next lead-in (s) | Air (s) |
|---|---|---|---|
| seg1 -> seg2 | 0.38 | 0.12 | 0.50 |
| seg2 -> seg3 | 0.00 | 0.12 | 0.12 **TIGHT** |
| seg3 -> seg4 | 0.28 | 0.12 | 0.40 |
| seg4 -> seg5 | 0.23 | 0.11 | 0.34 **TIGHT** |
| seg5 -> seg6 | 0.34 | 0.00 | 0.34 **TIGHT** |
| (last segment seg6 tail — feeds the outro hold+crossfade) | 0.31 | — | — |

### ep12-dci-p3

| Join | Prev tail (s) | Next lead-in (s) | Air (s) |
|---|---|---|---|
| seg1 -> seg2 | 0.14 | 0.10 | 0.24 **TIGHT** |
| seg2 -> seg3 | 0.30 | 0.00 | 0.30 **TIGHT** |
| seg3 -> seg4 | 0.35 | 0.13 | 0.48 |
| (last segment seg4 tail — feeds the outro hold+crossfade) | 0.39 | — | — |

### ep13-hdr

| Join | Prev tail (s) | Next lead-in (s) | Air (s) |
|---|---|---|---|
| seg1 -> seg2 | 0.39 | 0.10 | 0.50 |
| seg2 -> seg3 | 0.37 | 0.13 | 0.50 |
| seg3 -> seg4 | 0.29 | 0.14 | 0.43 |
| seg4 -> seg5 | 0.32 | 0.10 | 0.42 |
| seg5 -> seg6 | 0.28 | 0.12 | 0.40 |
| (last segment seg6 tail — feeds the outro hold+crossfade) | 0.39 | — | — |

### ep25-paint

| Join | Prev tail (s) | Next lead-in (s) | Air (s) |
|---|---|---|---|
| seg1 -> seg2 | 0.32 | 0.00 | 0.32 **TIGHT** |
| seg2 -> seg3 | 0.29 | 0.12 | 0.41 |
| seg3 -> seg4 | 0.36 | 0.14 | 0.49 |
| seg4 -> seg5 | 0.28 | 0.00 | 0.28 **TIGHT** |
| seg5 -> seg6 | 0.37 | 0.13 | 0.50 |
| (last segment seg6 tail — feeds the outro hold+crossfade) | 0.30 | — | — |

## Fix applied (Nov 28, 2026)

Each tight join's PREVIOUS beat gets a per-beat `TAIL_PAD` in its episode's
`build_umbrella.py`: segment duration = fitted narration + pad, with the pad sized
to bring that beat's tail to ≈ 0.70 s (pad = 0.70 − measured tail). The audio chain
gains `apad` so the added time is true silence in the stream; the visual fills via
the episode's existing loop/hold behaviour (`loop_fc` already extends the clip to
the segment duration). Narration audio is untouched — no re-record, no re-fit.
Joins already ≥ 0.35 s are unchanged. Details per episode in its manifest.md.
Verified on VM test builds through each episode's real build path (Nov 28, 2026) —
every fixed join re-measured after the fix:

| Episode | Join | Air before (s) | Air after (s) | Prev tail before → after (s) |
|---|---|---|---|---|
| ep7-sdr | seg3 → seg4 | 0.11 | 0.84 | 0.00 → 0.73 |
| ep23-projectors | seg4 → seg5 | 0.12 | 0.90 | 0.00 → 0.78 |
| ep23-projectors | seg5 → seg6 | 0.24 | 0.71 | 0.24 → 0.71 |
| ep3-hsv | seg1 → seg2 | 0.22 | 0.70 | 0.22 → 0.70 |
| ep3-hsv | seg3 → seg4 | 0.26 | 0.71 | 0.26 → 0.71 |
| ep21-optics-lenses | seg2 → seg3 | 0.00 | 0.79 | 0.00 → 0.79 |
| ep10-ycbcr | seg2 → seg3 | 0.12 | 0.79 | 0.00 → 0.67 |
| ep10-ycbcr | seg4 → seg5 | 0.34 | 0.80 | 0.23 → 0.70 |
| ep10-ycbcr | seg5 → seg6 | 0.34 | 0.70 | 0.34 → 0.70 |
| ep12-dci-p3 | seg1 → seg2 | 0.24 | 0.78 | 0.14 → 0.68 |
| ep12-dci-p3 | seg2 → seg3 | 0.30 | 0.70 | 0.30 → 0.70 |
| ep25-paint | seg1 → seg2 | 0.32 | 0.71 | 0.32 → 0.71 |
| ep25-paint | seg4 → seg5 | 0.28 | 0.70 | 0.28 → 0.70 |
| ep21-optics-lenses | seg6 → seg7 | 0.34 | 0.70 | 0.34 → 0.70 |

Unpadded segment durations were unchanged (±0.02 s encode rounding); total episode
durations shift only by the sum of their pads. Borderline note: ep9's beat 6 → 7 join
measured exactly 0.35 s in this audit (0.34 s on re-measurement — one frame of
detector jitter on unchanged takes); it was not below the 0.35 s fix threshold in the
audit of record and was left unchanged.

Follow-up (Nov 28, 2026): the owner called for padding this join too. Fixed with
`TAIL_PAD {6: 0.356}` in ep21-optics-lenses/build_umbrella.py (pad = 0.70 − 0.344,
the tail re-measured on the built segment; beat 7's lead-in is 0.00 s). Verified
on a full VM build through the episode's real build path: seg6 tail 0.34 → 0.70 s,
join air 0.34 → 0.70 s, and beat 7's first subtitle cue lands at 00:02:53,230 —
the exact new cumulative offset (sum of seg1–seg6). The join is included in the
verified table above. With this fix the audit is CLOSED — no open items remain:
every beat join in the series now carries ≥ 0.35 s of air, and all 14 padded
joins (the 13 tight joins plus this borderline one) sit at ~0.70–0.90 s.
