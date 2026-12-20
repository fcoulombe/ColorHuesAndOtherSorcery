# Episode 11 — What is YCbCr? — script (Português)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Beat 1 — Y'CbCr family
"O RGB guarda o brilho três vezes, uma em cada canal. Para vídeo, isso é um desperdício. Y′CbCr é uma família de espaços de cor usados nas cadeias de vídeo e fotografia, em JPEG, MPEG, DVB e Blu-ray. Ele separa o brilho da cor, num canal de brilho e dois canais de cor. Depois de separados, a cor pode ser guardada de forma mais barata, e a imagem continua correta."

## Beat 2 — Television roots
"O Y′CbCr não foi inventado para os computadores. Foi inventado para a televisão, e a televisão tinha um problema. Milhões de aparelhos a preto e branco já estavam nas casas das pessoas, e as novas emissões a cores ainda tinham de funcionar neles. Por isso, os engenheiros dividiram a imagem em duas: um sinal que transportava apenas o brilho, que os aparelhos antigos podiam mostrar, e um segundo sinal, muito mais estreito, que transportava apenas a cor. As ondas eram preciosas, e o olho preocupa-se muito mais com o detalhe de brilho do que com o detalhe de cor, por isso a cor ficou com as sobras. O PAL chamou à sua divisão YUV. O NTSC chamou à sua YIQ. Quando o vídeo se tornou digital, essa mesma divisão foi digitalizada. Isso é o Y′CbCr."

## Beat 3 — The remap is the saving
"Então, porque é que esta remapeação poupa tanto? Em RGB, os três canais estão fortemente correlacionados: quase tudo o que o verde diz, o vermelho e o azul já o estão a dizer. O brilho é guardado três vezes, e essa repetição é a redundância. A remapeação gasta os bits de forma desigual. O brilho é concentrado no Y prima, uma só vez, com precisão total, e Cb e Cr transportam apenas o que resta: as diferenças de cor. É no detalhe da cor que se esconde a poupança. O olho não consegue separar o detalhe fino da cor, nem os cantos extremos saturados onde o RGB gastava códigos. Converta de volta para RGB, e a ida e volta mostra o seu custo num só lugar: as fronteiras entre as cores. Vinte e quatro bits por pixel tornam-se cerca de doze. Da próxima vez, vamos desmontar a própria conversão."
