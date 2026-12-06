# Episode 11 — What is DCI-P3? — script (中文（简体）)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms follow files/i18n/glossary.md.

## Beat 1 — Pointer's gamut
"本集讲的是 P3——电影打包所用的那个宽三角形。 但为什么那个三角形恰好是这个大小？ 它不是随意选定的。 1980年，Michael Pointer 测量了真实表面反射的颜色——油漆、织物、皮肤、树叶——在漫射光之下。 这个测量得到的集合，即 Pointer 色域，占据了 CIE 1931 xy 图的 47.9%。 从那时起，它就是衡量每个色彩空间的标尺：你的三角形能覆盖 Pointer 色域的多少？ sRGB 覆盖了其中的 69.4%。 P3 覆盖了 86.9%。 Rec. 2020 覆盖了 99.9%。 所以，当本集称 P3 为广色域的标尺时，它依据的是一次测量。"

## Beat 2 — DCI-P3
"DCI-P3 是一个诞生于电影的色域。 它由数字电影倡导组织于2005年推出，是 DCDM 规范的一部分，该规范定义了电影如何打包用于影院发行。 在色度图上，它的三角形远远超出了 sRGB。"

## Beat 3 — Display P3
"Display P3 采用相同的三原色，将它们重新包装成一个普通的 RGB 显示色彩空间。 白点变为 D65，即日常屏幕的标准白，传输曲线则是大家熟悉的 sRGB 曲线。 苹果在2015年推出了它，用于 iMac 和 iPhone，它被记录在 SMPTE EG 432-1 文档中。 如今当一部手机或显示器宣称支持 P3 时，指的就是这个 P3。"

## Beat 4 — Same triangle, different white
"把两个色彩空间画出来，两个三角形会精确地重叠在一起——相同的三原色，相同的轮廓。 真正的区别藏在细节里。 第一，白点。 DCI-P3 采用一种特殊的影院白，明显比日光更绿，而 Display P3 使用普通的 D65。 第二，传输曲线。 影院版是纯粹的 2.6 伽马，为黑暗的影院以每平方米 48 坎德拉进行母版制作，电影以 12 位 X′Y′Z′ 的形式装在 DCP 中传输。 Display P3 在屏幕的正常亮度下运行，使用 sRGB 曲线。 把两者混淆——按一个调色，按另一个显示——白色就会偏移，中间调的对比度也会改变。 这是同一个 P3，却不是同一幅画面。"

## Beat 5 — The wide-gamut yardstick
"而你已经在本系列中见过 P3，它是广色域的标尺。 它位于你已经认识的两个三角形之间：比 sRGB 宽出一大步，又仍远在 Rec. 2020 之内。 当任何东西炫耀其广色域时，P3 就是衡量它的那把标尺。"
