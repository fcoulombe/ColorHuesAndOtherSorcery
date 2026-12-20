# Episode 5 — What is a Color Space? — script (Português (Portugal))

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms follow files/i18n/glossary.md.

## Beat 1 — Model vs space
"Um modelo de cor é apenas uma ideia: uma forma de escrever uma cor como um tuplo de números. Três números para RGB. Mas os números sozinhos não dizem a um ecrã o que mostrar. Um espaço de cor fixa esse modelo. Ele define os primários exatos, e o branco exato, para que os mesmos números signifiquem a mesma cor num dispositivo real, todas as vezes. Alguns espaços são até físicos: um livro de amostras impressas, cada uma com um nome e um número, que se compara a olho."

## Beat 2 — Color Gamut
"Depois de um espaço ser definido, ele só pode alcançar algumas cores, não todas. Esse conjunto alcançável é o seu gamut. Para um sistema de três primários, desenhamos o gamut como um triângulo. Cada ponto dentro do triângulo é uma cor que o espaço pode reproduzir, misturando os seus três primários em quantidades diferentes. Cada ponto fora está fora de alcance. Duas coordenadas bastam para localizar qualquer cor contida no triângulo: o seu x e o seu y no diagrama."

## Beat 3 — The chromaticity diagram
"Agora conheça o mapa por baixo de cada gamut: o diagrama de cromaticidade. Cada cor que um olho humano pode ver tem o seu lugar nele, fixado por duas coordenadas: o seu x e o seu y. Trace-as todas, e preenchem essa estranha forma de calçadeira. A sua borda curva é o lócus espectral: luz espectral pura, um comprimento de onda por vez. A borda reta é a linha dos roxos: as duas pontas misturadas, que nenhum comprimento de onda único pode produzir. Cada triângulo de gamut vive dentro dessa calçadeira, e nenhum pode jamais preenchê-la."

## Beat 4 — Primary Colors
"Os primários são os ingredientes: as três luzes, ou corantes, a partir dos quais tudo o resto é misturado. Mude-se um primário, e o triângulo inteiro muda. sRGB e Adobe RGB usam o mesmo modelo RGB, e partilham os seus primários vermelho e azul. Mas o Adobe RGB escolhe um primário verde mais verde, mais saturado. Esse único canto estica-se para fora, o triângulo cresce, e o espaço pode reproduzir verdes e cianos vivos que o sRGB simplesmente não consegue alcançar."

## Beat 5 — Remapping is geometry
"Mover uma cor de um espaço de cor para outro soa abstrato, mas imagine isto como geometria. Uma cor é um ponto num espaço tridimensional, e um gamut é um volume: num diagrama de cromaticidade, a sua sombra é um triângulo. O remapeamento levanta o volume inteiro e transporta-o para o novo espaço: esticado, girado, cisalhado. Entre dois espaços RGB, esse movimento é uma matriz de três por três. Os pontos que caem fora do novo volume não têm casa: são cortados, ou comprimidos de volta para dentro. E há uma armadilha quando o novo gamut é maior. Os seus valores de código são uma grelha: a oito bits, duzentos e cinquenta e seis passos por eixo. Espalhe essa grelha sobre um volume maior, e cada passo cobre mais cor. As cores do espaço menor acabam por usar apenas uma fração dos códigos: efetivamente menos bits por cor, uma quantização mais grosseira, um banding mais perto do que se pensa. É por isso que as conversões para gamut amplo pertencem aos dezesseis bits, ou ao ponto flutuante."

## Beat 6 — White points: white is a definition
"O branco parece óbvio, até ser preciso defini-lo. Num espaço de cor, o branco é um ponto escolhido, não um facto da natureza. D65 significa um branco como a luz do dia média, a seis mil e quinhentos kelvin. D50 é mais quente, a cinco mil kelvin. Esses números são temperaturas de cor: a cor de um corpo negro aquecido até brilhar. Escolha a luz do dia como branco, depois corrija uma foto tirada sob luz interior laranja, e a imagem inteira entra em conflito consigo. Branco errado, cores erradas."

## Beat 7 — Transfer function
"Por fim, um espaço precisa de uma função de transferência: como a luz se transforma num sinal, e de volta. Na câmara, a OETF, a função de transferência optoeletrónica, transforma a luz da cena num sinal de imagem. No ecrã, a EOTF faz o inverso, transformando o sinal de volta em luz. Juntem-se as duas e obtém-se a OOTF, da luz da cena até à luz exibida, geralmente não linear por projeto. Da próxima vez, vamos aprofundar-nos nas funções de transferência."
