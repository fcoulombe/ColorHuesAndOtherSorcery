# Episode 21 — What is H.273 / CICP? (Português (Brasil))

> Machine-drafted translation (Dec 8, 2026) — native-speaker review recommended before publishing.

## Beat 1 — O problema do rótulo
"Até aqui, cada episódio de cor tratou de significado. As primárias dizem o que são as cores. Uma função de transferência diz como a luz virou números. Uma matriz diz como esses números se misturam. Mas uma imagem que viaja — um arquivo de vídeo, um stream, uma foto — é só números numa caixa. Nada na caixa diz quais primárias, qual curva, qual matriz. O episódio do swapchain mostrou a tela sendo informada ao vivo, no swapchain. Arquivos não podem negociar. Então o significado tem de ser escrito uma vez, numa forma que cada player do planeta leia do mesmo jeito. Essa forma é um dicionário de números, e se chama H.273 — CICP. Erre a adivinhação, e a imagem toca mesmo assim. Só toca errado: o vermelho errado, o brilho errado, e nenhum erro em lugar nenhum. Os números estavam certos. Faltava o rótulo."

## Beat 2 — Três números
"H.273 não é uma forma de fazer imagens de jeito nenhum: é o dicionário para rotulá-las. Ele dá um número a cada escolha de cor — três números, viajando juntos. O primeiro nomeia as primárias: 1 é BT.709, 9 é BT.2020, 12 é Display P3. O segundo nomeia a transferência: 13 é sRGB, 16 é PQ, 18 é HLG. O terceiro nomeia a matriz: 1 para BT.709, 9 para BT.2020 — e 0 quando não há matriz nenhuma, RGB puro. Junte os três e um pipeline de cor inteiro cabe em três dígitos. 9, 16, 9 é HDR10. 1, 13, 0 é sRGB."

## Beat 3 — Onde os números viajam
"Esses três números viajam dentro do stream e do arquivo. Em H.264 e H.265, eles ficam no VUI — as informações de usabilidade de vídeo escondidas no cabeçalho do stream. Num MP4, eles ficam na caixa colr, na forma chamada nclx. O AV1 os carrega na sua configuração de cor, e até um PNG pode carregá-los agora, num chunk chamado cICP. Um quarto valor os acompanha: uma flag de faixa completa ou limitada, porque os mesmos números podem cobrir a escala inteira ou ficar dentro dela. E então há o valor que causa todos os problemas: 2. Nas três tabelas, 2 significa não especificado. Nenhum rótulo."

## Beat 4 — Quando o rótulo está errado
"Não especificado é onde as imagens vão ser mal interpretadas. Um player sem rótulo faz o que os players sempre fizeram: adivinha pelo tamanho — BT.601 para definição padrão, BT.709 para alta definição. Mostre números BT.2020 a ele e ele os toca mesmo assim — pelas primárias erradas, pela curva errada, pela matriz errada. O HDR chega plano e lavado. A cor saturada cai apagada. Nada quebra. A imagem só está errada em silêncio, e o arquivo não pode se defender. É por isso que três números pequenos importam. Eles não convertem nada — a lição do swapchain, um nível abaixo. Eles testemunham. 9, 16, 9: isto é o que eu sou. Toque-me como eu devia aparecer."
