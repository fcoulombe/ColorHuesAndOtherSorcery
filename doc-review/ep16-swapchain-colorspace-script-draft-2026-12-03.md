# Episode 16 — What is VK_EXT_swapchain_colorspace? — SCRIPT DRAFT (Dec 3, 2026)

DRAFT for the owner's approval. Not yet produced: no episode folder, no
narration recorded, no clips built. Written Dec 3, 2026 to the owner's
direction of the same day:

- NEW episode, placed immediately AFTER the HDR episode (Episode
  15, "What is HDR?"), so this is Episode 16 in the 29-episode
  order settled Dec 4, 2026. (Folder renames and hue shifts rode the
  single rename pass; this draft awaits the owner's approval before
  production.)
- The subject is the Vulkan extension VK_EXT_swapchain_colorspace, and
  the core idea is the owner's framing: the swapchain color space is
  SIGNALING, not conversion. A VkColorSpaceKHR value, paired with a
  surface format in VkSurfaceFormatKHR, declares what the pixels in
  the swapchain images MEAN. Nothing converts anything for you — the
  application must render and encode into that declared meaning, and
  the compositor/display interprets the images accordingly. It is the
  display-side mirror of the texture story: sRGB textures declare how
  to decode; the swapchain color space declares how the output will
  be read.

Continuity: Episode 14 (What is HDR?) already taught PQ and HLG as
transfer functions, the BT.2020 gamut and tone mapping into an HDR
encoding; Episodes 7–8 taught sRGB and the sRGB texture/framebuffer
views. This episode leans on all of that and re-teaches none of it;
beat 1 carries the pointers. Mastering-display metadata
(VK_EXT_hdr_metadata) gets exactly one sentence in beat 4 — it is a
companion, not part of this extension.

Spoken-text rules applied: plain speakable narration, series tone.
Acronyms are written the way the narrator says them ("P Q", "H L G",
"s R G B", per Episodes 8 and 14). Raw enum spellings
(VK_COLOR_SPACE_...) are NOT read aloud — narration names the concepts
in plain words, and the enum spellings are carried by the on-screen
text listed in the visual notes. Narration as drafted: 711 words by
whitespace count (~700 spoken words — the count includes standalone
em-dashes), ≈4:45–4:50 at the series' measured pace — slightly over
the ~4–4.5 minute target, in the same territory as Episode Eleven's
accepted overage; the full value tour was kept rather than cut.
Beat headers below are
planning aids for this draft only — they never reach the screen; the
on-screen subsection titles come from the manuscript.

## Beat 1 — A label, not a conversion (clip: beat1.mp4)
"Last episode took H D R apart — P Q, H L G, the twenty twenty gamut — and left one question hanging. Your pipeline now finishes with pixels encoded for H D R — how does the display know that is what they are? Pixels are just numbers. Nothing in an eight bit value says s R G B, P Q, or linear light. The meaning has to travel with the image — in Vulkan, as a declaration. Creating a swapchain, you choose a surface format: a pixel format, and beside it, a color space. The format says how the bits are stored. The color space says what the values mean: which primaries, which white point, which transfer function the presentation engine assumes. And notice what it does not do: it converts nothing. The encoding is the application's job, in its shaders. The declaration just tells the other side how to read what you wrote. It mirrors the texture story: an s R G B texture declares how incoming values get decoded; this declares how outgoing values will be read."

Visual: a finished swapchain image travels from an "application" block toward a "presentation engine / display" block, with a declaration tag clipped to it. The tag has two halves that light up as named: "format — how the bits are stored" and "color space — what the values mean", the second half unfolding into three fields: primaries, white point, transfer function. A conversion gear drawn between application and display is shown greyed out and crossed through — the image passes along the path untouched while the display block reads the tag and adjusts its own interpretation dials. A small callback inset shows the Ep8 sRGB texture tag on the input side of a pipeline, mirrored by this tag on the output side. On-screen text: VkSurfaceFormatKHR { format, colorSpace }, VK_EXT_swapchain_colorspace. On-screen title: "A label, not a conversion".

## Beat 2 — The menu of meanings (clip: beat2.mp4)
"Start with the default. Base Vulkan knows exactly one color space: s R G B nonlinear, the s R G B of the whole series. The extension opens the menu. Display P three comes in two forms: nonlinear, with its own transfer curve, and linear, the same wide primaries bare. Extended s R G B is the interesting one. Its linear form is sc R G B: s R G B primaries, floating point, no curve, values below zero and above one — a linear wide range working space. Its nonlinear form keeps the sc R G B encoding over the same range. B T seven oh nine comes as a pair, linear and nonlinear. B T twenty twenty is linear only: the full wide gamut from the last episode, no transfer curve — a working space, not a delivery encoding. Adobe R G B gets its own linear and nonlinear pair. And at the end of the menu, pass through: values used exactly as is. No primaries, no curve, no interpretation promised — that one is between you and the display, and the presentation engine keeps its hands off."

