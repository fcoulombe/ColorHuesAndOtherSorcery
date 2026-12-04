# Episode 11 — What is YCbCr? — script (中文（简体）)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Beat 1 — Y'CbCr family
"RGB 把亮度存了三遍，每个通道存一遍。 对于视频来说，这很浪费。 Y′CbCr 是一个色彩空间家族，用于视频和摄影流水线中，包括 JPEG、MPEG、DVB 和蓝光。 它把亮度和颜色分开，分成一个亮度通道和两个颜色通道。 一旦分开，颜色就可以用更低的成本存储，而画面看起来仍然正确。"

## Beat 2 — Television roots
"Y′CbCr 不是为计算机发明的。 它是为电视发明的，而电视遇到了一个问题。 数以百万计的黑白电视机已经进入了人们的家中，而新的彩色广播仍然必须能在它们上面播放。 于是工程师们把画面分成了两部分：一路信号只承载亮度，旧电视机可以显示它；另一路信号窄得多，只承载颜色。 电波非常宝贵，而人眼远比颜色细节更在意亮度细节，所以颜色只分到了残余。 PAL 把它的分法叫做 YUV。 NTSC 把它的叫做 YIQ。 当视频变成数字格式时，同样的分法被数字化了。 那就是 Y′CbCr。"

## Beat 3 — Luma vs luminance
"那个亮度通道叫做 luma，而那个撇号很重要。 Y′ 不是 Y。 普通的 Y 是亮度，是对光的线性度量。 Y′ 是经过伽马编码的亮度，由经过伽马校正的 RGB 计算得出。 在 BT.601 中，它是一个加权和：零点二九九乘以红色，加上零点五八七乘以绿色，再加上零点一一四乘以蓝色。 Cb 是蓝色差信号，Cr 是红色差信号。 绿色从不被存储。 它通过减法重新得到。"
