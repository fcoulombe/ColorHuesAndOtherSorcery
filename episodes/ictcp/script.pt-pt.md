# What is ICtCp? (Português (Portugal))

> Machine-drafted translation (Dec 21, 2026) — native-speaker review recommended before publishing.

## Beat 1 — When HDR Broke YCbCr
"Há décadas que o vídeo viaja como YCbCr: um sinal de brilho, chamado luma, mais duas diferenças de cor. Esse compromisso foi construído para a gama dinâmica padrão, onde o luma é feito a partir do vermelho, do verde e do azul codificados em gama. No brilho HDR, na ampla gama BT.2020, o compromisso tem fugas: altere apenas a cor de um píxel, e o seu luma também se move. Assim, quando um codec subamostra ou comprime a cor, os erros de brilho seguem com ela — os contornos tremem, e as cores saturadas escurecem ou inflamam. A Dolby Laboratories reconstruiu a divisão para a televisão HDR, a partir de um espaço concebido em torno do olho. O resultado, adotado no BT.2100 em 2016, é o ICtCp."

## Beat 2 — Cones First, Then the Curve
"A transformação começa onde a visão começa: o RGB linear, com primárias BT.2020, passa por uma matriz para LMS — sinais modelados nos três tipos de cones. Essa matriz mistura uma diafonia deliberada de quatro por cento, afinada para manter as linhas de matiz constante mais direitas. Depois, PQ — SMPTE ST 2084 — ou HLG é aplicado a cada sinal de cone, e não a R, G e B. Uma segunda matriz roda-os para I, de intensidade; CT, o eixo tritão azul-amarelo; e CP, o eixo protão vermelho-verde. I é exatamente uma metade de L′ mais uma metade de M′. I vai de zero a um; CT e CP vão de menos meio a mais meio — os intervalos que os codecs já esperam."

## Beat 3 — Intensity That Stays Put
"Como a intensidade é construída a partir dos sinais dos cones, guarda quase todo o brilho: altere uma cor mantendo I fixo, e o brilho mal se move. Isso é luminância quase constante — a propriedade que o luma nunca teve, porque o luma é uma soma ponderada feita depois da codificação gama. O retorno aparece onde o vídeo é apertado: subamostre CT e CP até 4:2:0, e a estrutura de brilho sobrevive enquanto só a cor suaviza. A compressão recebe a mesma ajuda, porque os bits gastos em intensidade compram detalhe real em vez de reparar cor que fugiu para o brilho. E a forma é familiar: tal como o YCbCr, suporta amostragem 4:4:4, 4:2:2 e 4:2:0, logo a maquinaria de codecs existente pode transportá-lo."

## Beat 4 — A Ruler Built In
"A mesma separação cria uma régua: Delta E ITP, do BT.2124. Escale CT por meio — o espaço escalado é o ITP — tome a distância em linha reta e multiplique por setecentos e vinte. Nessa escala, um valor à volta de um é aproximadamente uma diferença apenas perceptível. Na prática, raramente o encontrará como formato de emissão: não substituiu o YCbCr no ar. Vive dentro de pipelines e da medição — e em família: o Dolby Vision Profile 5 transporta um parente seu, o IPTPQc2. Não é acidente: o ICtCp é o IPT reconstruído para a televisão HDR — o próximo episódio regressa ao original."
