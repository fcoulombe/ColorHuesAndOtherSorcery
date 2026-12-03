# Episode 14 — What is ITU Recommendations BT Standards? — script (Português)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms follow files/i18n/glossary.md.

## Beat 1 — ITU-R Recommendations
"Estes padrões têm um autor, e vale a pena conhecê-lo primeiro. A ITU é a União Internacional de Telecomunicações, a agência das Nações Unidas para a tecnologia da comunicação. O seu setor de radiocomunicações, o ITU-R, publica as Recomendações: documentos formais, cada um com uma série e um número, que definem como a difusão deve funcionar. A série BT é a série da televisão. Rec.709, a Recomendação BT.709, é o documento que fixou as cores da HDTV. Rec.2020 é o seu sucessor para a ultra alta definição, com uma gama muito mais ampla. Portanto, um número BT não é um espaço de cor por si só: é o endereço do documento que define um. E estes documentos não são sugestões vagas: fixam os números em que todos têm de concordar, para que um programa feito em qualquer lugar reproduza corretamente em todo o lado."

## Beat 2 — One picture: the triangle
"Cada padrão aqui pode ser desenhado como uma única imagem. Pegue o mapa de todas as cores visíveis: o diagrama de cromaticidade. Um padrão escolhe três primárias, um vermelho, um verde e um azul, e liga-as num triângulo. Esse triângulo é a gama: todas as cores que o sistema consegue reproduzir vivem dentro dele. E uma coisa nunca muda: o ponto branco, D65, o branco da luz do dia, sentado no meio. Os padrões diferem porque os seus triângulos diferem."

## Beat 3 — Rec.601 and Rec.709
"Mas um padrão é mais do que o seu triângulo: cada documento é um pacote completo. Ele fixa as primárias e o ponto branco, e também a resolução, as taxas de quadros, a varredura, a profundidade de bits e a forma como as cores se tornam números. Rec.601, de 1982, transformou a televisão analógica em vídeo digital: 720 amostras por linha, 486 ou 576 linhas, entrelaçado, 25 quadros por segundo ou um pouco menos de 30. Rec.709, nos anos 1990, reconstruiu-o para a alta definição: 1920 por 1080, em 16:9, progressivo, taxas de quadros de 24 a 60. O seu triângulo cresce ligeiramente, sobre o mesmo D65. E a reviravolta: o sRGB usa exatamente as mesmas primárias e o mesmo ponto branco, por isso as cores HD são também as cores da web."

## Beat 4 — Rec.2020 and Rec.2100
"Rec.2020, de 2012, leva o pacote para a ultra alta definição: imagens 4K e 8K, apenas progressivo, 10 ou 12 bits de profundidade, taxas de quadros até 120. E o triângulo dá um salto: as suas três primárias assentam na própria borda do mapa visível, comprimentos de onda únicos de cor pura. Rec.2100, de 2016, mantém essa gama ampla e esse intervalo de taxas, e muda a única coisa que restava: a forma como o brilho é codificado. Fora a velha curva gama; entram PQ e HLG, duas funções de transferência criadas para o alto alcance dinâmico. Isso é a televisão HDR, e o padrão é o ponto: cada geração mantém a forma do pacote e alarga cada número nele contido."

## Beat 5 — BT.1886 — the SDR display curve
"Uma peça que o Rec.709 deixou em aberto: o que o ecrã em si faz com o sinal. BT.1886, de 2011, preencheu essa lacuna: é a curva de exibição de referência para o alcance dinâmico padrão. Aproximadamente um gama de 2,4, com um pequeno desvio no preto: a resposta dos antigos monitores de estúdio CRT, escrita para que cada ecrã aponte para o mesmo alvo. Não diz nada sobre a cor: puramente como o brilho que entra se torna o brilho que sai."

## Beat 6 — H.273 / CICP — code points
"O último documento não é uma forma de fazer imagens: é o dicionário para as rotular. H.273, conhecido como CICP, dá um número a cada escolha de cor: quais primárias, qual transferência, qual matriz. Esses três números viajam dentro do fluxo e do ficheiro, em H.264, em H.265 e nos codecs que se seguiram. Assim, um reprodutor sabe se os números significam 601, 709 ou 2020, e mostra a imagem como devia parecer."
