# Episode 6 — Dynamic Range, Transfer Function and Tone Mapping — spoken script （中文（简体）, dub)

Voice: Deliberate Pillar (avocado_v2:vd2_exacting_pillar), Chinese
audition #1 from the round-1 samples (see ep1-intro/dub-zh/casting-zh.md);
the owner delegated the pick on Nov 30, 2026. Adapted from script.zh.md:
Simplified Chinese used as written — "SDR", "BT.1886", "CRT" and "V" stay
as Latin tokens, exactly as the episode's Chinese script itself writes
them (no spaced-letter respelling, unlike the French/Spanish rounds).
Numbers are written out as words in the source, as in the source.

## Beat 1 — Dynamic range: count in stops
"动态范围是一个比值：一个系统能处理的最大值，除以最小值。对于光，我们通常用档来数它。一档就是光线翻一倍。两档，就是四倍。十档，大约是一千倍。日落时分的一个真实场景可以包含十四档甚至更多，从深深的阴影一直到明亮的天空。最亮和最暗之间的这个差距，就是其他一切都必须装进去的范围。"

## Beat 2 — The squeeze
"问题就在这里。相机可以捕捉这一切，文件可以保存这一切 — 但 SDR 屏幕无法全部显示这一切。一块好的 SDR 显示器最多也就能做到八档或九档。而场景有十四档。所以，在世界和你的屏幕之间的某个地方，这个范围必须缩小。这种缩小就叫做动态范围压缩。做得不好，阴影会压成一片黑，高光会冲成一片白。做得好，一切都保留下来，只是靠得更近了。"

## Beat 3 — Gamma: a deliberate bend
"实现这种压缩最古老的工具就是伽马。伽马是一条幂律：V 输出等于 A 乘以 V 输入，再取伽马次幂。当 A 等于一时，输入和输出都位于零到一之间。提高幂次，中间调和阴影就会上升或下沉，而黑色仍然是黑色，白色仍然是白色。伽马不是老式屏幕的缺陷。它是一种刻意的弯曲，是有意施加的。"

## Beat 4 — Why gamma works: your eyes
"为什么要弯曲信号呢？因为你的眼睛做的正是类似的事情。人类对亮度的感知大致遵循一条幂函数。你对暗处微小差别的敏感度，远远高于亮处。在阴影里，一个微小的台阶非常明显。在明亮的光线下，同样的台阶却看不见。所以伽马编码把有限的比特花在你的眼睛能察觉的地方，在察觉不到的地方节省下来。没有它，高光会霸占没人能看见的比特，而阴影会碎成看得见的色带。"

## Beat 5 — BT.1886: gamma as transfer function
"上一集我们认识了传递函数，它把光变成数字，再变回来。伽马就是 SDR 世界的传递函数。参考显示标准 BT.1886 把显示端定义为一条纯粹的幂律，伽马值为二点四。这个数字并非偶然：它近似于老式 CRT 电子管的响应，而最早的每一块显示器都是围绕它建造的。你拥有的每一块 SDR 屏幕都是按它来校准的。"

## Beat 6 — Tone mapping
"色调映射是现代的、更聪明的压缩方式。它不为一切使用一条固定的曲线，而是逐个场景地把高动态范围场景映射到显示器有限的范围内。目标不仅仅是把数字装进去。而是要保留原始画面的细节和色彩外观：云层中的纹理，阴影中的面孔。它还保护高光余量，也就是场景中最亮的部分，让它平缓地滚降，而不是平平地剪切成白色。"

## Beat 7 — The toe and the shoulder
"那个平缓的滚降有一个名字，它在底部的孪生兄弟也有。胶片曲线的解剖结构借自胶片本身。曲线的顶端是肩部：它不再笔直地冲向天花板然后剪切，而是弯曲下来，压缩最亮的高光。曲线的底端是趾部：它逐渐变平，压缩最深的阴影，而不是让它们掉下悬崖。中间保持笔直，所以中间调保持正常的对比度。这就是我们能达到更多档位的方法。显示范围之外的档位没有被丢弃——它们被挤进趾部和肩部，好几档高光被折进滚降之中。它们的分离度不如中间调，但它们活了下来。温柔胜过消失。"
