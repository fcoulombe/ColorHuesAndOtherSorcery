# Episode 4 — What is a Color Model? LMS, Pantones, LUV, XYZ — spoken script （中文（简体）, dub)

Voice: Deliberate Pillar (avocado_v2:vd2_exacting_pillar), Chinese
audition #1 from the round-1 samples (see ep1-intro/dub-zh/casting-zh.md);
the owner delegated the pick on Nov 30, 2026. Adapted from script.zh.md:
Simplified Chinese used as written — "LMS", "CIE", "XYZ", "CIELUV",
"CIELAB" and "Pantone" stay as Latin tokens, exactly as the episode's
Chinese script itself writes them (no spaced-letter respelling, unlike
the French/Spanish rounds). The year 1931 and the Pantone count are
already written out as words in the source.

## Beat 1 — LMS：直接由眼睛构建的模型
"让我们从眼睛本身开始。LMS 颜色模型按照视网膜实际感知的方式来描述颜色。眼睛里有三种视锥细胞，每一种对光谱的不同部分反应最强。一种在长波长达到峰值，一种在中波长，一种在短波长——也就是 L、M 和 S。所以在这个模型里，任何颜色都只是三个数字：三种视锥细胞各自被激活的程度。"

## Beat 2 — LMS 的应用：色适应与色盲
"为什么要直接为眼睛建模？因为它能预测屏幕上的数字无法预测的事情。第一：色适应。改变房间里的光线，你的视觉系统会重新缩放这些视锥信号，于是一张白纸看起来仍然是白色的。在 LMS 中工作，你可以估算一个样品在完全不同的光线下会呈现什么样子。第二：色盲。当一种视锥细胞有缺陷时，这个模型能确切显示哪些颜色区别会消失。"

## Beat 3 — CIE 1931 XYZ：标准观察者
"1931 年，CIE——国际照明委员会——又向前迈了一步。他们不采用你的眼睛或我的眼睛，而是定义了一个标准观察者：一个由匹配实验构建的、理想化的人类颜色视觉平均值。其结果就是 XYZ 色彩空间。人能看到的每一种颜色都变成三个数字。Y 承载亮度；X 和 Z 承载颜色。颜色第一次有了一个普遍的数学定义，不依赖于任何一个人的眼睛。"

## Beat 4 — 直线混合，以及 XYZ 的缺陷
"XYZ 有一个漂亮的性质：按任意比例混合两种颜色，结果恰好落在连接两者的直线上。混合变成了几何问题。但它有一个缺陷。XYZ 不是感知均匀的——数字上相等的步长，在眼睛看来并不相等。因此，后来的模型 CIELUV 和 CIELAB 都建立在 XYZ 之上，把空间拉伸，直到距离与感知相匹配。"

## Beat 5 — Pantone：实体库
"Pantone 采取了相反的方法：完全不用数学。Pantone 配色系统是一个实体库——一本本印刷色样，每一个都是一种标准化的油墨配方。目前，它共有两千三百九十种颜色。一个国家的设计师挑选一个色样；另一个大洲的制造商用同一个配方印刷。他们从未见面，从未共享过屏幕——而颜色却完全一致，因为标准不是一个数字。标准就是油墨本身。"

## Beat 6 — 小结：眼睛、数学、油墨
"所以，颜色模型有三种哲学。LMS 为眼睛建模：颜色即生物学。XYZ 为平均观察者建模：颜色即数学——也是此后几乎一切模型的基础。而 Pantone 为油墨建模：颜色是一个可以握在手中的实体标准。同一个问题的三种不同答案：如何把一种颜色固定得足够精确，让另一个人得到完全相同的一种？"
