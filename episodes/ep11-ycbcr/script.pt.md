# Episode 9 — What is Y'CbCr / YUV? — script (Português)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Beat 1 — Y'CbCr family
"O RGB guarda o brilho três vezes, uma em cada canal. Para vídeo, isso é um desperdício. Y′CbCr é uma família de espaços de cor usados nas cadeias de vídeo e fotografia, em JPEG, MPEG, DVB e Blu-ray. Ele separa o brilho da cor, num canal de brilho e dois canais de cor. Depois de separados, a cor pode ser guardada de forma mais barata, e a imagem continua correta."

## Beat 2 — Luma vs luminance
"Esse canal de brilho chama-se luma, e o símbolo prima importa. Y prima não é Y. O Y simples é a luminância, uma medida linear da luz. Y prima é um brilho codificado em gama, calculado a partir de um RGB corrigido em gama. No BT.601, é uma soma ponderada: zero vírgula dois nove nove vezes o vermelho, mais zero vírgula cinco oito sete vezes o verde, mais zero vírgula um um quatro vezes o azul. Cb é o sinal de diferença do azul, e Cr é o sinal de diferença do vermelho. O verde nunca é guardado. Ele volta por subtração."

## Beat 3 — Conversion sRGB to Y'CbCr
"Portanto, a conversão é apenas uma matriz. Multiplique o pixel RGB por uma matriz de três por três, e saem Y′, Cb e Cr. A primeira linha são esses pesos de luma: zero vírgula dois nove nove, zero vírgula cinco oito sete, zero vírgula um um quatro. As outras linhas misturam os canais nos dois sinais de diferença. O caminho de volta usa a matriz inversa. Mas os coeficientes vêm dos primários do padrão, seis zero um, sete zero nove ou dois mil e vinte. Descodifique com o errado, e cada cor se desloca."

## Beat 4 — Range — full vs TV
"A seguir, o intervalo. No intervalo limitado, também chamado intervalo de TV, a luma de oito bits usa apenas os valores de código dezasseis a duzentos e trinta e cinco, e a croma dezasseis a duzentos e quarenta. Os valores abaixo e acima são a margem superior e inferior, uma convenção da era da difusão que deixava espaço para o excesso. O intervalo completo usa tudo, de zero a duzentos e cinquenta e cinco. Se um leitor ler limitado como completo, ou o inverso, a imagem parece deslavada, ou as suas sombras esmagam para o preto."

## Beat 5 — Chroma subsampling
"É aqui que acontece a verdadeira poupança: a subamostragem de croma. Os seus olhos resolvem o detalhe de brilho muito melhor do que o detalhe de cor, por isso a cor pode ser amostrada a uma resolução mais baixa do que a luma. A notação conta amostras num bloco de quatro por dois. O 4:4:4 mantém a cor completa em cada pixel. O 4:2:2 mantém metade da resolução horizontal de cor. O 4:2:0 mantém apenas um quarto das amostras de cor. Mas o rácio não diz onde se situa a amostra conservada. Em vídeo, situa-se no bordo esquerdo do seu bloco, a meia altura. Numa imagem fixa JPEG, situa-se bem no centro. Meia amostra de diferença. Reconstrua a imagem com a posição errada, e a cor desloca-se dos contornos a que pertence. São as franjas de cor. Os contornos mantêm-se nítidos, porque a luma nunca desce."

## Beat 6 — Plane layout
"Por fim, como é guardado. Nos formatos packed, todos os componentes ficam juntos num único array, pixel após pixel. Nos formatos planar, cada componente tem o seu próprio array: toda a luma primeiro, depois toda a croma. O YUV420 planar é o layout de vídeo mais comum de todos. Estritamente, YUV significa a antiga codificação analógica PAL. O Y′CbCr digital é chamado YUV na mesma, e os códigos FourCC existem para matar essa ambiguidade."
