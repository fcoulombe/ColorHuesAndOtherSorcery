# Episode 5 — What is a Color Space? — spoken script （中文（简体）, dub)

Voice: Deliberate Pillar (avocado_v2:vd2_exacting_pillar), Chinese
audition #1 from the round-1 samples (see ep1-intro/dub-zh/casting-zh.md);
the owner delegated the pick on Nov 30, 2026. Adapted from script.zh.md:
Simplified Chinese used as written — "RGB", "sRGB", "Adobe RGB", "D65",
"D50", "OETF", "EOTF" and "OOTF" stay as Latin tokens, exactly as the
episode's Chinese script itself writes them (no spaced-letter
respelling, unlike the French/Spanish rounds). The kelvin values are
already written out as words in the source.

## Beat 1 — Model vs space
"颜色模型只是一个想法：一种把颜色写成一组数字元组的方法。RGB 需要三个数字。但光有数字并不能告诉屏幕要显示什么。色彩空间把那个模型固定下来。它定义了确切的三原色和确切的白色，让相同的数字在真实设备上每次都表示相同的颜色。有些空间甚至是实物的：一本印刷色卡册，每张色卡都有名称和编号，你用眼睛来匹配。"

## Beat 2 — Color Gamut
"一个空间被定义之后，它只能到达一部分颜色，而不是全部。那个可到达的集合就是它的色域。对于三原色系统，我们把色域画成一个三角形。三角形内的每一个点都是这个空间能够再现的颜色，通过以不同比例混合它的三原色得到。三角形外的每一个点都无法到达。两个坐标就足以定位三角形所包含的任何颜色：它在图上的 x 和 y。"

## Beat 3 — The chromaticity diagram
"现在来认识每个色域之下的那张地图：色度图。人眼能看到的每一种颜色在图上都有自己的位置，由两个坐标确定：它的 x 和 y。把它们全部绘制出来，就填满了那个奇怪的鞋拔子形状。它的弯曲边缘就是光谱轨迹：纯光谱光，一次一个波长。笔直的边缘是紫色线：两个端点混合的颜色，任何单一波长都产生不了。每个色域三角形都位于这个鞋拔子形状之内，而且没有一个能填满它。"

## Beat 4 — Primary Colors
"三原色就是原料：三种光，或者着色剂，其他一切都由它们混合而成。改变一个原色，你就改变了整个三角形。sRGB 和 Adobe RGB 使用同一个 RGB 模型，并共享它们的红色和蓝色原色。但 Adobe RGB 选择了一个更绿、更饱和的绿色原色。仅仅那一个角向外拉伸，三角形就变大了，这个空间就能再现 sRGB 根本无法到达的鲜艳绿色和青色。"

## Beat 5 — Remapping is geometry
"把一种颜色从一个色彩空间移到另一个，听起来很抽象，但把它想象成几何就好了。一个颜色是三维空间中的一个点，而一个色域是一个体积——在色度图上，它的影子是一个三角形。重映射会把整个体积拿起来，搬进新的空间：拉伸、旋转、剪切。在两个 RGB 空间之间，这个移动是一个三乘三的矩阵。落在新体积之外的点无处容身：它们会被裁剪，或者被压缩回里面。而当新色域更大的时候，这里有个陷阱。你的码值是一个网格：在八位时，每个轴有二百五十六个步阶。把这个网格铺到一个更大的体积上，每一步覆盖的颜色就更多。较小空间的颜色最终只用到了码值的一小部分——实际上每个颜色的位数更少，量化更粗糙，色带比你想的更近。这就是为什么宽色域转换应该用十六位，或者浮点数。"

## Beat 6 — White points: white is a definition
"白色听起来很显然，直到你必须定义它的时候。在色彩空间中，白色是一个被选定的点，而不是自然事实。D65 表示像平均日光一样的白色，色温为六千五百开尔文。D50 更暖，为五千开尔文。这些数字是色温：一个黑体被加热到发光时的颜色。把日光选作你的白色，然后去校正在橙色室内光下拍摄的照片，整张图像都会跟你作对。白色错了，颜色就错了。"

## Beat 7 — Transfer function
"最后，一个空间还需要一个传递函数：光如何变成信号，又如何变回来。在相机中，OETF，即光电传递函数，把场景光转换成图像信号。在显示器中，EOTF 做相反的事情，把信号变回光。把两者合在一起，你就得到 OOTF，从场景光一直到显示光，通常在设计上就是非线性的。下一次，我们将深入探讨传递函数。"
