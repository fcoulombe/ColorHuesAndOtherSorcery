# Episode 11 — What is YCbCr? — script (中文（简体）)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Beat 1 — Y'CbCr family
"RGB 把亮度存了三遍，每个通道存一遍。 对于视频来说，这很浪费。 Y′CbCr 是一个色彩空间家族，用于视频和摄影流水线中，包括 JPEG、MPEG、DVB 和蓝光。 它把亮度和颜色分开，分成一个亮度通道和两个颜色通道。 一旦分开，颜色就可以用更低的成本存储，而画面看起来仍然正确。"

## Beat 2 — Television roots
"Y′CbCr 不是为计算机发明的。 它是为电视发明的，而电视遇到了一个问题。 数以百万计的黑白电视机已经进入了人们的家中，而新的彩色广播仍然必须能在它们上面播放。 于是工程师们把画面分成了两部分：一路信号只承载亮度，旧电视机可以显示它；另一路信号窄得多，只承载颜色。 电波非常宝贵，而人眼远比颜色细节更在意亮度细节，所以颜色只分到了残余。 PAL 把它的分法叫做 YUV。 NTSC 把它的叫做 YIQ。 当视频变成数字格式时，同样的分法被数字化了。 那就是 Y′CbCr。"

## Beat 3 — The remap is the saving
"那么，为什么这种重映射能省下这么多？ 在 RGB 中，三个通道高度相关：绿色所说的大部分内容，红色和蓝色已经在说了。 亮度被存了三遍，而这种重复就是冗余。 重映射把比特花得不均匀。 亮度被一次集中进 Y′，以完整精度保存，而 Cb 和 Cr 只携带剩下的部分：颜色差异。 节省就藏在颜色细节里。 人眼无法分辨精细的颜色细节，也无法分辨 RGB 曾为之花费编码的极端饱和角落。 转换回 RGB，往返的代价只出现在一处：颜色之间的边缘。 每像素二十四比特变成了大约十二比特。 下一次，我们将把转换本身拆开来看。"
