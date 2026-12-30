# What is ICtCp? (Português (Brasil))

> Machine-drafted translation (Dec 21, 2026) — native-speaker review recommended before publishing.

## Beat 1 — When HDR Broke YCbCr
"Há décadas, o vídeo viaja como YCbCr: um sinal de brilho, chamado luma, mais duas diferenças de cor. Esse acordo foi construído para a faixa dinâmica padrão, onde o luma é feito a partir do vermelho, do verde e do azul codificados em gama. No brilho HDR, na ampla gama BT.2020, o acordo vaza: mude apenas a cor de um pixel, e o luma dele também se move. Então, quando um codec subamostra ou comprime a cor, os erros de brilho vão junto — as bordas tremem, e as cores saturadas apagam ou estouram. A Dolby Laboratories reconstruiu a divisão para a televisão HDR, partindo de um espaço projetado em torno do olho. O resultado, adotado no BT.2100 em 2016, é o ICtCp."

## Beat 2 — Cones First, Then the Curve
"A transformação começa onde a visão começa: o RGB linear, com primárias BT.2020, passa por uma matriz para LMS — sinais modelados nos três tipos de cones. Essa matriz mistura uma diafonia deliberada de quatro por cento, ajustada para manter as linhas de matiz constante mais retas. Depois, PQ — SMPTE ST 2084 — ou HLG é aplicado a cada sinal de cone, não a R, G e B. Uma segunda matriz os gira para I, de intensidade; CT, o eixo tritã azul-amarelo; e CP, o eixo protã vermelho-verde. I é exatamente uma metade de L′ mais uma metade de M′. I vai de zero a um; CT e CP vão de menos meio a mais meio — as faixas que os codecs já esperam."

## Beat 3 — Intensity That Stays Put
"Como a intensidade é construída a partir dos sinais dos cones, ela guarda quase todo o brilho: mude uma cor mantendo I fixo, e o brilho mal se move. Isso é luminância quase constante — a propriedade que o luma nunca teve, porque o luma é uma soma ponderada feita depois da codificação gama. O retorno aparece onde o vídeo é apertado: subamostre CT e CP até 4:2:0, e a estrutura de brilho sobrevive enquanto só a cor suaviza. A compressão recebe a mesma ajuda, porque os bits gastos em intensidade compram detalhe real em vez de consertar cor que vazou para o brilho. E o formato é familiar: como o YCbCr, ele suporta amostragem 4:4:4, 4:2:2 e 4:2:0, então a maquinaria de codecs existente pode carregá-lo."

## Beat 4 — A Ruler Built In
"A mesma separação cria uma régua: Delta E ITP, do BT.2124. Escale CT por meio — o espaço escalado é o ITP — pegue a distância em linha reta e multiplique por setecentos e vinte. Nessa escala, um valor em torno de um é aproximadamente uma diferença apenas perceptível. Na prática, você raramente vai encontrá-lo como formato de transmissão: ele não substituiu o YCbCr no ar. Ele vive dentro de pipelines e de medição — e em família: o Dolby Vision Profile 5 carrega um parente dele, o IPTPQc2. Não é acidente: o ICtCp é o IPT reconstruído para a televisão HDR — o próximo episódio volta ao original."
