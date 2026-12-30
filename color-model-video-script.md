# What's a Color Model — narrated video breakdown

Goal: clearly explain the complicated concepts. One idea per chapter.
Existing clips 1–3 are reused; chapters 4–7 are new.

## Chapter 1 — A color model is math (existing clip 1)
Narration:
"A color model is a mathematical way to write a color down. Instead of pointing at a color, you describe it with a short list of numbers, called a tuple. Three numbers, or sometimes four. That is all a model is: a recipe for turning a color into numbers, and numbers back into a color. And here is the part people miss. A model by itself is not absolute. The tuple two fifty five, zero, zero does not name one exact color in the real world, until something else maps those numbers to a real color. That mapping is what a color space adds, and it is a later chapter."

## Chapter 2 — RGB: one model, three primaries (existing clip 2, additive part)
Narration:
"The model you use every day is R G B. It has three components: red, green, and blue, the three additive primary colors of light. Every color is a mix: how much red, how much green, how much blue. All three at zero is black, because there is no light. All three at maximum is white. Red is the long wavelength primary, roughly six hundred twenty five to seven hundred fifty nanometers. Green sits in the middle, roughly four hundred ninety five to five hundred seventy. Blue is the short one, roughly four hundred fifty to four hundred ninety five. Change the three numbers, and you move through millions of colors, all built from just three lights."

## Chapter 3 — Additive vs subtractive: two families of models (existing clip 2, CMY part + new clip)
Narration:
"Models come in two families. Additive models add light. R G B is additive: you start from black, and the numbers predict what you get when lights are combined. Add the component colors, and you predict the perceived color. That idea goes back to Grassmann's laws, and it works for color matching: small patches of color, matched by a viewer. Subtractive models do the opposite. They start from white, and each layer takes light away, absorbing some wavelengths and letting others through. That is paint, ink, dyes, and printing: cyan, magenta, and yellow. Real paint is messier than the simple model. Blue and yellow paint make green, not the grey the simple math predicts, which is why printers and painters need more complex models."

## Chapter 4 — Color depth: how many numbers are allowed (new clip)
Narration:
"So a color is three numbers. But which numbers are allowed? In a computer, each component is an integer, and it can only take a limited set of values. That limit is the color depth. With one bit per component, each number is only zero or one: two possible values. Two bits give four values. Eight bits give two hundred fifty six values, from zero to two hundred fifty five. Sixteen bits give sixty five thousand five hundred thirty six. Add the bits for all three components together, and you get names like twenty four bit color: eight bits each for red, green, and blue."

## Chapter 5 — Quantization: cutting a smooth world into steps (existing clip 3)
Narration:
"Limiting the values is called quantization. The real world is continuous: a sunset gradient changes smoothly, with no steps at all. Quantization forces that smooth change onto a staircase. Every in-between color gets rounded to the nearest allowed step. With many steps, the staircase is so fine that your eye cannot see it. With few steps, you see the staircase itself. That is the whole trade: bit depth is the size of the staircase. More bits, finer steps. Fewer bits, coarser steps."

## Chapter 6 — Smoothness and banding: why bit depth is visible (new clip)
Narration:
"Here is quantization becoming visible. Take a smooth sky gradient. At eight bits per channel, there are two hundred fifty six steps, and the gradient looks smooth. Drop to four bits, sixteen steps, and the sky breaks into visible bands. That artifact is called banding, or posterization. At one bit per channel, the whole image collapses to just eight possible colors. Same model, same three numbers, completely different smoothness. So when someone says a gradient looks bad on a screen or in a game, very often this is why: there simply were not enough steps to describe a slow change in color."

## Chapter 7 — Recap (new clip / end card)
Narration:
"So, to recap the whole section in three sentences. A color model is mathematics: a color written as a tuple of numbers, like red, green, and blue. The model alone is not absolute: it needs a color space to pin those numbers to real colors. And bit depth quantizes those numbers: it decides how fine the steps are, and that is why it decides how smooth your colors can be."
