# Episode 21 — What is H.273 / CICP? (Português (Portugal))

> Machine-drafted translation (Dec 8, 2026) — native-speaker review recommended before publishing.

## Beat 1 — O problema do rótulo
"Até aqui, cada episódio de cor tratou de significado. As primárias dizem o que são as cores. Uma função de transferência diz como a luz se tornou números. Uma matriz diz como esses números se misturam. Mas uma imagem que viaja — um ficheiro de vídeo, um stream, uma fotografia — é só números numa caixa. Nada na caixa diz quais primárias, qual curva, qual matriz. O episódio do swapchain mostrou o ecrã a ser informado ao vivo, no swapchain. Os ficheiros não podem negociar. Então o significado tem de ser escrito uma vez, numa forma que cada leitor do planeta leia da mesma maneira. Essa forma é um dicionário de números, e chama-se H.273 — CICP. Erre a adivinhação, e a imagem reproduz-se na mesma. Só se reproduz mal: o vermelho errado, o brilho errado, e nenhum erro em lado nenhum. Os números estavam certos. Faltava o rótulo."

## Beat 2 — Três números
"H.273 não é uma forma de fazer imagens de maneira nenhuma: é o dicionário para as rotular. Dá um número a cada escolha de cor — três números, a viajar juntos. O primeiro nomeia as primárias: 1 é BT.709, 9 é BT.2020, 12 é Display P3. O segundo nomeia a transferência: 13 é sRGB, 16 é PQ, 18 é HLG. O terceiro nomeia a matriz: 1 para BT.709, 9 para BT.2020 — e 0 quando não há matriz nenhuma, RGB puro. Junte os três e uma pipeline de cor inteira cabe em três dígitos. 9, 16, 9 é HDR10. 1, 13, 0 é sRGB."

## Beat 3 — Onde os números viajam
"Esses três números viajam dentro do stream e do ficheiro. Em H.264 e H.265, ficam no VUI — a informação de usabilidade de vídeo escondida no cabeçalho do stream. Num MP4, ficam na caixa colr, na forma chamada nclx. O AV1 carrega-os na sua configuração de cor, e até um PNG pode carregá-los agora, num chunk chamado cICP. Um quarto valor acompanha-os: uma flag de gama completa ou limitada, porque os mesmos números podem cobrir a escala inteira ou ficar dentro dela. E depois há o valor que causa todos os problemas: 2. Nas três tabelas, 2 significa não especificado. Nenhum rótulo."

## Beat 4 — Quando o rótulo está errado
"Não especificado é onde as imagens vão ser mal interpretadas. Um leitor sem rótulo faz o que os leitores sempre fizeram: adivinha pelo tamanho — BT.601 para a definição standard, BT.709 para a alta definição. Mostre-lhe números BT.2020 e ele reproduz-los na mesma — através das primárias erradas, da curva errada, da matriz errada. O HDR chega plano e lavado. A cor saturada cai apagada. Nada se parte. A imagem está apenas errada em silêncio, e o ficheiro não se pode defender. É por isso que três números pequenos importam. Não convertem nada — a lição do swapchain, um nível abaixo. Testemunham. 9, 16, 9: isto é o que sou. Mostra-me como eu devia parecer."