Visual: a menu board of declaration tags that can be clipped onto the same swapchain image; the groups slide in as the narration tours them, each tag printed with its real enum spelling (VK_COLOR_SPACE_SRGB_NONLINEAR_KHR marked "base Vulkan — the default"; VK_COLOR_SPACE_DISPLAY_P3_NONLINEAR_EXT / …_DISPLAY_P3_LINEAR_EXT; VK_COLOR_SPACE_EXTENDED_SRGB_LINEAR_EXT / …_EXTENDED_SRGB_NONLINEAR_EXT; VK_COLOR_SPACE_BT709_LINEAR_EXT / …_BT709_NONLINEAR_EXT; VK_COLOR_SPACE_BT2020_LINEAR_EXT; VK_COLOR_SPACE_ADOBERGB_LINEAR_EXT / …_ADOBERGB_NONLINEAR_EXT; VK_COLOR_SPACE_PASS_THROUGH_EXT). When the extended sRGB linear tag is named, a value axis beside it stretches past both ends, below 0 and above 1, with the format switching to a floating-point one. The pass-through tag is printed blank. On-screen title: "The menu of meanings".

## Beat 3 — The HDR signals (clip: beat3.mp4)
"Two values exist purely to signal H D R — the two encodings from the last episode, wearing name tags. H D R ten, S T twenty eighty four means: twenty twenty primaries, D sixty five white point, and the P Q transfer function. H D R ten, H L G swaps in the hybrid log gamma curve, for the same primaries and white point. Now the part that matters. Choosing one of these does not make anything H D R. It makes a promise. Everything upstream of the swapchain has to keep it: render in linear, tone map into the P Q or the H L G encoding, scale to the brightness that encoding expects. The declaration is the last step of an H D R pipeline, not a switch that creates one. Get the upstream half wrong — declare P Q over pixels that were never encoded as P Q — and the display will faithfully decode the wrong picture, exactly as instructed."

Visual: one finished frame; two tags are clipped onto it in turn — VK_COLOR_SPACE_HDR10_ST2084_EXT, then VK_COLOR_SPACE_HDR10_HLG_EXT — and each time the display block's decoded picture re-renders to match (PQ: absolute brightness scale; HLG: the scene-referred curve). The tag fields light up as named: BT.2020 primaries / D65 / ST2084 PQ, then BT.2020 / D65 / HLG. Then the camera pulls back to the whole upstream pipeline — linear render, tone map, encode — lighting up step by step, with the declaration tag stamped on LAST. Failure case to close: the tag says PQ while the upstream steps stay dark, and the display decodes a washed-out, wrong picture, stamped "exactly as instructed". On-screen title: "The HDR signals".

## Beat 4 — The negotiation (clip: beat4.mp4)
"And you do not get to simply choose. Before any swapchain exists, you ask the surface what it supports: a list of pairs, format plus color space. Your pick has to be on it. The same format can appear several times — the same eight bit format, once as s R G B, once as Display P three — because the format is only storage. The pair is the contract. What the list contains depends on the whole display path: the G P U, the driver, the compositor, the cable, the panel. A laptop screen may offer nothing past s R G B; plug in an H D R television and the P Q pair appears. So wide gamut and H D R output are a negotiation with the display path, not a setting you flip. One companion rides separately: the mastering display metadata — peak brightness, mastering gamut — travels in its own extension, not in the color space value. The color space says what the pixels mean. Everything else is up to you."

Visual: the application block sends a query (on-screen text: vkGetPhysicalDeviceSurfaceFormatsKHR) and a list of (format, colorSpace) pairs scrolls back; rows the application reaches for that are not on the list grey out. The same VK_FORMAT_B8G8R8A8_UNORM row repeats down the list, paired with different color spaces, the format column staying identical while the meaning column changes. Below, the display path is drawn as a chain — GPU, driver, compositor, cable, panel — and swapping the panel for an HDR television makes the HDR10 rows appear in the list. The metadata is drawn as a small separate envelope travelling beside the image, labelled VK_EXT_hdr_metadata, never merging with the tag. On-screen title: "The negotiation".

---

Draft facts, for the record: VK_EXT_swapchain_colorspace is instance
extension #105 (ratified, revision 5). It extends VkColorSpaceKHR,
whose only base value — from VK_KHR_surface — is
VK_COLOR_SPACE_SRGB_NONLINEAR_KHR. The extension's values are the
Display P3 pair, the extended sRGB pair, the DCI-P3 nonlinear value
(the DCI-P3 linear name is a legacy alias of Display P3 linear), the
BT.709 pair, BT.2020 linear, HDR10 ST2084, HDR10 HLG, the Adobe RGB
pair and pass-through; a Dolby Vision value also exists but is legacy
and is deliberately not in the narration. Per the spec, pixel format
is independent of color space (some spaces really want floating-point
components to be useful), the presentation engine interprets the
components as encoded with the declared transfer function, the alpha
channel is always read as linear, and for non-sRGB spaces the
implementation does not apply the encoding — the application applies
the transfer function itself, in its shaders (writing through an sRGB
pixel format is the one implicit-encode path). None of that
bookkeeping is in the spoken text except where it serves the story.
