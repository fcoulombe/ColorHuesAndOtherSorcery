# Episode 11 — What is YCbCr? — script (Português)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Beat 1 — Y'CbCr family
"O RGB guarda o brilho três vezes, uma em cada canal. Para vídeo, isso é um desperdício. Y′CbCr é uma família de espaços de cor usados nas cadeias de vídeo e fotografia, em JPEG, MPEG, DVB e Blu-ray. Ele separa o brilho da cor, num canal de brilho e dois canais de cor. Depois de separados, a cor pode ser guardada de forma mais barata, e a imagem continua correta."

## Beat 2 — Television roots
"O Y′CbCr não foi inventado para os computadores. Foi inventado para a televisão, e a televisão tinha um problema. Milhões de aparelhos a preto e branco já estavam nas casas das pessoas, e as novas emissões a cores ainda tinham de funcionar neles. Por isso, os engenheiros dividiram a imagem em duas: um sinal que transportava apenas o brilho, que os aparelhos antigos podiam mostrar, e um segundo sinal, muito mais estreito, que transportava apenas a cor. As ondas eram preciosas, e o olho preocupa-se muito mais com o detalhe de brilho do que com o detalhe de cor, por isso a cor ficou com as sobras. O PAL chamou à sua divisão YUV. O NTSC chamou à sua YIQ. Quando o vídeo se tornou digital, essa mesma divisão foi digitalizada. Isso é o Y′CbCr."

## Beat 3 — Luma vs luminance
"Esse canal de brilho chama-se luma, e o símbolo prima importa. Y prima não é Y. O Y simples é a luminância, uma medida linear da luz. Y prima é um brilho codificado em gama, calculado a partir de um RGB corrigido em gama. No BT.601, é uma soma ponderada: zero vírgula dois nove nove vezes o vermelho, mais zero vírgula cinco oito sete vezes o verde, mais zero vírgula um um quatro vezes o azul. Cb é o sinal de diferença do azul, e Cr é o sinal de diferença do vermelho. O verde nunca é guardado. Ele volta por subtração."
