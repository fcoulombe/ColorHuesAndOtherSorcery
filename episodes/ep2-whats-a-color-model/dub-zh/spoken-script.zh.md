# Episode 2 — What's a Color Model — spoken script （中文（简体）, dub)

Voice: Deliberate Pillar (avocado_v2:vd2_exacting_pillar), Chinese
audition #1 from the round-1 samples (see ep1-intro/dub-zh/casting-zh.md);
the owner delegated the pick on Nov 30, 2026. Adapted from script.zh.md:
Simplified Chinese used as written — "RGB", "HSV", "YCbCr", "LMS" and
"CMYK" stay as Latin tokens, exactly as the episode's Chinese script
itself writes them (no spaced-letter respelling, unlike the
French/Spanish rounds). Numbers are already written out as words in
the source.

## Chapter 1 — A color model is math
"颜色模型是一种用数学方式写下颜色的方法。你不用指着一种颜色，而是用一小列数字来描述它，这列数字叫做元组：三个数字，有时是四个。模型就是这么简单。一个把颜色变成数字、再把数字变回颜色的配方。而模型本身并不是绝对的。在色彩空间把这些数字映射到某个真实颜色之前，它们并不指明某一个确切的真实颜色。"

## Chapter 2 — RGB Color Model
"每个屏幕背后的模型是 RGB：红、绿、蓝，光的加色三原色。每种颜色都只是一种混合：多少红、多少绿、多少蓝。全为零就是黑色。全为最大值就是白色。红是长波长原色，绿位于光谱中间，蓝是短波长一端。三个数字，数百万种颜色。"

## Chapter 3 — Many kinds of models
"颜色模型有很多种。HSV：色相、饱和度和明度。YCbCr 把亮度和颜色分开，用于视频。LMS 模仿你的眼睛：每种视锥细胞一个数字。有些是加色模型：从黑色开始，添加光。RGB 就是一个。另一些是减色模型：从白色开始，每一层油墨、染料或颜料都带走光。这就是 CMYK：青、品红、黄和黑，印刷用的油墨。真实的颜料比模型更混乱，这就是为什么蓝色和黄色颜料混合出绿色，而不是灰色。"

## Chapter 4 — Color Depth
"但哪些数字是允许的？在计算机中，每个分量都是一个取值集合有限的整数。这个限制就是色深。每个分量一比特给出两个值：零或一。八比特给出二百五十六个值，从零到二百五十五。十六比特给出超过六万五千个值。把三个分量加起来，每个分量八比特就是著名的二十四位色：大约一千六百七十万种可能的颜色。"

## Chapter 5 — Quantization: the staircase
"像这样限制取值就叫做量化。真实世界是连续的：日落平滑地变化，没有台阶。量化把这种平滑变化强行套到一个阶梯上。每一个中间颜色都被四舍五入到最接近的允许台阶。色深就是那个阶梯的大小。比特越多，台阶越细。比特越少，台阶越粗。"

## Chapter 6 — Banding: when steps show
"而且你能看得出来。在每个通道八比特下，天空渐变有二百五十六个台阶，看起来很平滑。降到七比特，然后六比特、五比特、四比特——只有十六个台阶——平滑的天空慢慢碎成可见的条带。这就是色带，或者说色调分离。所以记住：颜色模型把颜色写成数字。色深把这些数字量化。而正是这种量化决定了你的颜色能有多平滑。"
