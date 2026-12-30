# Portrait clipping review — all built episodes (Dec 10, 2026)

Owner request (main chat, Dec 10, 2026): "Can you review all portrait episodes."

Working safe zone (LinkedIn fullscreen numbers; Facebook confirmed by the owner to clip
the same way): on a tall phone (20:9) the fullscreen player cover-fits 9:16, so only the
centre ~80% of the width survives — x in [72, 648] of the 720-wide frame (~10% cut per
side) — and player UI overlays roughly the top 11% (y < 141) and bottom 13% (y > 1114)
of the 1280-tall frame.

Method: for each portrait final, 21 frames sampled evenly plus targeted worst-margin
frames; ink bounds measured programmatically, then the worst frames were read visually
with the safe zone overlaid (sheets in `portrait-review-sheets/`). Full-bleed photographic
content (sting, B-roll) is expected to crop and is NOT counted as a defect. Where no
final exists on the VM, the episode's portrait CLIPS were sampled instead (diagrams and
banners; captions/cards not covered). A second pass the same evening found
portrait-native bodies or publish copies on the VM for Ep6, Ep7, Ep16, Ep17, Ep18 and
Ep19, so those were fully sampled after all. Ep22 and Ep23 were sampled last, from
their Mac finals (Dec 8 builds) once the Mac came back up — **all 23 episodes are now
covered**. The Ep1 caption-position spot-check was also closed against the current
Mac cut: caption ink bottoms out at y ≈ 948, exactly the MarginV-330 standard — the
low captions in the older VM cut are not present in the current cut.

## Headline findings

1. **No sampled episode is fully clean.** Every portrait layout family puts text or
   labels inside the side crop zones somewhere: the native page layouts use insets of
   ~19–53 px (the crop line is 72 px), and the blurred-pad episodes (Ep8, Ep9, Ep20)
   inherit the landscape frame's full width.
