# Episode 12 — What is HDR? (High Dynamic Range) — script (Português)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Beat 1 — High Dynamic Range
"O que é o HDR? O vídeo de alto alcance dinâmico não é um só truque. É um pacote. Novas funções de transferência, PQ ou HLG, substituem a antiga curva gama. A gama de cores alarga-se, até Rec.2020. E a profundidade de cor cresce para dez ou doze bits, para que o intervalo maior não se desfaça em bandas. Todo esse pacote é o que Rec.2100 padroniza, e o episódio dez decompõe esse padrão."

## Beat 2 — Wide Color Gamut
"Comecemos pela cor. Meça uma gama contra todas as cores que um humano consegue ver, o diagrama CIE 1931, e as diferenças são gritantes. Rec.2020 cobre setenta e cinco vírgula oito por cento de todas as cores visíveis. DCI-P3 cobre cinquenta e três vírgula seis por cento. Rec.709, o antigo padrão SDR, cobre apenas trinta e cinco vírgula nove por cento. Uma gama mais ampla estica mais os mesmos bits — é por isso que a entrega HDR usa dez ou doze bits, e por isso formatos de produção como o ACES armazenam a imagem como floats de dezesseis bits em meia precisão, para manter gradientes suaves. E o ACES, o sistema de codificação da Academia, foi criado exatamente para esse trabalho."

## Beat 3 — Transfer: PQ/HLG
"Agora a função de transferência. O PQ, Perceptual Quantizer, publicado como SMPTE ST 2084, substitui completamente o gama. Os seus valores, de zero a um, correspondem a zero a dez mil candelas por metro quadrado: dez mil nits. Ele é construído em torno de como percebemos realmente o banding. Doze bits de PQ não mostram nenhum banding visível, onde uma simples curva de potência esticada ao mesmo intervalo precisaria de quinze bits. O PQ é o motor dentro de HDR10, HDR10+ e Dolby Vision."

## Beat 4 — HLG
"O HLG, Hybrid Log-Gamma, segue outro caminho. Foi desenvolvido conjuntamente pela BBC e pela NHK. Nas sombras, comporta-se como a familiar curva gama. Nos realces, muda para uma curva logarítmica, de onde vem o seu nome híbrido. Como a sua metade de sombra segue a familiar curva gama, o HLG é retrocompatível: uma tela SDR que consegue lidar com o contêiner Rec. 2020 ainda consegue mostrar uma imagem assistível. O próprio formato HLG combina primárias BT.2020 com profundidade de dez bits."

## Beat 5 — HDR10 / HDR10+
"Um brilho tão extremo precisa de instruções. O HDR10 transporta metadados estáticos: uma só descrição para o filme inteiro. O ST 2086 regista o volume de cor da tela de masterização, enquanto MaxCLL e MaxFALL registam o pixel mais brilhante e o quadro médio mais brilhante. Útil, mas fixo. O HDR10+ torna esses metadados dinâmicos: atualizam cena a cena, ou até quadro a quadro, para que cada tela faça o mapeamento tonal com a imagem completa, não com uma média chutada."

## Beat 6 — Dolby Vision
"O Dolby Vision chegou primeiro. Lançado em dois mil e catorze, foi o primeiro formato HDR disponível. Também usa metadados dinâmicos, ajustando a imagem plano a plano ou quadro a quadro, conforme o que a sua tela realmente consegue fazer. Alguns perfis entregam duas camadas: uma camada base, mais uma camada de melhoria que reconstrói a imagem em plena qualidade por cima. E as suas telas de masterização têm de cobrir pelo menos noventa e nove por cento de DCI-P3. O HDR, no fim, é intervalo, cor e instruções, a trabalhar juntos."
