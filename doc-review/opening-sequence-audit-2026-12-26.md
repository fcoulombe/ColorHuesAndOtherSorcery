# Opening-Sequence Audit — Produced but Unpublished Episodes

**Date:** Dec 26, 2026 · **Instruction:** owner, Color chat, Dec 26, 2026 ("audit every episode that we haven't published")
**Standard (owner's Dec 25, 2026 ruling, from the Screen-Door verdict):** every episode opens with an impressive animation sequence that *acts out* its concept, in the cinematic Ep1 register (dark, photographic, concept-true footage/render with programmatic overlays). A flat diagram, a static title-ish shot, or a plain mechanism demo does not meet the bar on its own.

**Scope:** Ep1–21 are published on YouTube and are excluded. Everything else with produced visuals was audited: **57 episodes**.

**Method:**
- Episodes with a joined landscape final on the VM (33): frames extracted from the final at 12 s, 15.5 s, 19 s, 23 s — beat 1 begins at 0:10, after the intro card, so these land ~2/5/9/13 s into beat 1.
- Episodes whose final exists only on the Mac (canonical masters) or is not yet joined, but whose beat clips are rendered (24): frames extracted from `clips/beat1.mp4` at 2/5/9/13 s. The beat-1 clip is the opening segment of the final, so the judgement carries over; these rows are marked †.
- Ambiguous cases were settled by reading beat 1's generator code in `make_clips.py` (alpha, porter-duff, linear-vs-gamma-blending, interference, diffraction, polarization, scattering, rainbow, gaussian-blur).
- No episode, narration, or code was changed. The dashboard does not track openings, so no dashboard records were updated.

**Classes:** **MEETS** — a designed animation sequence acts out the concept in the cinematic register. **PARTIAL** — animated and on-concept but flat/programmatic, *or* cinematic footage that does not act out the concept. **NONE** — static opening, straight diagram/talking visual, or the concept only arrives later.

## Results at a glance

| Class | Count |
|---|---|
| MEETS | 7 |
| PARTIAL | 33 |
| NONE | 17 |
| **Audited** | **57** |

Only 7 of 57 unpublished produced episodes open to the standard. The pattern splits by era: the Dec 2026 cinematic-plate episodes (Alpha rework, codec episodes, camera episodes) open on photographic plates, but the plate usually just plays — the concept is performed in only a handful. The diagram-era episodes (Light and Perception wave topics, the Anti-Aliasing/Convolution clip sets, the software tool episodes) open on static or near-static diagrams.

## Full table

| Ep | Title | Class | What the opening shows |
|---|---|---|---|
| 22 | What is Alpha? | **MEETS** | Two photographic plates (grading suite, glass panes) cross-blended by a narration-driven alpha ramp, then a real RGBA window composites over — the mix proportion itself is the animation. |
| 23 | What is Painter's Algorithm? | PARTIAL | A photographic mountain landscape, then a flat diagram builds the painting layer by layer (sky → meadow → trees). Cinematic photo doesn't act; the acting-out is a flat diagram. |
| 24 | What is Porter-Duff? | PARTIAL | Cinematic plate of coloured glass panes slowly ping-pongs behind the titles. No compositing operation is performed in the window; the four-regions diagram comes later in the beat. |
| 25 | What is Linear vs Gamma Blending? | PARTIAL | A blurred gradient plate plays, then crossfades to an empty composite backdrop ("the bottom layer"). The actual blend demo starts after the opening stretch (code-verified). |
| 26 | What is Premultiplied Alpha? | PARTIAL | An arithmetic demo animates over a small panes inset: "Green 0.70 × α 0.5 = 0.35", with a composites counter. On-concept but a flat programmatic mechanism demo. |
| 27 | What is Order-Independent Transparency? | PARTIAL | Translucent pinwheel panes rotate and stack over bokeh while the draw-order caption cycles. It performs the concept, but in flat translucent geometry, not the cinematic register. |
| 28 | What is Screen-Door Transparency? | PARTIAL | The Dec 25 fix: a discard-test sweep converts a blended pane into its dotted keep/discard census, then the census breathes. The real test, acted out — but flat shapes on a dark backdrop. |
| 29 | What is Additive Blending? | PARTIAL | A single candle flame burns against black (photographic). Nothing is added to it in the window — addition is not performed. |
| 30 | What is Light and Perception? | **NONE** | A block diagram of the visual system (Light → Cornea + Lens → Retina → Optic Nerve → Visual Cortex). The only motion is a highlight dot stepping between boxes. |
| 31 | What is Reflection? | PARTIAL | A dark lake-and-mountains reflection photograph with a slow push-in. Beautiful and on-topic, but nothing performs the bounce. |
| 32 | What is Refraction? | **MEETS** | A glass prism on a dark stage: the camera orbits as a white beam enters, bends, and disperses into a spectrum across the floor. |
| 33 | What is Diffraction? | PARTIAL | Three static ray arrows are held ~10 s, then flat wavefront lines advance on a slit barrier and begin to spread (code-verified). Flat diagram animation, late start. |
| 34 | What is Interference? | **NONE** | A static sine diagram (wave one + wave two = the sum) held unchanged across the window. Beat 1's only motion is a one-off phase slide near its end (code-verified). |
| 35 | What is Polarization? | PARTIAL | Electric-field tick vectors oscillate along a travel axis (code-verified `sin(i·1.1 + t·2.2)`). Animated and on-concept, but a flat line diagram. |
| 36 | What is Scattering? | PARTIAL | A beam line on black; photon packets travel along it and deflect off a centre particle as particles fade in (code-verified). A real simulation, but sparse and flat. |
| 37 | What is Absorption? | PARTIAL | A beam enters a "Matter" box; the captured photon becomes pulsing excitation rings while "Absorption: Light Removed / Kept as Heat" tallies fade in. Flat diagram animation. |
| 38 | What is a Rainbow? | PARTIAL | A schematic — sun disc, observer marker, parallel rays, animated rain. The bow itself only fades in mid-beat (code-verified), after the sampled window. |
| 39 | What is Optic and Lenses? | PARTIAL | Cinematic close-ups of a coated camera lens with focus pulls. Footage of the subject, but no concept is performed. |
| 50 | What is Exposure? | PARTIAL | A tripod camera over a night city with light trails, slow push-in. The still embodies a long exposure; exposure is never varied in the window. |
| 51 | What is Shutter Speed? | PARTIAL | A waterfall flows silky-smooth throughout. Real motion footage, but no freeze-vs-blur contrast — shutter speed is not performed. |
| 52 | What is F-Number? | **MEETS** | An aperture iris opens progressively wider across the window, the bokeh field behind it brightening — the entrance pupil changing is the concept, performed photographically. |
| 53 | What is ISO? | PARTIAL | A cinematic still-life of film canisters and a film strip, slow camera drift. Sensitivity/gain is not demonstrated. |
| 54 | What is Contrast? | **NONE** | A static diagram — white bar, "1000 : 1", "Its darkest" — held identical, then a summary card. No animation. |
| 55 | What is White Balance? | **MEETS** | A metal bar heats and glows, dark red → bright orange with rising smoke, while the "Black body" chip lands — colour temperature performed as a heating sequence. |
| 56 | Display Fundamentals | PARTIAL | A contrast-ratio counter climbs (3,890:1 → 489,778:1) while a grey ramp reveals more steps. Animated and on-concept, but a flat programmatic counter demo. |
| 57 | Screens Technology | **MEETS** | A moonlit TV in a dark room; the camera pushes in until the image resolves into individual pixels, then pulls back — "every screen = a grid of pixels" performed by the move. |
| 65 | Projectors Technology | PARTIAL | A projector beam throws colour-cloud imagery onto a cinema screen, alternating angles. Cinematic montage; how a projector makes colour is not performed in the window. |
| 69 | How does paint work? | **NONE** | A static spectrum-layer diagram (white light in → paint layer → what reaches your eye), identical across the window; only the result bar dims at the very end. |
| 70 | What is CMYK? † | PARTIAL | Printing-press footage: coloured rollers and paper feeding through. The process is real, but the four separations only arrive as a bar overlay at the window's end. |
| 71 | What is the Difference Between Ink and Paint? † | PARTIAL | A fountain pen touches down and draws a flowing ink line in macro. Ink is performed; the ink-vs-paint contrast is not in the window. |
| 72 | Why Does Paint Use Yellow Instead of Green? † | PARTIAL | Pigment piles behind a palette knife folding teal pigment into white paint, swirling. Mixing is performed; the yellow-vs-green question is not. |
| 74 | What is Kubelka-Munk? † | PARTIAL | Green and magenta tints are dripped into a can of white paint and stirred into swirls. Mixing footage; the model's prediction is not performed. |
| 84 | What is RGBM? | **MEETS** | A chrome sphere in a sunlit courtyard as the scene's exposure sweeps upward and HDR value probes (0.4 / 6.0 / 24.0) land — "values well past one" performed on the scene itself. |
| 85 | What is OpenEXR? | PARTIAL | A film-set silhouette (camera on a dolly track, volumetric light), slow push-in. Cinematic mood footage; the format concept is not acted out. |
| 86 | What is BC6H? | PARTIAL | A sunset-over-water HDR photograph, near-static, while "Half float 8 bytes / BC6H 1 byte" chips appear. Compression is not performed in the window. |
| 92 | What is H.273 / CICP? | **MEETS** | In a grading suite, a monitor's blocky, unlabelled image progressively resolves into a clean landscape while three empty dashed fields — Primaries ? / Transfer ? / Matrix ? — hover above it. The labelling problem is the show. |
| 93 | What is Point Sampling? † | PARTIAL | A glide over a receding checkerboard floor; distance shimmer is visible but never isolated — the sampling failure is ambience, not a performed sequence. |
| 94 | What is Bilinear Filtering? † | PARTIAL | A flat 2×2 texel grid; the sample point drifts and the weighting caption lands. A mechanism demo, flat and programmatic. |
| 95 | What is Mipmapping? † | PARTIAL | The shared Filtering floor glide; the mip pyramid diagram only starts at the window's last frame. The concept arrives after the opening. |
| 96 | What is Trilinear Filtering? † | PARTIAL | The floor glide again; the mip band is drawn as an annotated line ("Crisp — one level / Soft — the next level") late in the window. |
| 97 | What is Anisotropic Filtering? † | PARTIAL | A runway at dusk from ground level, slow push along it; a footprint outline appears at the window's end. The grazing angle is set, the filtering is not performed. |
| 98 | What is Aliasing? † | **NONE** | A grid of sample dots on black, pixel-identical across all four frames. A static diagram. |
| 99 | What is Supersampling? † | **NONE** | A static "1 sample per pixel" staircase panel; the "4 samples per pixel" panel is simply revealed beside it. A reveal is not a sequence. |
| 100 | What is MSAA? † | **NONE** | A static staircase-and-sample-dots diagram, identical across the window. |
| 102 | What is FXAA? † | **NONE** | A static pixel-art frame ("the completed frame"); the only change is an "FXAA" chip fading in. |
| 103 | What is TAA? † | PARTIAL | Two wagon wheels: the left rotates with ghost spokes that appear to turn backward, the right is motion-blurred. Temporal aliasing is genuinely performed, in a flat diagram style. |
| 104 | What is a Convolution Kernel? † | PARTIAL | A grainy dusk-landscape plate under changing headers. Cinematic backdrop; no kernel is applied in the window. |
| 105 | What is Gaussian Blur? † | PARTIAL | The lake plate blurs progressively (code-verified sigma ramp 1→4) as headers swap from Box Blur to Gaussian. A real effect, but subtle and backdrop-register. |
| 106 | What is Sharpening? † | **NONE** | A brief lake photograph, then a static "Negative" icon card held for the rest of the window. Sharpening is never performed. |
| 107 | What is Edge Detection? † | **NONE** | A static synthetic picture (circle, diagonal, textured blocks); only a definitional chip appears. Edges are never extracted in the window. |
| 108 | What is a Bilateral Filter? † | **NONE** | An empty black rectangle ("a noisy flat wall") for the whole window; a red line labelled "The edge" is drawn at the very end. Nothing performs. |
| 161 | What is OpenColorIO? † | **NONE** | Four static tool cards (Renderer / Compositor / Paint Tool / Grading Suite), each holding a different-coloured frame, identical across the window. |
| — | ACES (displaced, awaiting owner ruling) † | **NONE** | A static pipeline diagram (Camera A / Camera B / Film Scanner → Pipelines A/B/C); only a closing caption changes. |
| — | ICC Profiles (displaced, awaiting owner ruling) | **NONE** | Three static device cards — Scanner / Monitor / Printer — each showing a different "Red". The disagreement is stated in one frame, never performed; only a caption fades in. |
| — | DaVinci Resolve (produced tool episode; appendix source material) † | **NONE** | A static "Unmanaged" card listing three clips and their own encodings; only a caption fades in. |
| — | Blender (produced tool episode; appendix source material) † | **NONE** | An empty blurred colour-field with two arrows; an "OpenColorIO" chip appears at the end. No subject, no performance. |
| — | Unreal Engine (produced tool episode; appendix source material) † | **NONE** | Two static tone-curve cards (old mapper vs ACES filmic), identical across the window. |

† Audited from `clips/beat1.mp4` — no joined final exists on the VM (Mac-only master or not yet built).

## NONE list (17), by episode number

| Ep | Title | Opening |
|---|---|---|
| 30 | What is Light and Perception? | Visual-system block diagram; a highlight dot steps between boxes. |
| 34 | What is Interference? | Static sine-wave sum diagram. |
| 54 | What is Contrast? | Static "1000 : 1" bar diagram, then a summary card. |
| 69 | How does paint work? | Static spectrum-layer diagram. |
| 98 | What is Aliasing? | Static sample-dot grid. |
| 99 | What is Supersampling? | Static staircase panel; comparison panel merely revealed. |
| 100 | What is MSAA? | Static staircase-and-dots diagram. |
| 102 | What is FXAA? | Static pixel-art frame; a title chip fades in. |
| 106 | What is Sharpening? | Brief photo, then a static "Negative" icon card. |
| 107 | What is Edge Detection? | Static synthetic picture; edges never extracted. |
| 108 | What is a Bilateral Filter? | Empty black rectangle; an edge line drawn at the end. |
| 161 | What is OpenColorIO? | Four static tool cards with different-coloured frames. |
| — | ACES (displaced) | Static camera→pipeline diagram. |
| — | ICC Profiles (displaced) | Three static device cards with mismatched "Red"s. |
| — | DaVinci Resolve (tool episode) | Static "Unmanaged" clip list card. |
| — | Blender (tool episode) | Empty blurred backdrop with two arrows. |
| — | Unreal Engine (tool episode) | Two static tone-curve cards. |

## PARTIAL list (33), by episode number

23 Painter's Algorithm · 24 Porter-Duff · 25 Linear vs Gamma Blending · 26 Premultiplied Alpha · 27 Order-Independent Transparency · 28 Screen-Door Transparency · 29 Additive Blending · 31 Reflection · 33 Diffraction · 35 Polarization · 36 Scattering · 37 Absorption · 38 Rainbow · 39 Optic and Lenses · 50 Exposure · 51 Shutter Speed · 53 ISO · 56 Display Fundamentals · 65 Projectors · 70 CMYK · 71 Ink vs Paint · 72 Yellow vs Green · 74 Kubelka-Munk · 85 OpenEXR · 86 BC6H · 93 Point Sampling · 94 Bilinear Filtering · 95 Mipmapping · 96 Trilinear Filtering · 97 Anisotropic Filtering · 103 TAA · 104 Convolution Kernel · 105 Gaussian Blur.

Two recurring PARTIAL shapes: (1) *cinematic plate, no performance* — the photographic plate plays under the titles and the concept is demonstrated later in the beat or episode (Porter-Duff, Additive, Reflection, Exposure, Shutter Speed, ISO, Projectors, OpenEXR, BC6H, the Filtering floor/runway plates); (2) *flat performance* — the concept genuinely animates, but as a flat programmatic diagram (Premultiplied Alpha, OIT, Screen-Door, Diffraction, Polarization, Scattering, Absorption, Display Fundamentals, Bilinear, TAA).

## MEETS list (7)

22 Alpha · 32 Refraction · 52 F-Number · 55 White Balance · 57 Screens · 84 RGBM · 92 H.273 / CICP.

## Not audited — nothing produced to audit

All remaining episodes in the 161 have no final and no rendered beat clips on the VM (drafts or structural setup only, several explicitly not commissioned): Ep40–46 (Optics deep-dives), Ep47–49 (Bayer Filter, Demosaicing, Camera RAW), Ep58–64 (Screens deep-dives and Display Calibration), Ep66–68 (DLP, 3LCD, LCoS), Ep73 (RYB), Ep75–79 (Measurement section), Ep80–83 (Image Codec Fundamentals, TGA/JPEG/PNG, Hardware Image Codecs, BC7 — BC7 has a plate clip only, no beat clips), Ep87–91 (Video Codecs except CICP), Ep101 (Alpha-to-Coverage), Ep109–122 (Color Spaces atlas), Ep123–147 (Blend Modes atlas), Ep148–160 (Color in Software appendix stubs).
