# Episode 7 — What is SDR? (Português (Portugal))

> Machine-drafted translation (Nov 25, 2026) — native-speaker review recommended before publishing.

## Beat 1 — Standard Dynamic Range
"SDR significa faixa dinâmica padrão. É o mundo do vídeo herdado do antigo tubo de raios catódicos, o CRT. Os seus limites são os limites do tubo. O brilho máximo situa-se em torno de cem candelas por metro quadrado. O preto situa-se em torno de zero vírgula um. Divida um pelo outro e obtém aproximadamente mil para um: é toda a faixa. E a cor é igualmente limitada, restrita à gama Rec.709, sRGB, que vimos antes."

## Beat 2 — Gamma
"Como tudo no mundo SDR, a sua função de transferência é o gama. Os sinais SDR são codificados com uma curva gama, e no lado do ecrã a referência é BT.1886, a norma que formalizou essa curva. Já curvámos sinais com gama nos episódios cinco e seis, por isso considere isto um ponteiro, não uma repetição: o gama é simplesmente a forma como o SDR passa da luz aos números."

## Beat 3 — sRGB
"Agora, o espaço de cor no coração do SDR: sRGB, o RGB padrão. Foi criado pela HP e pela Microsoft em mil novecentos e noventa e seis, e depois padronizado pela IEC, a Comissão Eletrotécnica Internacional. Foi construído em torno das condições típicas de visualização HDTV. Hoje é o espaço de cor da web. Quando uma imagem não contém nenhum perfil de cor, a web simplesmente assume sRGB. Essencialmente, toda imagem online sem etiqueta é tratada como sRGB."

## Beat 4 — sRGB Transfer Function
"A curva sRGB é geralmente chamada de gama dois vírgula dois, mas não é uma curva de potência pura, e também não é um simples gama dois vírgula quatro. São duas funções unidas num único ponto. Para descodificar: se um valor sRGB for zero vírgula zero quatro zero quatro cinco ou menos, divida por doze vírgula noventa e dois para obter a luz linear. Acima desse ponto, some zero vírgula zero cinco cinco, divida por um vírgula zero cinco cinco, e eleve o resultado à potência dois vírgula quatro. A codificação é o inverso exato: abaixo de zero vírgula zero zero três um três zero oito em linear, multiplique por doze vírgula noventa e dois; acima, a potência inversa, mesmo desvio. Os dois limiares são o mesmo ponto visto dos dois lados: divida o primeiro por doze vírgula noventa e dois e cai exatamente no segundo. Porquê o troço reto? A inclinação de uma curva de potência pura sobe para o infinito perto de zero, por isso o menor erro de arredondamento no sinal explodiria num grande erro na luz. O segmento reto substitui essa inclinação infinita por uma fixa e suave: um sobre doze vírgula noventa e dois. As constantes são escolhidas, não arbitrárias: fazem os dois segmentos encontrarem-se exatamente no limiar, com o mesmo valor e a mesma inclinação. Sem quebra. Em toda a faixa, o par ainda se comporta como um gama de cerca de dois vírgula dois. E a oito bits por canal, esse pé mantém utilizáveis os cerca de vinte valores de código mais escuros, em vez de os esmagar no ruído."
