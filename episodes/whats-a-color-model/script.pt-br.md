# Episode 2 — What's a Color Model — script (Português (Brasil))

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Chapter 1 — A color model is math
"Um modelo de cor é uma maneira matemática de escrever uma cor. Em vez de apontar para uma cor, você a descreve com uma lista curta de números, chamada tupla: três números, ou às vezes quatro. Isso é tudo o que um modelo é. Uma receita para transformar uma cor em números, e números de volta em uma cor. E o modelo sozinho não é absoluto. Esses números não nomeiam uma cor real exata até que um espaço de cor os mapeie para uma."

## Chapter 2 — RGB Color Model
"O modelo por trás de cada tela é o RGB: vermelho, verde e azul, as três cores primárias aditivas da luz. Cada cor é apenas uma mistura: quanto de vermelho, quanto de verde, quanto de azul. Tudo zero é preto. Tudo no máximo é branco. O vermelho é a primária de comprimento de onda longo, o verde fica no meio do espectro e o azul é a extremidade de comprimento de onda curto. Três números, milhões de cores."

## Chapter 3 — Many kinds of models
"Existem muitos modelos de cor diferentes. HSV: matiz, saturação e valor. YCbCr separa o brilho da cor, para vídeo. LMS copia os seus olhos: um número para cada tipo de cone. Alguns são aditivos: comece do preto, adicione luz. O RGB é um deles. Outros são subtrativos: começam do branco, e cada camada de tinta, corante ou pintura retira luz. Isso é CMYK: ciano, magenta, amarelo e preto, as tintas da gráfica. A tinta real é mais bagunçada do que o modelo, e é por isso que tinta azul e tinta amarela produzem verde, não cinza."

## Chapter 4 — Color Depth
"Mas quais números são permitidos? Em um computador, cada componente é um número inteiro com um conjunto limitado de valores. Esse limite é a profundidade de cor. Um bit por componente dá dois valores: zero ou um. Oito bits dão duzentos e cinquenta e seis valores, de zero a duzentos e cinquenta e cinco. Dezesseis bits dão mais de sessenta e cinco mil. Some os três componentes, e oito bits cada um é a famosa cor de vinte e quatro bits: cerca de dezesseis vírgula sete milhões de cores possíveis."

## Chapter 5 — Quantization: the staircase
"Limitar os valores dessa forma se chama quantização. O mundo real é contínuo: um pôr do sol muda suavemente, sem degraus. A quantização força essa mudança suave para uma escada. Cada cor intermediária é arredondada para o degrau permitido mais próximo. A profundidade de cor é o tamanho dessa escada. Mais bits, degraus mais finos. Menos bits, degraus mais grosseiros."

## Chapter 6 — Banding: when steps show
"E dá para ver. Com oito bits por canal, um gradiente de céu tem duzentos e cinquenta e seis degraus e parece suave. Desça para sete bits, depois seis, depois cinco, depois quatro — apenas dezesseis degraus — e o céu suave se parte lentamente em faixas visíveis. Isso é banding, ou posterização. Então lembre-se: um modelo de cor escreve a cor como números. A profundidade de cor quantiza esses números. E é essa quantização que decide o quão suaves suas cores podem ser."
