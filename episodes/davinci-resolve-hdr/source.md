# Source anchors — What is HDR in DaVinci Resolve? (Ep163)

Authored Dec 30, 2026 in the appendix production wave. Every
load-bearing claim was audited BEFORE recording against the spine
in files/doc-review/appendix-production-prep-2026-12-30.md (Ep163
section), which records the DaVinci Resolve manual's HDR grading
chapter as read Dec 30, 2026. The episode is the HDR twin of
Ep162 (episodes/davinci-resolve-color's produced script and
source.md supply the shared architecture: Resolve Color
Management's input / timeline / output menus); nothing beyond
the audited spine is claimed.

## Audited spine (Resolve manual, HDR grading chapter)

- **Supported mastering formats:** Dolby Vision, HDR10 / ST.2084
  and HLG are the HDR mastering formats the manual supports.
  → beat 1's closing list ("Dolby Vision, H D R ten built on
  S T twenty eighty-four, and H L G").
- **RCM with an HDR processing mode:** Resolve Color Management's
  color processing can be set for HDR, with input / timeline /
  output color spaces exactly as in the SDR episode. → beat 1's
  "set the color processing for H D R, and the same three menus —
  input, timeline, output". The timeline space staying "the wide,
  roomy one" carries Ep162's audited DaVinci Wide Gamut material
  at summary level only — no new claim about it is made here.
- **The HDR palette:** the Color page has a dedicated HDR palette
  whose wheels are split into tonal zones (dark / shadow / light /
  highlight style bands), each zone's controls adjusting its own
  band. → beat 2 entire: the zone list is phrased descriptively
  ("the dark end of the picture, the shadows, the lighter tones,
  and the highlights at the top"), and "each zone's wheel adjusts
  only its own band" is the palette's documented construction.
  The contrast with ordinary wheels ("one wheel reaches across
  the whole tonal range") is the SDR wheels' behaviour as
  established in Ep162, stated as a comparison, not a new manual
  claim.
- **HDR scopes on a nit scale:** the HDR scopes read on a nit
  (absolute brightness) scale rather than a relative one.
  → beat 3's first two sentences; "waveform" names the scope
  form the demo draws, at the level the manual presents the HDR
  scopes.
- **Output ST.2084 peak settings and the hard clip:** the output
  ST.2084 settings are offered at 300 / 500 / 800 / 1000 / 2000 /
  3000 / 4000 nits, and the chosen setting imposes a hard clip at
  the chosen peak. → beat 3's peak list (spoken in words, in the
  manual's order) and "signal above it is cut off flat at the
  ceiling". "Choose the peak the mastering screen can actually
  reach" is advice derived from the clip behaviour, phrased as
  advice, not as a manual instruction.
- **One grade, derived masters and trims:** beat 4's structure —
  the HDR master, a Dolby Vision analysis and trim, and an SDR
  trim all derived from the one timeline grade — is the prep
  sheet's owner-settled beat design, resting on Ep162's audited
  payoff ("the grade itself is never baked to a screen... change
  the output... and Resolve re-renders every one of the
  colorist's decisions for the new screen") plus the manual's
  Dolby Vision analysis/trim workflow named at that level only.
  A trim is described as "a supervised adjustment of the same
  decisions... not a second grade" — the definition of a trim,
  no version, profile or tooling detail claimed.

## Deliberately not claimed (withheld per the prep sheet)

- **Dolby Vision licensing terms** — nothing about licensing,
  fees or entitlement appears anywhere in the episode.
- **Any specific "typical midtone nit" figure** — secondary
  sources only; the narration gives no midtone/reference-white
  nit value. The only nit figures spoken are the manual's seven
  output peak settings and the scope scale the demo labels
  (100 / 1000 / 4000, drawn from the same settings family).
- No Dolby Vision profile numbers, no HDR10+ (not in the spine),
  no claim about which monitors qualify as mastering displays,
  and no per-version Resolve feature claims.

## Narration provenance

Original narration for this episode (523 words across four
beats, counted before recording — see manifest.md), written to
the prep sheet's four beats in order. Spoken forms mirror the
fleet's HDR episodes: "S T twenty eighty-four" (the form in the
HDR and PQ episodes' scripts — "S T" plus the number in words),
"H D R ten", "H L G", "S D R"; panels.py carries the DISPLAY
forms (ST 2084 / HDR10 / HDR / SDR / HLG). American "color"
throughout. No episode is referred to by number in the
narration; the Ep164 handoff names Blender and its free-tool
framing only.
