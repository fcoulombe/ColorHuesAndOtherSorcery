# What's a Color Model — 3-minute episode script

Target: ~450 words of narration ≈ 3 minutes at normal speaking pace.
Supersedes the 5-minute draft. Emphasis: model = mathematical representation; bit depth = quantization → smoothness.

> **EDITORIAL NOTE — owner's ruling, Dec 5, 2026 (no re-voice / no rebuild ordered):**
> The owner ruled that this episode must mention **RGB and CMYK** by name (he
> wrote "CMKY"; the correct spelling is CMYK — the transposed form is the
> manuscript heading's known typo). Audit the same day found both mentions
> already in the recorded narration and on screen, and they must stay there in
> any future rewrite or re-voice: RGB carries Chapter 2 ("The model behind
> every screen is R G B…", header "RGB Color Model") and CMYK is named in
> Chapter 3 ("That is C M Y K: cyan, magenta, yellow, and black, the printer's
> inks.", on-screen mid-beat title "CMYK Color Model", models-lineup chip
> "HSV · YCbCr · LMS · RGB · CMYK · …"). The one place the names do not appear
> is the episode title itself ("What is a Color Model?") — the manuscript's
> own heading names them ("What is a Color Model? RGB and CMKY"). Carrying
> them into the title would need new intro cards and a re-upload; that is a
> separate owner decision, not part of this note.

## Chapter 1 — A color model is math (clip: color-model-01)
"A color model is a mathematical way to write a color down. Instead of pointing at a color, you describe it with a short list of numbers, called a tuple: three numbers, or sometimes four. That is all a model is. A recipe for turning a color into numbers, and numbers back into a color. And the model alone is not absolute. Those numbers do not name one exact real color until a color space maps them to one."

## Chapter 2 — RGB Color Model (clip: color-model-02)
"The model behind every screen is R G B: red, green, and blue, the three additive primaries of light. Every color is just a mix: how much red, how much green, how much blue. All zero is black. All maximum is white. Red is the long wavelength primary, green sits in the middle of the spectrum, and blue is the short wavelength end. Three numbers, millions of colors."

## Chapter 3 — Many kinds of models (clip: color-model-04)
"There are lots of different color models. H S V: hue, saturation, and value. Y C B C R splits brightness from color, for video. L M S copies your eyes: one number per cone type. Some are additive: start from black, add light. R G B is one. Others are subtractive: start from white, and each layer of ink, dye, or paint takes light away. That is C M Y K: cyan, magenta, yellow, and black, the printer's inks. Real paint is messier than the model, which is why blue and yellow paint make green, not grey."

## Chapter 4 — Color Depth (clip: color-model-05, new)
"But which numbers are allowed? In a computer, each component is an integer with a limited set of values. That limit is the color depth. One bit per component gives two values: zero or one. Eight bits give two hundred fifty six values, zero to two hundred fifty five. Sixteen bits give over sixty five thousand. Add all three components, and eight bits each is the famous twenty four bit color: about sixteen point seven million possible colors."

## Chapter 5 — Quantization: a staircase, not a slope (clip: color-model-03)
"Limiting the values like this is called quantization. The real world is continuous: a sunset changes smoothly, with no steps. Quantization forces that smooth change onto a staircase. Every in-between color is rounded to the nearest allowed step. Bit depth is the size of that staircase. More bits, finer steps. Fewer bits, coarser steps."

## Chapter 6 — Smoothness, banding, recap (clip: color-model-06, new)
"And you can see it. At eight bits per channel, a sky gradient has two hundred fifty six steps, and it looks smooth. Drop to seven bits, then six, then five, then four — just sixteen steps — and the smooth sky slowly breaks into visible bands. That is banding, or posterization. So remember: a color model writes color as numbers. Bit depth quantizes those numbers. And that quantization is what decides how smooth your colors can be."
