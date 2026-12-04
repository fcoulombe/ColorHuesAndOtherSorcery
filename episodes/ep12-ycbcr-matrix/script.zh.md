# Episode 12 — What is YCbCr matrix? — script (中文（简体）)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Beat 1 — Conversion sRGB to Y'CbCr
"所以转换只是一个矩阵。 把 RGB 像素乘以一个三乘三矩阵，就得到 Y′、Cb 和 Cr。 第一行就是那些 luma 权重：零点二九九、零点五八七、零点一一四。 其他行把各个通道混合成两个差信号。 返回时使用逆矩阵。 但这些系数来自标准的原色，六零一、七零九或二零二零。 用错了标准解码，每种颜色都会偏移。"

## Beat 2 — Range — full vs TV
"接下来是范围。 在有限范围内，也称为电视范围，八位 luma 只使用代码值十六到二百三十五，色度使用十六到二百四十。 低于和高于这些值的是顶部余量和底部余量，这是广播时代的一个约定，为过冲留出了空间。 全范围使用一切，从零到二百五十五。 如果播放器把有限范围读成全范围，或者反过来，图像看起来会发灰，或者阴影会压成一片黑。"

## Beat 3 — Chroma subsampling
"真正的节省发生在这里：色度抽样。 你的眼睛分辨亮度细节的能力远远强于颜色细节，所以颜色可以用比 luma 更低的分辨率来采样。 这种记法统计一个四乘二块中的样本数。 4:4:4 在每个像素都保留完整的颜色。 4:2:2 保留一半的水平颜色分辨率。 4:2:0 只保留四分之一的颜色样本。 但这个比例并没有说明保留下来的样本位于哪里。 在视频中，它位于其块的左边缘，纵向居中。 在 JPEG 静态图像中，它位于正中心。 相差半个样本。 用错误的位置重建图像，颜色就会偏离它所属的边缘。 这就是色彩镶边。 边缘保持锐利，因为 luma 从不下降。"

## Beat 4 — Plane layout
"最后，它是如何存储的。 在 packed 格式中，所有分量都放在一个数组里，一个像素接一个像素。 在 planar 格式中，每个分量都有自己的数组：先是全部 luma，然后是全部色度。 YUV420 planar 是最常见的视频布局。 严格来说，YUV 指的是旧的模拟 PAL 编码。 数字 Y′CbCr 还是被叫做 YUV，而 FourCC 代码的存在就是为了消除这种歧义。"