2. **The persistent subsection banner sits at y ≈ 24–140 on every episode** — inside
   the top UI band. In practice (owner's Ep3 screenshot) it stays visible but tight
   under the player chrome.
3. **Burned captions are safe in current builds** (MarginV 330 → bottom edge y = 950,
   above the 1114 line). The exceptions are diagram-internal bottom lines (Ep12, Ep14,
   Ep15) that sit in the bottom band, and the older Ep1 VM cut (see below).
4. **The padded master (78% scale, 120 px top offset) fixes all of it uniformly** —
   sides, banner, and bottom lines — without re-authoring any episode. Whether to
   repost already-live items is the owner's call; nothing was changed or reposted.

## Per-episode results

Posted status key: FB = Facebook Reel live · LI = LinkedIn portrait post live ·
YT = YouTube only so far · ST = staged Unlisted.

- **Ep1 Intro — LOW.** Sampled: VM final, Nov 28 (older cut). Sting/B-roll are
  photographic (crop harmless); intro card safe; one inset card ("Land one fix → break
  three other cases") ends right at the right crop line. The older cut's low captions
  were a false alarm for the current cut: the Mac's current final (206.13 s) was
  spot-checked Dec 10 evening — caption ink bottoms at y ≈ 948, on standard.
  Posted: FB · LI is landscape (unaffected).
- **Ep2 Color Model — AT RISK.** Sampled: VM final, Nov 26 (older cut, same layout).
  The color-depth diagram spans beyond both lines: counter panels, "1 bit — 2 values"
  chips and the left binary digits are cut; the beat header spans nearly full width.
  Posted: FB · LI.
- **Ep3 HSV — AT RISK (known defect).** Sampled: current Dec 7 cut. "People say:"
  starts mid-word; "RGB CUBE" loses its R; "HSV CYLINDER / Same colors — human words"
  runs off the right; saturation-plane labels and "100%" at the edges. Posted: FB · LI
  (padded repost already built, awaiting the owner's decision).
- **Ep4 LMS/Pantones/LUV/XYZ — AT RISK.** Sampled: current Dec 8 cut. Intro card title
  line 2 "LMS, Pantones, LUV, XYZ" overflows both lines (the Z is cut). Eye diagram:
  "Cornea" label in the crop zone. LMS curves: axis, "512 nm" and the L/M/S bars start
  cut at the left. XYZ beat: text block's first letters sit on the crop line. Posted:
  FB. LinkedIn post prepped, not yet posted.
- **Ep5 Color Space — AT RISK.** Sampled: restructured cut. Page text inset is ~19 px:
  left-aligned lines lose their first character(s) under crop ("Or physical: a book of
  printed swatches" loses "Or"; "MODEL:" / "SPACE:" graze), the header block sits at
  the edge, and long value lines end on the right line. The swatch row is graphics
  only. Posted: FB (the kept Reel). Republish still pending.
- **Ep6 Dynamic Range — AT RISK.** Sampled: the full portrait final (publish copy,
  Nov 30 — it predates the Dec title-convention change, so its intro card still reads
  "Dynamic Range, Transfer Function and Tone Mapping", whose lines overflow both crop
  lines; the current card reads "What is Dynamic Range?" and is shorter). Beats: the
  stops ruler spans line to line ("14+" on the right line); the bit-depth beat's
  "BIT DEPTH: 5 bits" header and "32 levels" start cut at the left, the gradient
  ramps span beyond both lines, and the closing line "Gamma spends bits where eyes
  notice" sits in the bottom UI band. From the clips pass: "γ = 2.34" and "BT.1886"
  lose their first character; "Vin" is cut at the right of the gamma plot. Posted: FB.
- **Ep7 SDR — MODERATE.** Sampled: the full portrait final (publish copy, Dec 2).
  The gamma beat is the casualty: the "BT.1886 — the display reference" chip is cut
  at the right edge and the gamma graph's labels sit on both crop lines. The SDR
  definition and sRGB beats sit mostly inside the band (the "100 ÷ 0.1 ≈ 1,000" line
  ends on the right line). Intro card clean. Posted: FB.
- **Ep8 sRGB Texture — AT RISK (confirmed by the owner's own screenshot today).**
  Sampled: current cut (fetched today). The persistent header "When Do You Use an
  sRGB Texture?" overflows both crop lines; the pipeline diagram (sRGB TEXTURE →
  LINEAR SPACE → sRGB FRAMEBUFFER) is cut at both sides; the sampling diagram's right
  column grazes. Posted: FB (today). LinkedIn post and YouTube Short still pending.
- **Ep9 LUT — AT RISK (headers).** Sampled: VM final. Long persistent headers overflow
  both lines ("Compute it once, look it up forever"); the diagrams themselves sit
  mostly inside the band. Posted: YT. Feed launch Wed Dec 16.
- **Ep10 BT Standards — AT RISK.** Sampled: VM final. Intro card title line
  "Recommendations BT" overflows both lines; the ITU-R document graphic loses its
  "I"; the timeline beat's right-side chips (Primaries + white point, Resolution,
  Frame rate, Scanning, Bit depth, Transfer + matrix) are cut. Posted: YT. Feed
  launch Dec 23.
- **Ep11 Y′CbCr — MODERATE.** Sampled: VM final. One beat (Television roots): the
  "color set" label is cut at the left, the brightness/color signal strips span
  beyond both lines, "brightness — one signal" grazes. Everything else is centred and
  clean. Posted: YT. Feed launch Dec 30.
- **Ep12 Y′CbCr Matrix — AT RISK.** Sampled: VM final. Beat 1's channel strip labels
  are cut on both sides ("Y — luma", "Cr — red difference"); the range bars' axis
  values (0 / 16 / 235 / 255) sit in the crop zones, so the bar endpoints crop away;
  the bottom warning line sits in the bottom UI band. Posted: YT. Feed launch Jan 6.
- **Ep13 Y′CbCr Texture — MODERATE.** Sampled: VM final. The gather/pipeline beat's
  side boxes graze/cut ("VIDEO DECODER" left edge, "SHADER" right edge); the long
  header "The catch: immutable samplers" ends on the right line. Posted: YT. Feed
  launch Jan 13.
- **Ep14 DCI-P3 — AT RISK.** Sampled: VM final. "R (0.68, 0.32)" runs past the right
  line; the magnifier's "DCI" label is cut; the bottom spec text block's first letters
  sit in the crop zone; lower text blocks sit in the bottom UI band. Posted: YT. Feed
  launch Jan 20.
- **Ep15 HDR — AT RISK.** Sampled: VM final (older 238 s cut; current Mac cut is
  250 s, same layout family). "Brightness range (log)" is cut at the left on the
  summary page; the PQ beat's axis caption, "Power curve" label and "→ 10,000 nits"
  sit in the crop zones; a bottom line sits in the UI band. Posted: YT. Feed launch
  Jan 27.
- **Ep16 PQ — MODERATE.** Sampled: the portrait-native body (Dec 8 build; no
  intro/outro). The PQ panel's axis endpoints graze/cut ("Code Value" label on the
  left line, axis "0" and "1" in the crop zones); the main curve diagrams sit well
  inside the band. Posted: YT. Feed launch Feb 3.
- **Ep17 HLOG — AT RISK.** Sampled: the portrait-native body (Dec 8 build). Beat 1's
  expanded broadcast diagram cuts its left label stack ("live", "One signal",
  "No grading pass", "No metadata worth trusting"); the hybrid-curve beat's plot
  title starts cut at the left and its right-side info boxes ("HLG transfer
  function…", "An SDR display reads…") run past the right line. Posted: YT. Feed
  launch Feb 10.
- **Ep18 HDR10/HDR10+ — AT RISK.** Sampled: the portrait-native body (Dec 8 build),
  confirming the earlier clips pass. Beat 1's summary line "HDR10 = PQ + Rec. 2020 +
  10-bit + static metadata" overflows both lines; beat 2's value strip and "10,000"
  are cut at the right ("Mastering — 4,000" in the crop zone); beat 3's "One curve
  for the whole film" loses its O and "Planned around the explosion — 4,000" is cut;
  the metadata-curve beat's "Without the metadata — guessing" starts cut and its
  "4,000" axis value is cut at the right. Posted: YT. Feed launch Feb 17.
- **Ep19 Dolby Vision — LOW–MODERATE.** Sampled: the portrait-native body (Dec 8
  build). The diagrams sit mostly inset; the filmstrip rows and side callouts graze
  both crop lines but little text is actually cut in the sampled frames. Posted: YT.
  Feed launch Feb 24.
- **Ep20 Swapchain — AT RISK.** Sampled: Dec 6 VM cut (the Dec 9 menu fix kept the
  same panel geometry). Beat 1's APPLICATION and PRESENTATION ENGINE / DISPLAY boxes
  are cut at both sides; the menu panel — the episode's centrepiece — overflows both
  lines (enum names at the left, the gloss column at the right); the intro title's
  "colorspace?" grazes the right line. Posted: ST. Feed launch Mar 3.
- **Ep21 CICP — MODERATE.** Sampled: current Dec 9 cut. The one-line intro title
  "What is H.273 / CICP?" still overflows both lines slightly (W and ? in the crop
  zones); the numbers grid and the Three Numbers table graze both edges (text itself
  starts inside). Posted: ST. Feed launch Mar 10.
- **Ep22 RGBM — MODERATE.** Sampled: the Mac final (Dec 8 build). Beat 1's diagram
  title "HDR data — values well past one" starts cut at the left and the lightmap's
  "0.4" axis label and caption graze the left line; the Shared Multiplier hue sweep
  spans beyond both lines (graphic endpoints crop); the Filtering beat's content is
  mostly inset. Intro card clean. Posted: ST. Feed launch Mar 17.
- **Ep23 BC6H — AT RISK.** Sampled: the Mac final (Dec 8 build). Beat 1's diagram
  title "the same HDR texture, two very different prices" starts cut at the left,
  its two texture panels span wide (labels on both crop lines) and the VK_FORMAT
  lines graze the right; the Block beat's title starts cut ("sixteen" loses its s)
  and its right column (endpoints / partitions / lossy notes) runs past the right
  line. Intro card clean. Posted: ST. Feed launch Mar 24.

## What this means for the repost decision (owner's call)

- Already live in fullscreen feeds: Facebook Reels Ep1–Ep8 and LinkedIn Ep2–Ep3.
  Of those, Ep2, Ep3, Ep4, Ep5, Ep6, Ep8 are at risk (Ep1 low, Ep7 moderate). The
  padded master fixes each one; reposting costs the existing engagement on that post.
- Not yet in feeds: Ep9–Ep23. If the padded master becomes the standard for feed
  platforms, every upcoming feed launch (starting Ep9, Wed Dec 16) should use the
  padded copy — no repost cost at all.
- Ep22 (moderate) and Ep23 (at risk) were sampled from their Mac finals on
  Dec 10 evening once the Mac was back — the review now covers all 23 episodes,
  and both join the "padded from the start" list for their March feed launches.

Sheets: `portrait-review-sheets/epN.png` (red = side crop zones, orange = top/bottom
UI bands, sampled from each episode's worst-margin frames).

## Addendum — Facebook Reels measurement and Ep8 padded test (Dec 10, 2026, evening)

The owner flagged the same clipping on Facebook (screenshot of today's Ep8 Reel in
the Facebook app: the beat title cut at both edges, the pipeline boxes at the frame
edges). Measured from that screenshot using the beat header's orange underline as a
fiducial (92 px wide in the source frame, 171 px on screen, centred in both):

- In the Page view shown, the video is displayed at 1.859× — **~90% of the width
  survives** (source window ≈ x 36–684, ~5% cut per side). The title loses the left
  of its W and its "?", exactly as seen.
- The full-screen Reels feed worst case is the same cover-fit geometry as LinkedIn:
  81.8% visible on a 19.5:9 phone, 80% on 20:9. The design safe zone (x 72–648)
  therefore covers both platforms.
- Facebook overlays measured from the same screenshot: top icon bar at ~8–11% of
  height; right rail (like/comment/share/save) down the right edge from ~57% of
  height; the caption block (Page name + caption + AI label) overlays from ~79.5%
  of frame height — lower than LinkedIn's bottom band.

Test: a padded Ep8 copy was built with the LinkedIn recipe (78% scale, centred,
120 px top offset) — `~/workspace/ep8-fb-test/ep8-portrait-padded.mp4` (348.70 s,
audio copied). Frame verification under both the measured 90% Facebook window and
the 80% worst case (`portrait-review-sheets/ep8-fb-padded-verify.png`): the full
title, all three pipeline boxes and the sampling diagram (including the 188/128
values) are completely visible, and the burned captions sit well above the
Facebook caption block. **One recipe serves both platforms.** Residual caveat:
episodes with essential diagram text in the source's bottom ~15% (Ep12, Ep14,
Ep15) land at 79–86% height in the standard pad, where Facebook's caption block
overlays — a deeper-lift variant (75% scale, 30 px top offset) is available for
those feed launches if wanted.

Recommendation on the live Ep1–Ep8 Reels (owner's decision; nothing reposted):
repost **Ep8** (posted today, ~no engagement to lose, defect confirmed on his own
screenshot; padded copy built and verified) and **Ep3** (worst defect of the set;
pairs with the pending LinkedIn padded repost). Leave **Ep1** (low), **Ep7**
(moderate), **Ep2 / Ep4 / Ep6** (real defects but weeks of history — consistent
with the earlier "leave LinkedIn Ep2" call) and **Ep5** (decide with its pending
YouTube republish, which already touches that Reel's caption). Ep9 onward: padded
copies from the start on both platforms, at no cost.
