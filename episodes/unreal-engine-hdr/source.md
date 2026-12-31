# Source anchors — What is HDR in Unreal Engine? (Ep167)

Authored Dec 30, 2026 in the appendix production wave. Design and
spine per doc-review/appendix-production-prep-2026-12-30.md (Ep167):
Epic's High Dynamic Range Display Output documentation + the
Unreal Engine 4.15 release notes (carried from the produced
source, episodes/unreal-engine-color/source.md). Every
load-bearing claim was anchored BEFORE recording:

- **The console variables (the settings, named in words in the
  narration; literal names carried here and on screen).** Epic's
  High Dynamic Range Display Output documentation names the HDR
  output controls as console variables: `r.HDR.EnableHDROutput`
  (the HDR output switch of beat 2), `r.HDR.Display.OutputDevice`
  (the output device setting) and `r.HDR.Display.ColorGamut`
  (the color gamut setting). The narration names the settings in
  words — "the H D R output switch", "the output device setting",
  "the color gamut setting" — because the literal variable names
  do not survive being spoken letter by letter; the visuals in
  make_clips.py carry the literal names on the setting cards.
- **The clamp (beat 2).** The same documentation's Game User
  Settings behaviour: the requested HDR choice is clamped to the
  closest match the connected display supports. → beat 2's "They
  clamp it to the closest match the connected display actually
  supports" and the animated clamp in the beat 2 demo (requested
  2000 → display 1000 → setting lands on 1000 — the two nit
  figures are the 4.15 routes below, used as the demo's example
  values).
- **The 2017 promise and the two nit routes (beat 1).** Epic's
  Unreal Engine 4.15 release notes, via the produced source
  (episodes/unreal-engine-color/script.md beat 1, used verbatim
  in substance): in February 2017, 4.15 replaced the old tone
  mapper with a filmic tone mapper matching ACES, and the notes
  describe the frame's full path with routes prepared for HDR
  displays at 1000 and 2000 nits. → beat 1's "routes prepared …
  an H D R presentation at a thousand nits, and another at two
  thousand" and "the filmic curve rolled highlights off instead
  of clipping them" (the produced source's own payoff line).
  The scene staying linear and unclipped (beats 1 and 4) is the
  produced source's beat 2 rule: the renderer works in linear
  HDR, emissive surfaces far brighter than one, none of it
  clipped by the renderer, the same scene presentable on an SDR
  monitor or an HDR television without being re-authored.
- **The two encodings (beat 3).** The output-device design in
  Epic's HDR Output documentation offers the bright signal in
  two encodings: ST 2084 — the PQ transfer function with
  Rec. 2020 primaries (narration: "S T twenty eighty-four: the
  P Q curve, with B T twenty twenty primaries"; BT.2020 and
  Rec. 2020 are the same primaries, and panels.py's DISPLAY form
  renders the spoken form as Rec. 2020) — and scRGB, linear
  floating point. PQ's absoluteness (each code value stands for
  a fixed amount of light) is the series' own PQ episode anchor,
  stated at that level. scRGB is cited by topic, not number —
  "the sc R G B the series met at the swapchain" — per the prep
  sheet (the swapchain episode's format: sRGB primaries, floating
  point, no curve, values below zero and above one); beat 3
  claims only the past-one direction the HDR route uses.
- **One scene, every screen; UI at reference white (beat 4).**
  Stated at the level of the output-device design, per the prep
  sheet: the same unclipped scene is presented per screen (SDR
  presentation inside the standard range; HDR presentations open
  toward the peak the connected screen supports — the peak is
  the clamped setting of beat 2, not an invented figure), and
  the user interface rides at reference white while highlights
  go to the peak. NO specific nit value is claimed for the UI /
  reference white.
- **Withheld:** platform / exclusive-fullscreen implementation
  detail (forum-grade, not doc-grade — the prep sheet withholds
  it explicitly; the script makes no claim about which platforms
  or window modes the HDR output works in); per-value output
  device / gamut enumeration tables beyond the two encodings the
  prep spine names; any claim about how a specific game or
  console enables the settings by default.
