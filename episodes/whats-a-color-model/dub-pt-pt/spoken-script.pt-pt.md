# Episode 2 — What is a Color Model? — spoken script (Português europeu / pt-PT, dub)

Voice: Adoring Flower (avocado_v2:vd3_vd2_r82_rep5k_2290_v068_28k_g5k),
same voice as the Brazilian Portuguese dub (dub-pt). European
Portuguese (pt-PT) track created per the owner's Dec 2, 2026
decision: Portuguese is two separate tracks — Brazilian AND
European — for every episode. Adapted from script.pt-pt.md to
spoken form, following the dub-pt conventions exactly: acronyms as
spaced letter names ("S R G B", "R G B", "H S V", "L M S",
"Y C b C r", "C M Y K", "C I E"), em dashes turned into
colons/commas, numbers in words in European Portuguese. European
register of script.pt-pt.md preserved (descreve-se / chama-se /
vê-se clitic placement, ecrã, tipografia, dezasseis / intermédia
spellings) — nothing Brazilianized.

## Chapter 1 — A color model is math
"Um modelo de cor é uma maneira matemática de escrever uma cor. Em vez de apontar para uma cor, descreve-se com uma lista curta de números, chamada tupla: três números, ou às vezes quatro. Isso é tudo o que um modelo é. Uma receita para transformar uma cor em números, e números de volta em uma cor. E o modelo sozinho não é absoluto. Esses números não nomeiam uma cor real exata até que um espaço de cor os mapeie para uma."

## Chapter 2 — RGB Color Model
"O modelo por trás de cada ecrã é o R G B: vermelho, verde e azul, as três cores primárias aditivas da luz. Cada cor é apenas uma mistura: quanto de vermelho, quanto de verde, quanto de azul. Tudo zero é preto. Tudo no máximo é branco. O vermelho é a primária de comprimento de onda longo, o verde fica no meio do espectro e o azul é a extremidade de comprimento de onda curto. Três números, milhões de cores."

## Chapter 3 — Many kinds of models
"Existem muitos modelos de cor diferentes. H S V: matiz, saturação e valor. Y C b C r separa o brilho da cor, para vídeo. L M S copia os seus olhos: um número para cada tipo de cone. Alguns são aditivos: começar do preto, adicionar luz. O R G B é um deles. Outros são subtrativos: começam do branco, e cada camada de tinta, corante ou pintura retira luz. Isso é C M Y K: ciano, magenta, amarelo e preto, as tintas da tipografia. A tinta real é mais desorganizada do que o modelo, e é por isso que tinta azul e tinta amarela produzem verde, não cinza."

## Chapter 4 — Color Depth
"Mas quais números são permitidos? Num computador, cada componente é um número inteiro com um conjunto limitado de valores. Esse limite é a profundidade de cor. Um bit por componente dá dois valores: zero ou um. Oito bits dão duzentos e cinquenta e seis valores, de zero a duzentos e cinquenta e cinco. Dezasseis bits dão mais de sessenta e cinco mil. Some os três componentes, e oito bits cada um é a famosa cor de vinte e quatro bits: cerca de dezasseis vírgula sete milhões de cores possíveis."

## Chapter 5 — Quantization: the staircase
"Limitar os valores dessa forma chama-se quantização. O mundo real é contínuo: um pôr do sol muda suavemente, sem degraus. A quantização força essa mudança suave para uma escada. Cada cor intermédia é arredondada para o degrau permitido mais próximo. A profundidade de cor é o tamanho dessa escada. Mais bits, degraus mais finos. Menos bits, degraus mais grosseiros."

## Chapter 6 — Banding: when steps show
"E vê-se. Com oito bits por canal, um gradiente de céu tem duzentos e cinquenta e seis degraus e parece suave. Desça para sete bits, depois seis, depois cinco, depois quatro: apenas dezasseis degraus, e o céu suave parte-se lentamente em faixas visíveis. Isso é banding, ou posterização. Então lembre-se: um modelo de cor escreve a cor como números. A profundidade de cor quantiza esses números. E é essa quantização que decide quão suaves as cores podem ser."
