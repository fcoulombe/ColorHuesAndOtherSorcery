# Episode 12 — What is YCbCr matrix? — script (Português)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Beat 1 — The conversion is a matrix
"Da última vez, dividimos a imagem: um canal de brilho e dois canais de cor que transportam apenas as diferenças. Mas como se calcula realmente Y′CbCr a partir de um pixel RGB? Multiplica-se o pixel por uma matriz: três fórmulas, uma para cada saída. A de cima soma os três canais em proporção, e isso dá a luma. As outras duas pegam num canal, subtraem a luma e escalam o que resta: o azul menos o brilho dá Cb, o vermelho menos o brilho dá Cr. Duas constantes dos primários do padrão fixam cada número da grelha. Para o seis zero um, fica assim. Nove números: é toda a conversão."

## Beat 2 — Conversion sRGB to Y'CbCr
"Comece pela linha de cima, porque foi o seu olho que a escreveu. Os pesos são zero vírgula dois nove nove para o vermelho, zero vírgula cinco oito sete para o verde e zero vírgula um um quatro para o azul. Não são arbitrários: seguem a sensibilidade do olho. O verde domina porque a visão humana é mais sensível ao verde. O azul mal se regista, por isso fica com a parte mais pequena. Some os canais ponderados, e obtém a luma. Portanto, a conversão é apenas uma matriz. Multiplique o pixel RGB por uma matriz de três por três, e saem Y′, Cb e Cr. A primeira linha são esses pesos de luma: zero vírgula dois nove nove, zero vírgula cinco oito sete, zero vírgula um um quatro. As outras linhas misturam os canais nos dois sinais de diferença. O caminho de volta usa a matriz inversa. Mas os coeficientes vêm dos primários do padrão, seis zero um, sete zero nove ou dois mil e vinte. Descodifique com o errado, e cada cor se desloca."

## Beat 3 — Range — full vs TV
"A seguir, o intervalo. No intervalo limitado, também chamado intervalo de TV, a luma de oito bits usa apenas os valores de código dezasseis a duzentos e trinta e cinco, e a croma dezasseis a duzentos e quarenta. Os valores abaixo e acima são a margem superior e inferior, uma convenção da era da difusão que deixava espaço para o excesso. O intervalo completo usa tudo, de zero a duzentos e cinquenta e cinco. Se um leitor ler limitado como completo, ou o inverso, a imagem parece deslavada, ou as suas sombras esmagam para o preto."

## Beat 4 — Chroma subsampling
"É aqui que acontece a verdadeira poupança: a subamostragem de croma. Os seus olhos resolvem o detalhe de brilho muito melhor do que o detalhe de cor, por isso a cor pode ser amostrada a uma resolução mais baixa do que a luma. A notação conta amostras num bloco de quatro por dois. O 4:4:4 mantém a cor completa em cada pixel. O 4:2:2 mantém metade da resolução horizontal de cor. O 4:2:0 mantém apenas um quarto das amostras de cor. Mas o rácio não diz onde se situa a amostra conservada. Em vídeo, situa-se no bordo esquerdo do seu bloco, a meia altura. Numa imagem fixa JPEG, situa-se bem no centro. Meia amostra de diferença. Reconstrua a imagem com a posição errada, e a cor desloca-se dos contornos a que pertence. São as franjas de cor. Os contornos mantêm-se nítidos, porque a luma nunca desce."

## Beat 5 — Plane layout
"Por fim, como é guardado. Nos formatos packed, todos os componentes ficam juntos num único array, pixel após pixel. Nos formatos planar, cada componente tem o seu próprio array: toda a luma primeiro, depois toda a croma. O YUV420 planar é o layout de vídeo mais comum de todos. Estritamente, YUV significa a antiga codificação analógica PAL. O Y′CbCr digital é chamado YUV na mesma, e os códigos FourCC existem para matar essa ambiguidade."
