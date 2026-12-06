# Episode 11 — What is DCI-P3? — script (Português)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms follow files/i18n/glossary.md.

## Beat 1 — Pointer's gamut
"Este episódio é sobre o P3 — o triângulo amplo em que os filmes são empacotados. Mas por que esse triângulo tem exatamente esse tamanho? Ele não foi escolhido ao acaso. Em 1980, Michael Pointer mediu as cores que as superfícies reais refletem — tintas, tecidos, pele, folhas — sob luz difusa. Esse conjunto medido, a gama de Pointer, preenche 47,9% do diagrama xy CIE 1931. E desde então, é a régua pela qual cada espaço de cor é avaliado: quanto da gama de Pointer o seu triângulo consegue cobrir? O sRGB cobre 69,4% dela. O P3 cobre 86,9%. O Rec. 2020 cobre 99,9%. Então, quando este episódio chama o P3 de régua da gama ampla, ele se apoia em uma medição."

## Beat 2 — DCI-P3
"DCI-P3 é uma gama de cores nascida no cinema. Foi introduzido em 2005 pela Digital Cinema Initiatives, como parte da especificação DCDM que define como os filmes são empacotados para distribuição em salas. No diagrama de cromaticidade, seu triângulo vai muito além do sRGB."

## Beat 3 — Display P3
"Display P3 pega nesses mesmos primários e os reempacota como um espaço de exibição RGB comum. O ponto branco passa para D65, o branco padrão das telas do dia a dia, e a curva de transferência é a familiar curva sRGB. A Apple o introduziu em 2015, no iMac e no iPhone, e ele está descrito no documento SMPTE EG 432-1. Quando um telefone ou monitor se gaba de P3 hoje, é deste P3 que ele está falando."

## Beat 4 — Same triangle, different white
"Desenhe os dois espaços, e os dois triângulos caem exatamente um sobre o outro — mesmos primários, mesmo contorno. As diferenças reais se escondem nos detalhes. Primeiro, o ponto branco. O DCI-P3 mira em um branco de sala especial, visivelmente mais verde que a luz do dia, enquanto o Display P3 usa o simples D65. Segundo, a transferência. A versão de cinema é um gama puro de 2,6, masterizada para uma sala escura a 48 candelas por metro quadrado, e os filmes viajam dentro de um DCP como X′Y′Z′ de 12 bits. O Display P3 funciona no brilho normal de uma tela, com a curva sRGB. Confunda os dois — faça a gradação em um, exiba como o outro — e os brancos mudam, e os tons médios mudam de contraste. É o mesmo P3, e não é a mesma imagem."

## Beat 5 — The wide-gamut yardstick
"E você já encontrou o P3 nesta série, como a régua da gama ampla. Ele fica entre os dois triângulos que você já conhece: um bom passo mais largo que o sRGB, e ainda bem dentro do Rec. 2020. Quando qualquer coisa se gaba de cores amplas, o P3 é a régua pela qual é medida."
